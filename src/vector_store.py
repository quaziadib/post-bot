"""
Vector Store Module for RAG System

This module provides vector database functionality using ChromaDB
for storing and retrieving document embeddings.
"""

import os
import chromadb
from chromadb.config import Settings
from typing import List, Dict, Any, Optional
import logging

logger = logging.getLogger(__name__)


class VectorStore:
    """Vector database for storing and retrieving document embeddings."""

    def __init__(self, persist_directory: str = "./chroma_db"):
        """
        Initialize the vector store.

        Args:
            persist_directory: Directory to persist the database
        """
        self.persist_directory = persist_directory
        self.client = None
        self.collection = None
        self._initialize_db()

    def _initialize_db(self):
        """Initialize ChromaDB client and collection."""
        try:
            # Create persist directory if it doesn't exist
            os.makedirs(self.persist_directory, exist_ok=True)

            # Initialize ChromaDB client with persistence
            self.client = chromadb.PersistentClient(
                path=self.persist_directory,
                settings=Settings(anonymized_telemetry=False)
            )

            # Create or get collection
            collection_name = "bangladesh_post_office_docs"
            try:
                self.collection = self.client.get_collection(name=collection_name)
                logger.info(f"Loaded existing collection: {collection_name}")
            except ValueError:
                self.collection = self.client.create_collection(
                    name=collection_name,
                    metadata={"description": "Bangladesh Post Office Manual documents"}
                )
                logger.info(f"Created new collection: {collection_name}")

        except Exception as e:
            logger.error(f"Failed to initialize vector database: {e}")
            raise

    def add_documents(self, documents: List[Dict[str, Any]], embeddings: List[List[float]]):
        """
        Add documents and their embeddings to the vector store.

        Args:
            documents: List of document dictionaries with metadata
            embeddings: List of embedding vectors corresponding to documents
        """
        if len(documents) != len(embeddings):
            raise ValueError("Number of documents must match number of embeddings")

        try:
            # Prepare data for ChromaDB
            ids = [doc.get('id', f"doc_{i}") for i, doc in enumerate(documents)]
            metadatas = []

            for doc in documents:
                metadata = {
                    'source': doc.get('source', ''),
                    'page': doc.get('page', ''),
                    'title': doc.get('title', ''),
                    'chunk_index': doc.get('chunk_index', 0),
                    'total_chunks': doc.get('total_chunks', 1)
                }
                metadatas.append(metadata)

            documents_text = [doc.get('content', '') for doc in documents]

            # Add to collection
            self.collection.add(
                embeddings=embeddings,
                documents=documents_text,
                metadatas=metadatas,
                ids=ids
            )

            logger.info(f"Added {len(documents)} documents to vector store")

        except Exception as e:
            logger.error(f"Failed to add documents to vector store: {e}")
            raise

    def search(self, query_embedding: List[float], n_results: int = 5) -> Dict[str, Any]:
        """
        Search for similar documents using embedding similarity.

        Args:
            query_embedding: Embedding vector for the query
            n_results: Number of results to return

        Returns:
            Dictionary containing search results
        """
        try:
            results = self.collection.query(
                query_embeddings=[query_embedding],
                n_results=n_results,
                include=['documents', 'metadatas', 'distances']
            )

            # Format results
            formatted_results = []
            if results['documents'] and len(results['documents']) > 0:
                for i, (doc, metadata, distance) in enumerate(zip(
                    results['documents'][0],
                    results['metadatas'][0],
                    results['distances'][0]
                )):
                    formatted_results.append({
                        'content': doc,
                        'metadata': metadata,
                        'score': 1 - distance  # Convert distance to similarity score
                    })

            return {
                'results': formatted_results,
                'total_results': len(formatted_results)
            }

        except Exception as e:
            logger.error(f"Failed to search vector store: {e}")
            return {'results': [], 'total_results': 0}

    def get_collection_info(self) -> Dict[str, Any]:
        """Get information about the collection."""
        try:
            count = self.collection.count()
            return {
                'collection_name': self.collection.name,
                'document_count': count,
                'persist_directory': self.persist_directory
            }
        except Exception as e:
            logger.error(f"Failed to get collection info: {e}")
            return {}

    def clear_collection(self):
        """Clear all documents from the collection."""
        try:
            # Delete all documents
            all_ids = self.collection.get()['ids']
            if all_ids:
                self.collection.delete(ids=all_ids)
            logger.info("Cleared all documents from vector store")
        except Exception as e:
            logger.error(f"Failed to clear collection: {e}")
            raise

    def delete_collection(self):
        """Delete the entire collection."""
        try:
            self.client.delete_collection(name=self.collection.name)
            logger.info(f"Deleted collection: {self.collection.name}")
            # Reinitialize to create a new collection
            self._initialize_db()
        except Exception as e:
            logger.error(f"Failed to delete collection: {e}")
            raise