"""
Embeddings Module  
Generates vector embeddings using sentence-transformers.
"""

from sentence_transformers import SentenceTransformer
from typing import List
import os


class EmbeddingsModel:
    """Generates embeddings for text documents."""
    
    def __init__(self, model_name: str = "intfloat/multilingual-e5-base"):
        """
        Initialize embeddings model.
        
        Args:
            model_name: HuggingFace model name for embeddings
        """
        self.model_name = model_name
        print(f"Loading embedding model: {model_name}")
        self.model = SentenceTransformer(model_name)
        print(f"✓ Model loaded successfully")
        
    def embed_documents(self, texts: List[str]) -> List[List[float]]:
        """
        Generate embeddings for multiple documents.
        
        Args:
            texts: List of text strings
            
        Returns:
            List of embedding vectors
        """
        embeddings = self.model.encode(
            texts,
            show_progress_bar=True,
            convert_to_numpy=True
        )
        return embeddings.tolist()
    
    def embed_query(self, text: str) -> List[float]:
        """
        Generate embedding for a single query.
        
        Args:
            text: Query text
            
        Returns:
            Embedding vector
        """
        embedding = self.model.encode(text, convert_to_numpy=True)
        return embedding.tolist()


if __name__ == "__main__":
    # Test
    model = EmbeddingsModel()
    test_texts = ["Какая ставка НДС в Израиле?", "VAT rate in Israel"]
    embeddings = model.embed_documents(test_texts)
    print(f"Generated {len(embeddings)} embeddings")
