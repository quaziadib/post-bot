#!/usr/bin/env python3
"""
Inspect document chunks created by the RAG system.

This script loads documents and shows the chunks that would be created
without generating embeddings or setting up the full chatbot.
"""

import os
import sys
from pathlib import Path
from typing import List, Dict, Any
import re
import tiktoken

class ChunkInspector:
    """Inspect document chunks without full RAG setup."""

    def __init__(self, chunk_size: int = 1000, chunk_overlap: int = 200):
        self.chunk_size = chunk_size
        self.chunk_overlap = chunk_overlap
        self.encoding = tiktoken.get_encoding("cl100k_base")

    def load_documents(self, data_dir: str) -> List[Dict[str, str]]:
        """Load markdown documents."""
        documents = []
        data_path = Path(data_dir)

        if not data_path.exists():
            print(f"❌ Data directory not found: {data_dir}")
            return []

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
                print(f"✅ Loaded: {md_file.name} ({len(content)} chars)")

            except Exception as e:
                print(f"❌ Error loading {md_file}: {e}")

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
        """Create chunks from text."""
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
        max_chunks = 20

        while start < len(tokens) and len(chunks) < max_chunks:
            end = min(start + self.chunk_size, len(tokens))
            chunk_tokens = tokens[start:end]
            chunk_text = self.encoding.decode(chunk_tokens)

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

            new_start = end - self.chunk_overlap
            if new_start <= start:
                break
            start = new_start

        return chunks

    def inspect_documents(self, data_dir: str = "data-md"):
        """Inspect all documents and their chunks."""
        print("🔍 Document Chunk Inspector")
        print("=" * 50)

        documents = self.load_documents(data_dir)
        if not documents:
            return

        total_chunks = 0
        all_chunks = []

        print(f"\n📊 Processing {len(documents)} documents...\n")

        for doc in documents:
            print(f"📄 {doc['filename']}")
            print(f"   Title: {doc['title']}")
            print(f"   Content length: {len(doc['content'])} characters")

            pages = self.split_by_pages(doc['content'])
            print(f"   Pages found: {len(pages)}")

            doc_chunks = []
            for page in pages[:5]:  # Limit pages for inspection
                page_metadata = {
                    'filename': doc['filename'],
                    'source': doc['source'],
                    'title': doc['title'],
                    'page_num': page['page_num']
                }
                page_chunks = self.create_chunks(page['content'], page_metadata)
                doc_chunks.extend(page_chunks)

            print(f"   Chunks created: {len(doc_chunks)}")
            total_chunks += len(doc_chunks)
            all_chunks.extend(doc_chunks)

            # Show sample chunks
            if doc_chunks:
                print("   Sample chunks:")
                for i, chunk in enumerate(doc_chunks[:2]):
                    content_preview = chunk['content'][:80] + "..." if len(chunk['content']) > 80 else chunk['content']
                    print(f"     {i+1}. [{chunk['token_count']} tokens] {content_preview}")

            print()

        print(f"📈 SUMMARY:")
        print(f"   Total documents: {len(documents)}")
        print(f"   Total chunks: {total_chunks}")
        print(f"   Average chunks per document: {total_chunks / len(documents):.1f}")

        # Show detailed chunk list
        print(f"\n📋 All {len(all_chunks)} chunks:")
        print("-" * 80)
        for i, chunk in enumerate(all_chunks):
            metadata = chunk['metadata']
            print(f"{i+1:3d}. {metadata.get('filename', 'Unknown')[:30]:30} | "
                  f"Page {metadata.get('page_num', '?'):>3} | "
                  f"{chunk['token_count']:4d} tokens | "
                  f"{len(chunk['content']):5d} chars")

        return all_chunks

def main():
    """Main function."""
    inspector = ChunkInspector()
    chunks = inspector.inspect_documents()

    if chunks:
        print(f"\n✅ Inspection complete! Created {len(chunks)} chunks.")

        # Option to save chunks to file
        save = input("\nSave chunk details to file? (y/n): ").lower().strip()
        if save == 'y':
            with open('chunks_inspection.txt', 'w', encoding='utf-8') as f:
                f.write("Document Chunk Inspection Report\n")
                f.write("=" * 50 + "\n\n")

                for i, chunk in enumerate(chunks):
                    metadata = chunk['metadata']
                    f.write(f"Chunk {i+1}:\n")
                    f.write(f"  File: {metadata.get('filename', 'Unknown')}\n")
                    f.write(f"  Page: {metadata.get('page_num', '?')}\n")
                    f.write(f"  Tokens: {chunk['token_count']}\n")
                    f.write(f"  Content: {chunk['content'][:200]}{'...' if len(chunk['content']) > 200 else ''}\n\n")

            print("✅ Saved to chunks_inspection.txt")

if __name__ == "__main__":
    main()