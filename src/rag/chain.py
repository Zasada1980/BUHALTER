"""
RAG Chain Module
Orchestrates retrieval and generation for question-answering.
"""

import os
import sys
from pathlib import Path

# Add project root to path
sys.path.append(str(Path(__file__).parent.parent.parent))

from src.rag.embeddings import EmbeddingsModel
from src.rag.retriever import DocumentRetriever
from src.llm.model import OllamaModel
from src.prompts.templates import SYSTEM_PROMPT, format_rag_prompt, format_documents_as_context


class RAGChain:
    """RAG chain for question answering."""
    
    def __init__(
        self,
        embedding_model_name: str = "intfloat/multilingual-e5-base",
        llm_model_name: str = "mistral",
        ollama_base_url: str = "http://localhost:11434",
        vectorstore_path: str = "data/vectorstore",
        collection_name: str = "israeli_accounting_docs"
    ):
        """
        Initialize RAG chain.
        
        Args:
            embedding_model_name: HuggingFace embedding model
            llm_model_name: Ollama model name
            ollama_base_url: Ollama API URL
            vectorstore_path: Path to ChromaDB
            collection_name: Collection name
        """
        print("Initializing RAG Chain...")
        
        # Initialize components
        self.embeddings = EmbeddingsModel(embedding_model_name)
        self.retriever = DocumentRetriever(vectorstore_path, collection_name)
        self.llm = OllamaModel(ollama_base_url, llm_model_name)
        
        print("✓ RAG Chain initialized")
        
    def query(
        self,
        question: str,
        n_results: int = 5,
        temperature: float = 0.1
    ) -> dict:
        """
        Query the RAG chain.
        
        Args:
            question: User question
            n_results: Number of documents to retrieve
            temperature: LLM temperature
            
        Returns:
            Dictionary with answer, sources, and metadata
        """
        # Generate query embedding
        query_embedding = self.embeddings.embed_query(question)
        
        # Retrieve relevant documents
        retrieval_results = self.retriever.retrieve(
            query_embedding,
            n_results=n_results
        )
        
        # Format documents as context
        context = format_documents_as_context(retrieval_results['documents'])
        
        # Build prompt
        prompt = format_rag_prompt(context, question)
        
        # Generate answer
        answer = self.llm.generate(
            prompt=prompt,
            system_prompt=SYSTEM_PROMPT,
            temperature=temperature,
            max_tokens=1000
        )
        
        # Return structured response
        return {
            'question': question,
            'answer': answer,
            'sources': retrieval_results['metadatas'],
            'num_sources': len(retrieval_results['documents']),
            'distances': retrieval_results['distances']
        }


if __name__ == "__main__":
    # Test
    chain = RAGChain()
    result = chain.query("Какая ставка НДС в Израиле?")
    print(f"\nQuestion: {result['question']}")
    print(f"Answer: {result['answer']}")
    print(f"Sources: {result['num_sources']} documents")
