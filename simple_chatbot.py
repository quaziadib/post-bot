#!/usr/bin/env python3
"""
Standalone Bangladesh Post Office RAG Chatbot

A simplified, self-contained version of the RAG chatbot that avoids
complex import issues.
"""

import os
import sys
import re
import logging
from pathlib import Path
from typing import List, Dict, Any, Optional
from openai import OpenAI
import chromadb
from chromadb.config import Settings
import tiktoken
from dotenv import load_dotenv


load_dotenv()
# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class SimpleDocumentProcessor:
    """Simplified document processor."""

    def __init__(self, chunk_size: int = 1000, chunk_overlap: int = 200):
        self.chunk_size = chunk_size
        self.chunk_overlap = chunk_overlap
        self.encoding = tiktoken.get_encoding("cl100k_base")

    def load_documents(self, data_dir: str) -> List[Dict[str, str]]:
        """Load markdown documents."""
        documents = []
        data_path = Path(data_dir)

        if not data_path.exists():
            raise FileNotFoundError(f"Data directory not found: {data_dir}")

        for md_file in data_path.glob("*.md"):
            try:
                with open(md_file, 'r', encoding='utf-8') as f:
                    content = f.read()

                documents.append({
                    'content': content,
                    'filename': md_file.name,
                    'source': str(md_file),
                    'title': self._extract_title(content)
                })
                print(f"Loaded: {md_file.name}")

            except Exception as e:
                print(f"Error loading {md_file}: {e}")

        return documents

    def _extract_title(self, content: str) -> str:
        """Extract title from content."""
        lines = content.split('\n')
        for line in lines[:10]:
            if line.startswith('# ') and len(line.strip()) > 2:
                return line.strip('# ').strip()
        return "Unknown Document"

    def split_by_pages(self, content: str) -> List[Dict[str, str]]:
        """Split content by pages."""
        page_pattern = r'# Page (\d+(?:\.\d+)?)'
        page_splits = re.split(page_pattern, content)

        if len(page_splits) <= 1:
            return [{'page_num': '1', 'content': content}]

        pages = []
        if page_splits[0].strip():
            pages.append({'page_num': '0', 'content': page_splits[0].strip()})

        for i in range(1, len(page_splits), 2):
            if i + 1 < len(page_splits):
                page_num = page_splits[i]
                page_content = page_splits[i + 1]
                pages.append({
                    'page_num': page_num,
                    'content': page_content.strip()
                })

        return pages

    def create_chunks(self, text: str, metadata: Dict[str, str]) -> List[Dict[str, str]]:
        """Create chunks from text with safety limits."""
        # Skip if text is empty or too short
        if not text or len(text.strip()) < 50:
            return []

        tokens = self.encoding.encode(text)

        if len(tokens) <= self.chunk_size:
            return [{
                'content': text,
                'metadata': metadata,
                'token_count': len(tokens)
            }]

        chunks = []
        start = 0
        max_chunks = 20  # Safety limit

        while start < len(tokens) and len(chunks) < max_chunks:
            end = min(start + self.chunk_size, len(tokens))
            chunk_tokens = tokens[start:end]
            chunk_text = self.encoding.decode(chunk_tokens)

            # Clean up chunk text
            chunk_text = chunk_text.strip()
            if not chunk_text:
                break

            chunks.append({
                'content': chunk_text,
                'metadata': {
                    **metadata,
                    'chunk_index': len(chunks),
                    'start_token': start,
                    'end_token': end
                },
                'token_count': len(chunk_tokens)
            })

            # Move start position with overlap
            new_start = end - self.chunk_overlap
            if new_start <= start:
                break  # Prevent infinite loop
            start = new_start

        return chunks

    def process_documents(self, data_dir: str, max_chunks_per_doc: int = 50) -> List[Dict[str, str]]:
        """Process all documents with memory limits."""
        print("Loading documents...")
        documents = self.load_documents(data_dir)

        all_chunks = []
        total_chunks_created = 0

        for doc in documents:
            print(f"Processing {doc['filename']}...")
            try:
                pages = self.split_by_pages(doc['content'])
                doc_chunks = 0

                for page in pages:
                    if doc_chunks >= max_chunks_per_doc:
                        print(f"  Skipping remaining pages (limit: {max_chunks_per_doc} chunks per document)")
                        break

                    page_metadata = {
                        'filename': doc['filename'],
                        'source': doc['source'],
                        'title': doc['title'],
                        'page_num': page['page_num']
                    }

                    # Check if page content is too large
                    if len(page['content']) > 50000:  # ~50KB limit per page
                        print(f"  Page {page['page_num']} too large, splitting into smaller chunks")
                        # Split large pages into smaller sections
                        content_parts = self._split_large_content(page['content'], 20000)
                        for i, part in enumerate(content_parts):
                            if doc_chunks >= max_chunks_per_doc:
                                break
                            part_metadata = {**page_metadata, 'part': i}
                            page_chunks = self.create_chunks(part, part_metadata)
                            all_chunks.extend(page_chunks[:5])  # Limit chunks per part
                            doc_chunks += len(page_chunks[:5])
                    else:
                        page_chunks = self.create_chunks(page['content'], page_metadata)
                        all_chunks.extend(page_chunks[:10])  # Limit chunks per page
                        doc_chunks += len(page_chunks[:10])

                print(f"  Created {doc_chunks} chunks for {doc['filename']}")
                total_chunks_created += doc_chunks

            except MemoryError:
                print(f"  Memory error processing {doc['filename']}, skipping...")
                continue
            except Exception as e:
                print(f"  Error processing {doc['filename']}: {e}")
                continue

        print(f"Total chunks created: {len(all_chunks)}")
        return all_chunks

    def _split_large_content(self, content: str, max_length: int) -> List[str]:
        """Split large content into smaller parts."""
        parts = []
        while len(content) > max_length:
            # Find a good break point (paragraph or sentence end)
            break_point = content.rfind('\n\n', 0, max_length)
            if break_point == -1:
                break_point = content.rfind('. ', 0, max_length)
            if break_point == -1:
                break_point = max_length

            parts.append(content[:break_point + 1])
            content = content[break_point + 1:]

        if content:
            parts.append(content)

        return parts

