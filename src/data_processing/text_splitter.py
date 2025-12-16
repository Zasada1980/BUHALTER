"""
Text Splitter Module
Splits documents into chunks for embedding and retrieval.
"""

from typing import List
import re


class TextSplitter:
    """Splits text into manageable chunks."""
    
    def __init__(self, chunk_size: int = 1000, chunk_overlap: int = 200):
        """
        Initialize text splitter.
        
        Args:
            chunk_size: Maximum size of each chunk in characters
            chunk_overlap: Number of characters to overlap between chunks
        """
        self.chunk_size = chunk_size
        self.chunk_overlap = chunk_overlap
        
    def split_text(self, text: str) -> List[str]:
        """
        Split text into chunks.
        
        Args:
            text: Text to split
            
        Returns:
            List of text chunks
        """
        # Simple character-based splitting with overlap
        chunks = []
        start = 0
        text_length = len(text)
        
        while start < text_length:
            end = start + self.chunk_size
            
            # Try to break at sentence boundary
            if end < text_length:
                # Look for sentence boundaries (., !, ?) within last 100 chars
                potential_end = text[max(end-100, start):end]
                last_period = max(
                    potential_end.rfind('.'),
                    potential_end.rfind('!'),
                    potential_end.rfind('?')
                )
                
                if last_period != -1:
                    end = start + (end - start - 100) + last_period + 1
                    
            chunk = text[start:end].strip()
            if chunk:
                chunks.append(chunk)
                
            start = end - self.chunk_overlap
            
        return chunks
    
    def split_documents(self, documents: List[dict]) -> List[dict]:
        """
        Split multiple documents into chunks.
        
        Args:
            documents: List of documents with 'content' and 'metadata'
            
        Returns:
            List of chunked documents with metadata
        """
        chunked_docs = []
        
        for doc in documents:
            content = doc['content']
            chunks = self.split_text(content)
            
            for i, chunk in enumerate(chunks):
                chunked_docs.append({
                    'content': chunk,
                    'metadata': {
                        **doc['metadata'],
                        'chunk_index': i,
                        'total_chunks': len(chunks)
                    }
                })
                
        print(f"Split {len(documents)} documents into {len(chunked_docs)} chunks")
        return chunked_docs


if __name__ == "__main__":
    # Test
    splitter = TextSplitter(chunk_size=500, chunk_overlap=50)
    test_text = "This is a test. " * 100
    chunks = splitter.split_text(test_text)
    print(f"Created {len(chunks)} chunks from test text")
