"""
RAG Application for Bangladesh Post Office Chatbot

This is the main application that integrates all RAG components
into a complete chatbot system with Streamlit interface.
"""

import os
import sys
import streamlit as st
import logging
from pathlib import Path
from typing import Optional
from dotenv import load_dotenv

load_dotenv()

# Add src directory to path for imports
sys.path.append(str(Path(__file__).parent))

from document_processor import DocumentProcessor
from embeddings import EmbeddingService
from vector_store import VectorStore
from retrieval import RAGRetriever
from chatbot import RAGChatbot, ChatSession

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


class RAGApplication:
    """Main RAG application class."""

    def __init__(self):
        """Initialize the RAG application."""
        self.document_processor: Optional[DocumentProcessor] = None
        self.embedding_service: Optional[EmbeddingService] = None
        self.vector_store: Optional[VectorStore] = None
        self.retriever: Optional[RAGRetriever] = None
        self.chatbot: Optional[RAGChatbot] = None
        self.chat_session: Optional[ChatSession] = None

        # Configuration
        self.data_dir = Path("data-md")
        self.db_dir = Path("./chroma_db")

    def initialize_components(self) -> bool:
        """
        Initialize all RAG components.

        Returns:
            True if initialization successful, False otherwise
        """
        try:
            logger.info("Initializing RAG components...")

            # Initialize document processor
            self.document_processor = DocumentProcessor()

            # Initialize embedding service
            self.embedding_service = EmbeddingService()

            # Initialize vector store
            self.vector_store = VectorStore(persist_directory=str(self.db_dir))

            # Initialize retriever
            self.retriever = RAGRetriever(self.embedding_service, self.vector_store)

            # Initialize chatbot
            self.chatbot = RAGChatbot(self.retriever)

            # Initialize chat session
            self.chat_session = ChatSession(self.chatbot)

            logger.info("All RAG components initialized successfully")
            return True

        except Exception as e:
            logger.error(f"Failed to initialize RAG components: {e}")
            st.error(f"Failed to initialize application: {e}")
            return False

    def load_documents(self) -> bool:
        """
        Load and process documents from the data directory.

        Returns:
            True if documents loaded successfully, False otherwise
        """
        try:
            if not self.data_dir.exists():
                st.error(f"Data directory not found: {self.data_dir}")
                return False

            logger.info(f"Loading documents from {self.data_dir}")

            # Get all markdown files
            md_files = list(self.data_dir.glob("*.md"))
            if not md_files:
                st.warning("No markdown files found in data directory")
                return False

            st.info(f"Found {len(md_files)} markdown files")

            # Process documents using the directory method with memory limits
            st.info("Processing documents...")
            all_chunks = self.document_processor.process_documents(str(self.data_dir))

            # Limit total chunks to prevent memory issues
            max_total_chunks = 300
            if len(all_chunks) > max_total_chunks:
                st.warning(f"Limiting to {max_total_chunks} chunks (had {len(all_chunks)})")
                all_chunks = all_chunks[:max_total_chunks]

            st.info(f"Generated {len(all_chunks)} chunks from {len(md_files)} documents")

            if not all_chunks:
                st.warning("No document chunks generated")
                return False

            # Generate embeddings in batches to avoid memory issues
            st.info("Generating embeddings...")
            texts = [chunk['content'] for chunk in all_chunks]

            # Process in smaller batches
            batch_size = 50
            all_embeddings = []

            for i in range(0, len(texts), batch_size):
                batch_texts = texts[i:i + batch_size]
                st.info(f"  Processing embedding batch {i//batch_size + 1}/{(len(texts) + batch_size - 1)//batch_size}")
                try:
                    batch_embeddings = self.embedding_service.get_embeddings(batch_texts, batch_size=20)
                    all_embeddings.extend(batch_embeddings)
                except Exception as e:
                    st.warning(f"  Error in batch {i//batch_size + 1}: {e}")
                    # Add empty embeddings for failed batch
                    all_embeddings.extend([[] for _ in batch_texts])

            # Filter out empty embeddings and corresponding chunks
            valid_chunks = []
            valid_embeddings = []

            for chunk, embedding in zip(all_chunks, all_embeddings):
                if embedding:  # Only keep chunks with valid embeddings
                    valid_chunks.append(chunk)
                    valid_embeddings.append(embedding)

            all_chunks = valid_chunks
            embeddings = valid_embeddings
            st.info(f"  Generated {len(valid_embeddings)} valid embeddings")

            # Store in vector database
            st.info("Storing documents in vector database...")
            self.vector_store.add_documents(all_chunks, embeddings)

            st.success(f"Successfully loaded {len(all_chunks)} document chunks")
            logger.info(f"Loaded {len(all_chunks)} document chunks into vector store")
            return True

        except Exception as e:
            logger.error(f"Failed to load documents: {e}")
            st.error(f"Failed to load documents: {e}")
            return False

    def is_initialized(self) -> bool:
        """Check if the application is properly initialized."""
        return all([
            self.document_processor,
            self.embedding_service,
            self.vector_store,
            self.retriever,
            self.chatbot,
            self.chat_session
        ])

    def get_system_info(self) -> dict:
        """Get system information and statistics."""
        if not self.is_initialized():
            return {"status": "not_initialized"}

        try:
            vector_info = self.vector_store.get_collection_info()
            embedding_info = self.embedding_service.get_model_info()
            chat_info = self.chatbot.get_chat_info()

            return {
                "status": "initialized",
                "vector_store": vector_info,
                "embedding_model": embedding_info,
                "chat_model": chat_info,
                "data_directory": str(self.data_dir),
                "db_directory": str(self.db_dir)
            }
        except Exception as e:
            return {"status": "error", "error": str(e)}


