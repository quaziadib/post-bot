# Bangladesh Post Office RAG Chatbot

A Retrieval-Augmented Generation (RAG) chatbot that provides intelligent answers about Bangladesh Post Office rules, procedures, and services using official manuals and documents.

## Features

- **Document Processing**: Automatically processes and chunks Bangladesh Post Office markdown documents
- **Vector Search**: Uses OpenAI embeddings and ChromaDB for efficient document retrieval
- **Intelligent Chat**: GPT-powered chatbot with conversation history and context awareness
- **Web Interface**: Streamlit-based chat interface for easy interaction
- **Source Citations**: Responses include page numbers and document references
- **Conversation Memory**: Maintains chat history for contextual responses
- **Modular Architecture**: Clean separation of document processing, embeddings, retrieval, and chat components

## Architecture

The system consists of several key components:

1. **Document Processor** (`src/document_processor.py`): Processes markdown files, splits by pages, and creates overlapping chunks
2. **Embedding Service** (`src/embeddings.py`): Generates vector embeddings using OpenAI's API
3. **Vector Store** (`src/vector_store.py`): Stores and searches document embeddings using ChromaDB
4. **Retrieval System** (`src/retrieval.py`): Combines embeddings and vector search for relevant document retrieval
5. **Chatbot** (`src/chatbot.py`): OpenAI-powered chat interface with RAG integration
6. **Web App** (`src/rag_app.py`): Streamlit interface for the complete system

## Installation

1. **Clone or download the project** and navigate to the directory

2. **Install dependencies**:
```bash
pip install -r requirements.txt
```

3. **Set up environment variables**:
```bash
# Copy the example environment file
cp .env.example .env

# Edit .env and add your OpenAI API key
# OPENAI_API_KEY=your_openai_api_key_here
```

