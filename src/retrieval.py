"""
Retrieval Module for RAG System

This module provides document retrieval functionality that combines
embedding generation and vector search to find relevant document chunks.
"""

from typing import List, Dict, Any, Optional
import logging
try:
    from .embeddings import EmbeddingService
    from .vector_store import VectorStore
except ImportError:
    # Fallback for when running as script
    import sys
    from pathlib import Path
    sys.path.insert(0, str(Path(__file__).parent))
    from embeddings import EmbeddingService
    from vector_store import VectorStore

logger = logging.getLogger(__name__)


class RetrievalSystem:
    """System for retrieving relevant documents using embeddings and vector search."""

    def __init__(self, embedding_service: EmbeddingService, vector_store: VectorStore):
        """
        Initialize the retrieval system.

        Args:
            embedding_service: Service for generating embeddings
            vector_store: Vector database for storing and searching embeddings
        """
        self.embedding_service = embedding_service
        self.vector_store = vector_store

    def retrieve(self, query: str, top_k: int = 5, score_threshold: float = 0.0) -> List[Dict[str, Any]]:
        """
        Retrieve relevant documents for a given query.

        Args:
            query: Search query string
            top_k: Number of top results to return
            score_threshold: Minimum similarity score threshold

        Returns:
            List of relevant documents with metadata and scores
        """
        try:
            # Generate embedding for the query
            query_embedding = self.embedding_service.get_embedding(query)

            if not query_embedding:
                logger.warning("Failed to generate embedding for query")
                return []

            # Search vector store
            search_results = self.vector_store.search(query_embedding, n_results=top_k)

            # Filter by score threshold and format results
            relevant_docs = []
            for result in search_results['results']:
                if result['score'] >= score_threshold:
                    relevant_docs.append({
                        'content': result['content'],
                        'metadata': result['metadata'],
                        'score': result['score'],
                        'source': result['metadata'].get('source', ''),
                        'page': result['metadata'].get('page', ''),
                        'title': result['metadata'].get('title', '')
                    })

            logger.info(f"Retrieved {len(relevant_docs)} relevant documents for query: {query[:50]}...")
            return relevant_docs

        except Exception as e:
            logger.error(f"Failed to retrieve documents: {e}")
            return []

    def retrieve_with_context(self, query: str, top_k: int = 5,
                            context_window: int = 1) -> List[Dict[str, Any]]:
        """
        Retrieve documents with surrounding context.

        Args:
            query: Search query string
            top_k: Number of top results to return
            context_window: Number of chunks to include before/after each result

        Returns:
            List of documents with expanded context
        """
        try:
            # Get initial results
            results = self.retrieve(query, top_k=top_k)

            if not results:
                return []

            # For each result, try to get surrounding context
            # Note: This is a simplified implementation
            # In a full implementation, you'd need to track chunk relationships
            enhanced_results = []

            for result in results:
                # For now, just return the result as-is
                # In a more sophisticated system, you'd fetch adjacent chunks
                enhanced_results.append(result)

            return enhanced_results

        except Exception as e:
            logger.error(f"Failed to retrieve documents with context: {e}")
            return []

    def get_retrieval_stats(self) -> Dict[str, Any]:
        """Get statistics about the retrieval system."""
        try:
            vector_stats = self.vector_store.get_collection_info()
            embedding_stats = self.embedding_service.get_model_info()

            return {
                'vector_store': vector_stats,
                'embedding_model': embedding_stats,
                'system_status': 'operational'
            }
        except Exception as e:
            logger.error(f"Failed to get retrieval stats: {e}")
            return {'system_status': 'error', 'error': str(e)}

    def search_by_metadata(self, metadata_filters: Dict[str, Any],
                          top_k: int = 10) -> List[Dict[str, Any]]:
        """
        Search documents by metadata filters.

        Args:
            metadata_filters: Dictionary of metadata field-value pairs
            top_k: Maximum number of results to return

        Returns:
            List of documents matching the metadata filters
        """
        try:
            # Get all documents from vector store
            all_docs = self.vector_store.collection.get(
                include=['documents', 'metadatas']
            )

            matching_docs = []
            for doc, metadata in zip(all_docs['documents'], all_docs['metadatas']):
                # Check if metadata matches filters
                matches = True
                for key, value in metadata_filters.items():
                    if metadata.get(key) != value:
                        matches = False
                        break

                if matches:
                    matching_docs.append({
                        'content': doc,
                        'metadata': metadata
                    })

                    if len(matching_docs) >= top_k:
                        break

            logger.info(f"Found {len(matching_docs)} documents matching metadata filters")
            return matching_docs

        except Exception as e:
            logger.error(f"Failed to search by metadata: {e}")
            return []


class RAGRetriever:
    """High-level RAG retrieval interface."""

    def __init__(self, embedding_service: EmbeddingService, vector_store: VectorStore):
        """
        Initialize RAG retriever.

        Args:
            embedding_service: Service for generating embeddings
            vector_store: Vector database for document storage
        """
        self.retrieval_system = RetrievalSystem(embedding_service, vector_store)

    def get_relevant_context(self, query: str, max_context_length: int = 4000,
                           top_k: int = 5) -> str:
        """
        Get relevant context for a query, formatted for LLM consumption.

        Args:
            query: User query
            max_context_length: Maximum length of context in characters
            top_k: Number of documents to retrieve

        Returns:
            Formatted context string
        """
        try:
            # Retrieve relevant documents
            results = self.retrieval_system.retrieve(query, top_k=top_k)

            if not results:
                return "No relevant information found in the documents."

            # Format context
            context_parts = []
            total_length = 0

            for result in results:
                content = result['content']
                metadata = result['metadata']

                # Create context entry
                source = metadata.get('source', 'Unknown')
                page = metadata.get('page', 'Unknown')
                title = metadata.get('title', '')

                entry = f"From {source} (Page {page})"
                if title:
                    entry += f" - {title}"
                entry += f":\n{content}\n"

                # Check if adding this entry would exceed max length
                if total_length + len(entry) > max_context_length:
                    break

                context_parts.append(entry)
                total_length += len(entry)

            context = "\n---\n".join(context_parts)

            if len(context_parts) < len(results):
                context += f"\n\n[Note: Showing {len(context_parts)} of {len(results)} relevant sections due to length limit]"

            return context

        except Exception as e:
            logger.error(f"Failed to get relevant context: {e}")
            return "Error retrieving context information."