def main():
    """Main Streamlit application."""
    st.set_page_config(
        page_title="Bangladesh Post Office Assistant",
        page_icon="📬",
        layout="wide"
    )

    st.title("📬 Bangladesh Post Office Assistant")
    st.markdown("Ask questions about Bangladesh Post Office rules, procedures, and services!")

    # Initialize application
    if 'app' not in st.session_state:
        st.session_state.app = RAGApplication()

    app = st.session_state.app

    # Sidebar for system info and controls
    with st.sidebar:
        st.header("System Status")

        if st.button("Initialize System"):
            with st.spinner("Initializing RAG system..."):
                success = app.initialize_components()
                if success:
                    st.success("System initialized successfully!")
                    st.rerun()
                else:
                    st.error("Failed to initialize system")

        if app.is_initialized():
            st.success("✅ System Ready")

            # Load documents button
            if st.button("Load Documents"):
                with st.spinner("Loading and processing documents..."):
                    success = app.load_documents()
                    if success:
                        st.success("Documents loaded successfully!")
                        st.rerun()

            # System info
            with st.expander("System Information"):
                info = app.get_system_info()
                if info.get("status") == "initialized":
                    st.write(f"**Documents:** {info['vector_store'].get('document_count', 0)}")
                    st.write(f"**Embedding Model:** {info['embedding_model'].get('model', 'Unknown')}")
                    st.write(f"**Chat Model:** {info['chat_model'].get('model', 'Unknown')}")
                else:
                    st.write("System not fully initialized")

            # Clear chat history
            if st.button("Clear Chat History"):
                if app.chat_session:
                    app.chat_session.clear_history()
                    st.success("Chat history cleared!")
                    st.rerun()

        else:
            st.warning("❌ System not initialized")

    # Main chat interface
    if not app.is_initialized():
        st.info("Please initialize the system first using the sidebar.")
        return

    # Check if documents are loaded
    vector_info = app.vector_store.get_collection_info()
    doc_count = vector_info.get('document_count', 0)

    if doc_count == 0:
        st.info("Please load documents first using the sidebar.")
        return

    # Chat interface
    st.header("Chat")

    # Display chat history
    if app.chat_session:
        history = app.chat_session.get_history()
        for message in history:
            role = message["role"]
            content = message["content"]

            if role == "user":
                with st.chat_message("user"):
                    st.write(content)
            elif role == "assistant":
                with st.chat_message("assistant"):
                    st.write(content)

    # Chat input
    if prompt := st.chat_input("Ask a question about Bangladesh Post Office..."):
        if app.chat_session:
            # Add user message to chat
            with st.chat_message("user"):
                st.write(prompt)

            # Get bot response
            with st.chat_message("assistant"):
                with st.spinner("Thinking..."):
                    response = app.chat_session.send_message(prompt)
                    st.write(response)


if __name__ == "__main__":
    main()