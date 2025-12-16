"""
Document Loader Module
Loads and processes .txt documents from the data/raw directory.
"""

import os
from typing import List
from pathlib import Path


class DocumentLoader:
    """Loads text documents for processing."""
    
    def __init__(self, raw_data_dir: str = "data/raw"):
        """
        Initialize document loader.
        
        Args:
            raw_data_dir: Path to directory containing raw .txt files
        """
        self.raw_data_dir = Path(raw_data_dir)
        
    def load_documents(self) -> List[dict]:
        """
        Load all .txt documents from raw_data_dir.
        
        Returns:
            List of documents with metadata
        """
        documents = []
        
        if not self.raw_data_dir.exists():
            print(f"Warning: {self.raw_data_dir} does not exist")
            return documents
            
        for txt_file in self.raw_data_dir.glob("*.txt"):
            try:
                with open(txt_file, 'r', encoding='utf-8') as f:
                    content = f.read()
                    
                documents.append({
                    'content': content,
                    'metadata': {
                        'source': txt_file.name,
                        'path': str(txt_file),
                        'size': len(content)
                    }
                })
                print(f"✓ Loaded: {txt_file.name} ({len(content)} chars)")
                
            except Exception as e:
                print(f"✗ Error loading {txt_file.name}: {e}")
                
        print(f"\nTotal documents loaded: {len(documents)}")
        return documents


if __name__ == "__main__":
    loader = DocumentLoader()
    docs = loader.load_documents()
