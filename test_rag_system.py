"""
Test script for the RAG system components.

This script tests the complete RAG pipeline including document processing,
embedding generation, vector storage, retrieval, and chatbot functionality.
"""

import os
import sys
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Add src directory to path
sys.path.append(str(Path(__file__).parent / "src"))

from src.document_processor import DocumentProcessor
from src.embeddings import EmbeddingService
from src.vector_store import VectorStore
from src.retrieval import RAGRetriever
from src.chatbot import RAGChatbot, ChatSession


def test_document_processor():
    """Test document processing functionality."""
    print("Testing Document Processor...")

    try:
        processor = DocumentProcessor()
        test_dir = Path("data-md")

        if test_dir.exists():
            # Test with just one file to avoid long processing
            test_file = test_dir / "Post-Office-Book-vol-01_footnote_enhanced_ocr.md"
            if test_file.exists():
                # Load single document
                with open(test_file, 'r', encoding='utf-8') as f:
                    content = f.read()

                doc = {
                    'content': content,
                    'filename': test_file.name,
                    'source': str(test_file),
                    'title': processor._extract_title(content)
                }

                # Process single document
                cleaned_content = processor.preprocess_text(doc['content'])
                pages = processor.split_by_pages(cleaned_content)

                chunks = []
                for page in pages[:2]:  # Just test first 2 pages
                    page_metadata = {
                        'filename': doc['filename'],
                        'source': doc['source'],
                        'title': doc['title'],
                        'page_num': page['page_num']
                    }
                    page_chunks = processor.create_chunks(page['content'], page_metadata)
                    chunks.extend(page_chunks)

                print(f"✅ Generated {len(chunks)} chunks from test file")
                if chunks:
                    print(f"Sample chunk: {chunks[0]['content'][:200]}...")
                return True
            else:
                print("❌ Test file not found")
                return False
        else:
            print("❌ Test directory not found")
            return False
    except Exception as e:
        print(f"❌ Document processor test failed: {e}")
        import traceback
        traceback.print_exc()
        return False


def test_embedding_service():
    """Test embedding service functionality."""
    print("\nTesting Embedding Service...")

    try:
        service = EmbeddingService()
        test_texts = ["This is a test document.", "Another test text for embedding."]

        embeddings = service.get_embeddings(test_texts)
        print(f"✅ Generated {len(embeddings)} embeddings")
        print(f"Embedding dimension: {len(embeddings[0])}")
        return True
    except Exception as e:
        print(f"❌ Embedding service failed: {e}")
        return False


def test_vector_store():
    """Test vector store functionality."""
    print("\nTesting Vector Store...")

    try:
        import shutil
        import time

        # Use a unique directory name to avoid conflicts
        test_db_dir = Path(f"./test_chroma_db_{int(time.time())}")

        store = VectorStore(persist_directory=str(test_db_dir))

        # Test documents
        test_docs = [
            {
                'id': 'test_doc_1',
                'content': 'This is a test document about postal services.',
                'source': 'test.md',
                'page': '1',
                'title': 'Test Document'
            },
            {
                'id': 'test_doc_2',
                'content': 'Another document about mail delivery procedures.',
                'source': 'test.md',
                'page': '2',
                'title': 'Test Document'
            }
        ]

        # Generate embeddings
        embedding_service = EmbeddingService()
        embeddings = embedding_service.get_embeddings([doc['content'] for doc in test_docs])

        # Add to store
        store.add_documents(test_docs, embeddings)
        print("✅ Added test documents to vector store")

        # Test search
        query_embedding = embedding_service.get_embedding("postal services")
        results = store.search(query_embedding, n_results=2)
        print(f"✅ Search returned {len(results['results'])} results")

        # Clean up - try multiple times in case of file locking
        for _ in range(3):
            try:
                if test_db_dir.exists():
                    shutil.rmtree(test_db_dir)
                break
            except:
                time.sleep(0.5)

        return True

    except Exception as e:
        print(f"❌ Vector store test failed: {e}")
        return False