4. **Get OpenAI API Key**:
   - Visit [OpenAI Platform](https://platform.openai.com/api-keys)
   - Create an API key
   - Add it to your `.env` file

## Usage

### Quick Start (Recommended)

Run the standalone chatbot:
```bash
python simple_chatbot.py
```

This provides an immediate, interactive chat experience without complex setup.

### Option 2: Web Interface

Start the Streamlit web interface:
```bash
streamlit run src/rag_app.py
```

This will open a web browser with the chatbot interface.

### Option 3: Command Line Interface

Run the modular command-line chatbot:
```bash
python run_chatbot.py
```

This provides an interactive terminal-based chat experience using the modular components.

### Option 4: Inspect Document Chunks

Examine how documents are chunked without setting up the full system:
```bash
python inspect_chunks.py
```

This shows detailed information about all chunks created from the documents.

### Using the Chatbot

1. **Initialize System**: Click "Initialize System" in the sidebar (web) or it happens automatically (CLI)
2. **Load Documents**: Click "Load Documents" to process the Bangladesh Post Office manuals (web) or it happens automatically (CLI)
3. **Start Chatting**: Ask questions about post office services, rules, and procedures

### Example Questions

- "What are the different classes of postal employees?"
- "How do I send a money order?"
- "What are the rules for postal transfers?"
- "Tell me about pensionable posts in the postal service"
- "What services does the post office provide?"

### Testing the System

Run the comprehensive test suite:
```bash
python test_rag_system.py
```

This will test all components individually and provide a summary of test results.

## Data Sources

The chatbot uses the following Bangladesh Post Office documents located in `data-md/`:

- `Post-Office-Book-vol-01_footnote_enhanced_ocr.md`
- `Post-office-Manual-8_footnote_enhanced_ocr.md`
- `Post-Office-Manual-Vol-1_footnote_enhanced_ocr.md`
- `Railway-mail-Services-7_footnote_enhanced_ocr.md`
- `Summaries-Bank-Rulez_footnote_enhanced_ocr.md`

## Configuration

### Environment Variables

- `OPENAI_API_KEY`: Your OpenAI API key (required)
- `OPENAI_EMBEDDING_MODEL`: Embedding model (default: text-embedding-3-small)
- `OPENAI_CHAT_MODEL`: Chat model (default: gpt-3.5-turbo)

### System Parameters

You can modify these in the respective modules:

- **Chunk Size**: Default 1000 tokens with 200 token overlap
- **Top-K Retrieval**: Default 5 most relevant chunks per query
- **Temperature**: Default 0.1 for consistent responses
- **Max Context Length**: Default 4000 characters for LLM context

## How It Works

### Document Processing Pipeline

1. **Loading**: Markdown files are loaded and parsed
2. **Page Splitting**: Documents are split by page markers
3. **Chunking**: Text is divided into overlapping chunks using token-based splitting
4. **Metadata Extraction**: Each chunk includes source file, page number, and title information

### Retrieval-Augmented Generation

1. **Query Processing**: User questions are converted to embeddings
2. **Vector Search**: Similar document chunks are retrieved from the vector database
3. **Context Assembly**: Relevant chunks are formatted with citations
4. **Response Generation**: GPT model generates answers using retrieved context
5. **Source Citation**: Responses include references to specific pages and documents

### Chat Interface

- **Conversation History**: Maintains context across multiple exchanges
- **System Status**: Shows initialization and document loading status
- **Error Handling**: Graceful handling of API errors and missing information

## API Usage and Costs

The system uses OpenAI's API with the following approximate costs:

- **Embeddings** (text-embedding-3-small): ~$0.02 per 1K tokens
- **Chat** (gpt-3.5-turbo): ~$0.002 per 1K tokens

For a typical setup with ~100K tokens of documents:
- Initial embedding: ~$2.00
- Per chat message: ~$0.01-0.05

## Troubleshooting

### Common Issues

1. **"OpenAI API key not found"**
   - Ensure `.env` file exists with `OPENAI_API_KEY=your_key_here`
   - Restart the application after adding the key

2. **"No markdown files found"**
   - Check that `data-md/` directory exists and contains `.md` files
   - Ensure files are readable

3. **"Document loading failed"**
   - Check file permissions
   - Verify markdown files are not corrupted
   - Check available disk space for vector database

4. **Slow responses**
   - Reduce chunk size or top-k retrieval count
   - Use a smaller embedding model
   - Check your internet connection for API calls

### Logs and Debugging

- Enable debug logging by setting log level to DEBUG in the modules
- Check the `chroma_db/` directory for vector database files
- Use the test script to isolate component issues

## Development

### Project Structure

```
├── src/
│   ├── document_processor.py    # Document chunking and processing
│   ├── embeddings.py           # OpenAI embedding service
│   ├── vector_store.py         # ChromaDB vector database
│   ├── retrieval.py            # Document retrieval system
│   ├── chatbot.py              # Chat interface with RAG
│   └── rag_app.py              # Streamlit web application
├── data-md/                    # Bangladesh Post Office documents
├── test_rag_system.py          # Comprehensive test suite
├── requirements.txt            # Python dependencies
├── .env.example               # Environment template
└── README.md                  # This file
```

### Adding New Documents

1. Place new markdown files in `data-md/` directory
2. Run the application and click "Load Documents"
3. The system will automatically process and index new files

### Customizing the System

- **Modify chunking**: Edit `DocumentProcessor` parameters
- **Change models**: Update model names in respective services
- **Adjust retrieval**: Modify top-k and similarity thresholds
- **Customize prompts**: Edit system prompts in `Chatbot` class

## Dependencies

- `openai`: OpenAI API client
- `langchain`: LLM framework components
- `chromadb`: Vector database
- `streamlit`: Web interface
- `tiktoken`: Token counting for text splitting
- `python-dotenv`: Environment variable management
- `tenacity`: Retry logic for API calls

## License

This project is provided as-is for educational and informational purposes.

## Contributing

Feel free to submit issues, feature requests, or pull requests to improve the system.