class SimpleEmbeddingService:
    """Simplified embedding service."""

    def __init__(self, api_key: str = None, model: str = "text-embedding-3-small"):
        self.api_key = api_key or os.getenv("OPENAI_API_KEY")
        if not self.api_key:
            raise ValueError("OpenAI API key required")

        self.model = model
        self.client = OpenAI(api_key=self.api_key)

    def get_embeddings(self, texts: List[str], batch_size: int = 100) -> List[List[float]]:
        """Get embeddings for texts."""
        if not texts:
            return []

        all_embeddings = []

        for i in range(0, len(texts), batch_size):
            batch_texts = texts[i:i + batch_size]
            print(f"Processing batch {i//batch_size + 1}")

            response = self.client.embeddings.create(
                input=batch_texts,
                model=self.model
            )

            batch_embeddings = [data.embedding for data in response.data]
            all_embeddings.extend(batch_embeddings)

        return all_embeddings

class SimpleVectorStore:
    """Simplified vector store."""

    def __init__(self, persist_directory: str = "./chroma_db"):
        self.persist_directory = persist_directory
        os.makedirs(persist_directory, exist_ok=True)

        self.client = chromadb.PersistentClient(
            path=persist_directory,
            settings=Settings(anonymized_telemetry=False)
        )

        self.collection = self.client.get_or_create_collection(
            name="bangladesh_post_office_docs",
            metadata={"description": "Bangladesh Post Office documents"}
        )

    def add_documents(self, documents: List[Dict[str, Any]], embeddings: List[List[float]]):
        """Add documents to store."""
        ids = [f"doc_{i}" for i in range(len(documents))]
        metadatas = []

        for doc in documents:
            metadata = {
                'source': doc.get('source', ''),
                'page': doc.get('page_num', ''),
                'title': doc.get('title', ''),
                'chunk_index': doc.get('chunk_index', 0)
            }
            metadatas.append(metadata)

        documents_text = [doc.get('content', '') for doc in documents]

        self.collection.add(
            embeddings=embeddings,
            documents=documents_text,
            metadatas=metadatas,
            ids=ids
        )

        print(f"Added {len(documents)} documents")

    def search(self, query_embedding: List[float], n_results: int = 5) -> Dict[str, Any]:
        """Search for similar documents."""
        results = self.collection.query(
            query_embeddings=[query_embedding],
            n_results=n_results,
            include=['documents', 'metadatas', 'distances']
        )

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
                    'score': 1 - distance
                })

        return {'results': formatted_results}

class SimpleRAGChatbot:
    """Simplified RAG chatbot."""

    def __init__(self, embedding_service: SimpleEmbeddingService, vector_store: SimpleVectorStore):
        self.embedding_service = embedding_service
        self.vector_store = vector_store

        self.api_key = os.getenv("OPENAI_API_KEY")
        if not self.api_key:
            raise ValueError("OpenAI API key required")

        self.client = OpenAI(api_key=self.api_key)

        self.system_prompt = """
You are a helpful assistant specializing in Bangladesh Post Office information.
You have access to official Bangladesh Post Office manuals and documents.

Answer questions about Bangladesh Post Office rules, procedures, and services.
Cite sources and page numbers when providing information.
Be helpful, professional, and clear.
"""

    def get_relevant_context(self, query: str, max_length: int = 3000, top_k: int = 5) -> str:
        """Get relevant context for query."""
        query_embedding = self.embedding_service.get_embeddings([query])[0]
        search_results = self.vector_store.search(query_embedding, n_results=top_k)

        if not search_results['results']:
            return "No relevant information found."

        context_parts = []
        total_length = 0

        for result in search_results['results']:
            content = result['content']
            metadata = result['metadata']

            source = metadata.get('source', 'Unknown')
            page = metadata.get('page', 'Unknown')
            title = metadata.get('title', '')

            entry = f"From {Path(source).name} (Page {page})"
            if title:
                entry += f" - {title}"
            entry += f":\n{content}\n"

            if total_length + len(entry) > max_length:
                break

            context_parts.append(entry)
            total_length += len(entry)

        return "\n---\n".join(context_parts)

    def chat(self, message: str) -> str:
        """Generate response to message."""
        context = self.get_relevant_context(message)

        prompt = f"""
Based on the following Bangladesh Post Office documents:

{context}

Answer this question: {message}

If the information doesn't contain the answer, say so clearly.
"""

        try:
            response = self.client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": self.system_prompt},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.1,
                max_tokens=1000
            )

            return response.choices[0].message.content.strip()

        except Exception as e:
            return f"Error generating response: {e}"

