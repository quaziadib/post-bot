#!/usr/bin/env python3
"""
Simple script to run the Bangladesh Post Office RAG Chatbot.

This script provides a command-line interface to the RAG chatbot system.
"""

import os
import sys
from pathlib import Path

# Add src directory to Python path
src_dir = Path(__file__).parent / "src"
sys.path.insert(0, str(src_dir))

try:
    # Direct execution approach - run as module
    from document_processor import DocumentProcessor
    from embeddings import EmbeddingService
    from vector_store import VectorStore
    from retrieval import RAGRetriever
    from chatbot import RAGChatbot, ChatSession
    print("✅ All modules imported successfully")
except ImportError as e:
    print(f"❌ Import error: {e}")
    print("This might be due to relative import issues.")
    print("Try running with: python -m src.rag_app")
    print("Or use the Streamlit interface: streamlit run src/rag_app.py")
    sys.exit(1)

def main():
    """Main function to run the chatbot."""
    print("🇧🇩 Bangladesh Post Office RAG Chatbot")
    print("=" * 50)

    # Check for API key
    if not os.getenv("OPENAI_API_KEY"):
        print("❌ OPENAI_API_KEY environment variable not set")
        print("Please set your OpenAI API key:")
        print("1. Copy .env.example to .env")
        print("2. Add your API key: OPENAI_API_KEY=your_key_here")
        return

    try:
        # Initialize components
        print("🔧 Initializing system...")
        document_processor = DocumentProcessor()
        embedding_service = EmbeddingService()
        vector_store = VectorStore()
        retriever = RAGRetriever(embedding_service, vector_store)
        chatbot = RAGChatbot(retriever)
        chat_session = ChatSession(chatbot)

        print("✅ System initialized successfully")

        # Load documents
        print("📚 Loading documents...")
        data_dir = Path("data-md")
        if data_dir.exists():
            chunks = document_processor.process_documents(str(data_dir))
            if chunks:
                print(f"📄 Processed {len(chunks)} document chunks")

                # Generate embeddings and store
                print("🧮 Generating embeddings...")
                texts = [chunk['content'] for chunk in chunks]
                embeddings = embedding_service.get_embeddings(texts)

                print("💾 Storing in vector database...")
                vector_store.add_documents(chunks, embeddings)

                print("✅ Documents loaded and indexed successfully")
            else:
                print("⚠️ No document chunks were generated")
                return
        else:
            print(f"❌ Data directory not found: {data_dir}")
            return

        # Interactive chat loop
        print("\n💬 Chatbot ready! Type 'quit' to exit.")
        print("Example questions:")
        print("- What are the different classes of postal employees?")
        print("- How do I send a money order?")
        print("- What services does the post office provide?")
        print()

        while True:
            try:
                user_input = input("You: ").strip()
                if not user_input:
                    continue

                if user_input.lower() in ['quit', 'exit', 'bye']:
                    print("👋 Goodbye!")
                    break

                print("🤔 Thinking...")
                response = chat_session.send_message(user_input)
                print(f"Bot: {response}")
                print()

            except KeyboardInterrupt:
                print("\n👋 Goodbye!")
                break
            except Exception as e:
                print(f"❌ Error: {e}")
                print("Please try again.")

    except Exception as e:
        print(f"❌ Failed to initialize system: {e}")
        return

if __name__ == "__main__":
    main()