"""
Document processing pipeline for RAG system.
Handles chunking and preprocessing of markdown documents.
"""

import os
import re
from typing import List, Dict, Tuple
from pathlib import Path
import tiktoken


class DocumentProcessor:
    """Process and chunk markdown documents for RAG system."""
    
    def __init__(self, chunk_size: int = 1000, chunk_overlap: int = 200):
        """
        Initialize document processor.
        
        Args:
            chunk_size: Maximum size of each chunk in tokens
            chunk_overlap: Number of overlapping tokens between chunks
        """
        self.chunk_size = chunk_size
        self.chunk_overlap = chunk_overlap
        self.encoding = tiktoken.get_encoding("cl100k_base")  # GPT-4 encoding
        
    def load_documents(self, data_dir: str) -> List[Dict[str, str]]:
        """
        Load all markdown documents from the data directory.
        
        Args:
            data_dir: Path to directory containing markdown files
            
        Returns:
            List of document dictionaries with metadata
        """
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
                print(f"Loaded document: {md_file.name}")
                
            except Exception as e:
                print(f"Error loading {md_file}: {e}")
                
        return documents
    
    def _extract_title(self, content: str) -> str:
        """Extract title from markdown content."""
        lines = content.split('\n')
        for line in lines[:10]:  # Check first 10 lines
            if line.startswith('# ') and len(line.strip()) > 2:
                return line.strip('# ').strip()
        return "Unknown Document"
    
    def preprocess_text(self, text: str) -> str:
        """
        Clean and preprocess text content.
        
        Args:
            text: Raw text content
            
        Returns:
            Cleaned text
        """
        # Remove excessive whitespace
        text = re.sub(r'\n\s*\n\s*\n', '\n\n', text)
        
        # Clean up page separators
        text = re.sub(r'-{3,}', '---', text)
        
        # Fix common OCR errors
        text = re.sub(r'([a-z])([A-Z])', r'\1 \2', text)  # Add space between joined words
        text = re.sub(r'\s+', ' ', text)  # Normalize whitespace
        
        # Remove excessive punctuation
        text = re.sub(r'\.{3,}', '...', text)
        
        return text.strip()
    
    def split_by_pages(self, content: str) -> List[Dict[str, str]]:
        """
        Split document content by pages.
        
        Args:
            content: Full document content
            
        Returns:
            List of page dictionaries
        """
        pages = []
        page_pattern = r'# Page (\d+(?:\.\d+)?)'
        page_splits = re.split(page_pattern, content)
        
        if len(page_splits) <= 1:
            # No page markers found, treat as single page
            return [{'page_num': '1', 'content': content}]
        
        # First element is content before first page marker
        if page_splits[0].strip():
            pages.append({'page_num': '0', 'content': page_splits[0].strip()})
        
        # Process page pairs (page_num, content)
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
        """
        Create overlapping chunks from text.
        
        Args:
            text: Text to chunk
            metadata: Document metadata
            
        Returns:
            List of chunk dictionaries
        """
        # Tokenize the text
        tokens = self.encoding.encode(text)
        
        if len(tokens) <= self.chunk_size:
            # Text is small enough to be a single chunk
            return [{
                'content': text,
                'metadata': metadata,
                'token_count': len(tokens)
            }]
        
        chunks = []
        start = 0
        
        while start < len(tokens):
            # Calculate end position
            end = min(start + self.chunk_size, len(tokens))
            
            # Extract chunk tokens
            chunk_tokens = tokens[start:end]
            chunk_text = self.encoding.decode(chunk_tokens)
            
            # Try to end at a sentence boundary if possible
            if end < len(tokens):
                chunk_text = self._adjust_chunk_boundary(chunk_text)
            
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
            start = end - self.chunk_overlap
            
        return chunks
    
    def _adjust_chunk_boundary(self, text: str) -> str:
        """Adjust chunk boundary to end at sentence or paragraph."""
        # Try to end at paragraph break
        last_para = text.rfind('\n\n')
        if last_para > len(text) * 0.7:  # If paragraph break is in last 30%
            return text[:last_para + 2]
        
        # Try to end at sentence
        last_sentence = max(
            text.rfind('. '),
            text.rfind('.\n'),
            text.rfind('! '),
            text.rfind('?\n')
        )
        if last_sentence > len(text) * 0.7:  # If sentence break is in last 30%
            return text[:last_sentence + 1]
        
        return text
    
    def process_documents(self, data_dir: str) -> List[Dict[str, str]]:
        """
        Process all documents and create chunks.
        
        Args:
            data_dir: Directory containing markdown files
            
        Returns:
            List of processed chunks with metadata
        """
        print("Loading documents...")
        documents = self.load_documents(data_dir)
        
        all_chunks = []
        
        for doc in documents:
            print(f"Processing {doc['filename']}...")
            
            # Preprocess content
            cleaned_content = self.preprocess_text(doc['content'])
            
            # Split by pages
            pages = self.split_by_pages(cleaned_content)
            
            for page in pages:
                page_metadata = {
                    'filename': doc['filename'],
                    'source': doc['source'],
                    'title': doc['title'],
                    'page_num': page['page_num']
                }
                
                # Create chunks for this page
                page_chunks = self.create_chunks(page['content'], page_metadata)
                all_chunks.extend(page_chunks)
        
        print(f"Created {len(all_chunks)} chunks from {len(documents)} documents")
        return all_chunks
    
    def get_chunk_summary(self, chunks: List[Dict[str, str]]) -> Dict[str, int]:
        """Get summary statistics about chunks."""
        total_chunks = len(chunks)
        total_tokens = sum(chunk['token_count'] for chunk in chunks)
        avg_tokens = total_tokens / total_chunks if total_chunks > 0 else 0
        
        files = set(chunk['metadata']['filename'] for chunk in chunks)
        
        return {
            'total_chunks': total_chunks,
            'total_tokens': total_tokens,
            'average_tokens_per_chunk': round(avg_tokens, 2),
            'unique_files': len(files),
            'files': list(files)
        }


if __name__ == "__main__":
    # Test the document processor
    processor = DocumentProcessor()
    chunks = processor.process_documents("data-md")
    summary = processor.get_chunk_summary(chunks)
    
    print("\n=== Processing Summary ===")
    for key, value in summary.items():
        print(f"{key}: {value}")
    
    # Show sample chunk
    if chunks:
        print("\n=== Sample Chunk ===")
        sample = chunks[0]
        print(f"Content preview: {sample['content'][:200]}...")
        print(f"Metadata: {sample['metadata']}")