def test_retrieval_system():
    """Test retrieval system functionality."""
    print("\nTesting Retrieval System...")

    try:
        # Set up components
        embedding_service = EmbeddingService()
        vector_store = VectorStore(persist_directory="./test_retrieval_db")

        # Clear any existing data
        vector_store.clear_collection()

        # Add test data
        test_docs = [
            {
                'id': 'doc_1',
                'content': 'Postal services include letter delivery and package handling.',
                'source': 'manual.md',
                'page': '10'
            },
            {
                'id': 'doc_2',
                'content': 'Money orders can be sent through post offices for secure payment.',
                'source': 'manual.md',
                'page': '15'
            }
        ]

        embeddings = embedding_service.get_embeddings([doc['content'] for doc in test_docs])
        vector_store.add_documents(test_docs, embeddings)

        # Test retrieval
        retriever = RAGRetriever(embedding_service, vector_store)
        results = retriever.retrieval_system.retrieve("How do I send money through post?", top_k=2)

        print(f"✅ Retrieval returned {len(results)} results")
        if results:
            print(f"Top result score: {results[0]['score']:.3f}")

        # Clean up
        vector_store.clear_collection()
        return True

    except Exception as e:
        print(f"❌ Retrieval system test failed: {e}")
        return False


def test_chatbot():
    """Test chatbot functionality."""
    print("\nTesting Chatbot...")

    try:
        # Set up minimal test environment
        embedding_service = EmbeddingService()
        vector_store = VectorStore(persist_directory="./test_chatbot_db")
        vector_store.clear_collection()

        # Add minimal test data
        test_docs = [
            {
                'id': 'chat_doc_1',
                'content': 'Post offices provide various services including letter posting, package delivery, and money transfer services.',
                'source': 'overview.md',
                'page': '1'
            }
        ]

        embeddings = embedding_service.get_embeddings([doc['content'] for doc in test_docs])
        vector_store.add_documents(test_docs, embeddings)

        # Test chatbot
        retriever = RAGRetriever(embedding_service, vector_store)
        chatbot = RAGChatbot(retriever)
        chat_session = ChatSession(chatbot)

        response = chat_session.send_message("What services do post offices provide?")
        print("✅ Chatbot generated response:")
        print(f"Response: {response[:200]}...")

        # Clean up
        vector_store.clear_collection()
        return True

    except Exception as e:
        print(f"❌ Chatbot test failed: {e}")
        return False


def run_all_tests():
    """Run all system tests."""
    print("🧪 Running RAG System Tests")
    print("=" * 50)

    # Check for API key
    if not os.getenv("OPENAI_API_KEY"):
        print("❌ OPENAI_API_KEY environment variable not set")
        print("Please set your OpenAI API key in a .env file")
        return False

    tests = [
        ("Document Processor", test_document_processor),
        ("Embedding Service", test_embedding_service),
        ("Vector Store", test_vector_store),
        ("Retrieval System", test_retrieval_system),
        ("Chatbot", test_chatbot)
    ]

    results = []
    for test_name, test_func in tests:
        try:
            result = test_func()
            results.append((test_name, result))
        except Exception as e:
            print(f"❌ {test_name} crashed: {e}")
            results.append((test_name, False))

    # Summary
    print("\n" + "=" * 50)
    print("TEST RESULTS SUMMARY")
    print("=" * 50)

    passed = 0
    total = len(results)

    for test_name, result in results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{test_name}: {status}")
        if result:
            passed += 1

    print(f"\nOverall: {passed}/{total} tests passed")

    if passed == total:
        print("🎉 All tests passed! The RAG system is ready to use.")
        return True
    else:
        print("⚠️  Some tests failed. Please check the errors above.")
        return False


if __name__ == "__main__":
    success = run_all_tests()
    sys.exit(0 if success else 1)