def main():
    """Main function."""
    print("🇧🇩 Bangladesh Post Office RAG Chatbot")
    print("=" * 50)

    # Check API key
    if not os.getenv("OPENAI_API_KEY"):
        print("❌ OPENAI_API_KEY not set")
        print("Set your OpenAI API key in .env file")
        return

    try:
        # Initialize components
        print("🔧 Initializing...")
        doc_processor = SimpleDocumentProcessor()
        embedding_service = SimpleEmbeddingService()
        vector_store = SimpleVectorStore()

        # Load and process documents
        print("📚 Loading documents...")
        data_dir = "data-md"
        if not Path(data_dir).exists():
            print(f"❌ Data directory not found: {data_dir}")
            print("Make sure the data-md directory exists with markdown files")
            return

        try:
            chunks = doc_processor.process_documents(data_dir)
        except Exception as e:
            print(f"❌ Error processing documents: {e}")
            return

        if not chunks:
            print("❌ No documents processed")
            return

        # Limit total chunks to prevent memory issues
        max_total_chunks = 300  # Reduced limit
        if len(chunks) > max_total_chunks:
            print(f"⚠️ Limiting to {max_total_chunks} chunks (had {len(chunks)})")
            chunks = chunks[:max_total_chunks]

        print(f"✅ Prepared {len(chunks)} document chunks")

        # Show sample chunks for verification
        if chunks:
            print("\n📄 Sample chunks:")
            for i, chunk in enumerate(chunks[:3]):  # Show first 3 chunks
                metadata = chunk['metadata']
                content_preview = chunk['content'][:100] + "..." if len(chunk['content']) > 100 else chunk['content']
                print(f"  {i+1}. {metadata.get('filename', 'Unknown')} (Page {metadata.get('page_num', '?')})")
                print(f"     {content_preview}")
                print()

        # Option to show all chunks
        show_all = input("Show all chunks? (y/n): ").lower().strip()
        if show_all == 'y':
            print("\n📋 All chunks:")
            for i, chunk in enumerate(chunks):
                metadata = chunk['metadata']
                print(f"{i+1:3d}. {metadata.get('filename', 'Unknown')} | Page {metadata.get('page_num', '?')} | {len(chunk['content'])} chars")

        # Generate embeddings in batches to avoid memory issues
        print("🧮 Generating embeddings...")
        texts = [chunk['content'] for chunk in chunks]

        # Process in smaller batches
        batch_size = 50  # Smaller batch size for memory
        all_embeddings = []

        for i in range(0, len(texts), batch_size):
            batch_texts = texts[i:i + batch_size]
            print(f"  Processing embedding batch {i//batch_size + 1}/{(len(texts) + batch_size - 1)//batch_size}")
            try:
                batch_embeddings = embedding_service.get_embeddings(batch_texts, batch_size=20)
                all_embeddings.extend(batch_embeddings)
            except Exception as e:
                print(f"  Error in batch {i//batch_size + 1}: {e}")
                # Add empty embeddings for failed batch
                all_embeddings.extend([[] for _ in batch_texts])

        # Filter out empty embeddings and corresponding chunks
        valid_chunks = []
        valid_embeddings = []

        for chunk, embedding in zip(chunks, all_embeddings):
            if embedding:  # Only keep chunks with valid embeddings
                valid_chunks.append(chunk)
                valid_embeddings.append(embedding)

        print(f"  Generated {len(valid_embeddings)} valid embeddings")

        # Store in vector database
        print("💾 Storing documents...")
        if valid_chunks and valid_embeddings:
            vector_store.add_documents(valid_chunks, valid_embeddings)
        else:
            print("❌ No valid embeddings to store")
            return

        # Initialize chatbot
        chatbot = SimpleRAGChatbot(embedding_service, vector_store)

        print("✅ System ready!")
        print("\n💬 Ask questions about Bangladesh Post Office")
        print("Type 'quit' to exit\n")

        while True:
            try:
                user_input = input("You: ").strip()
                if not user_input:
                    continue

                if user_input.lower() in ['quit', 'exit', 'bye']:
                    print("👋 Goodbye!")
                    break

                print("🤔 Thinking...")
                response = chatbot.chat(user_input)
                print(f"Bot: {response}\n")

            except KeyboardInterrupt:
                print("\n👋 Goodbye!")
                break
            except Exception as e:
                print(f"❌ Error: {e}")

    except Exception as e:
        print(f"❌ Failed to initialize: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()