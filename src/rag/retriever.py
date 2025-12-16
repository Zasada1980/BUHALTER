"""
Retriever Module
Retrieves relevant documents from ChromaDB vector store.
"""

import chromadb
from chromadb.config import Settings
from typing import List, Dict
import os


class DocumentRetriever:
    """Retrieves relevant documents using vector similarity search."""
    
    def __init__(
        self,
        persist_directory: str = "data/vectorstore",
        collection_name: str = "israeli_accounting_docs"
    ):
        """
        Initialize document retriever.
        
        Args:
            persist_directory: Directory for ChromaDB persistence
            collection_name: Name of the collection
        """
        self.persist_directory = persist_directory
        self.collection_name = collection_name
        
        # Initialize ChromaDB client
        self.client = chromadb.PersistentClient(path=persist_directory)
        
        try:
            self.collection = self.client.get_collection(name=collection_name)
            print(f"✓ Connected to existing collection: {collection_name}")
        except:
            self.collection = None
            print(f"⚠ Collection '{collection_name}' not found. Create it first.")
            
    def add_documents(
        self,
        documents: List[str],
        embeddings: List[List[float]],
        metadatas: List[Dict] = None,
        ids: List[str] = None
    ):
        """
        Add documents to the collection.
        
        Args:
            documents: List of document texts
            embeddings: List of embedding vectors
            metadatas: Optional metadata for each document
            ids: Optional IDs for each document
        """
        if self.collection is None:
            self.collection = self.client.create_collection(
                name=self.collection_name,
                metadata={"description": "Israeli accounting documents"}
            )
            
        if ids is None:
            ids = [f"doc_{i}" for i in range(len(documents))]
            
        self.collection.add(
            documents=documents,
            embeddings=embeddings,
            metadatas=metadatas or [{}] * len(documents),
            ids=ids
        )
        print(f"✓ Added {len(documents)} documents to collection")
        
    def retrieve(
        self,
        query_embedding: List[float],
        n_results: int = 5
    ) -> Dict:
        """
        Retrieve relevant documents for a query.
        
        Args:
            query_embedding: Embedding vector of the query
            n_results: Number of results to return
            
        Returns:
            Dictionary with documents, metadatas, and distances
        """
        if self.collection is None:
            raise ValueError("Collection not initialized")
            
        results = self.collection.query(
            query_embeddings=[query_embedding],
            n_results=n_results
        )
        
        return {
            'documents': results['documents'][0],
            'metadatas': results['metadatas'][0],
            'distances': results['distances'][0]
        }


if __name__ == "__main__":
    retriever = DocumentRetriever()
    print(f"Retriever initialized")
