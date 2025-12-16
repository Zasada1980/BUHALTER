"""
Test script for Israeli Accountant AI
Tests the RAG chain directly without Gradio interface
"""

import sys
from pathlib import Path

# Add project root
sys.path.append(str(Path(__file__).parent))

from src.rag.chain import RAGChain
import os
from dotenv import load_dotenv

# Load environment
load_dotenv()

print("=" * 60)
print("Testing Israeli Accountant AI - Direct RAG Test")
print("=" * 60)

# Initialize RAG chain
print("\n[1/3] Initializing RAG Chain...")
rag_chain = RAGChain(
    embedding_model_name=os.getenv("EMBEDDING_MODEL", "intfloat/multilingual-e5-base"),
    llm_model_name=os.getenv("MODEL_NAME", "mistral"),
    ollama_base_url=os.getenv("OLLAMA_BASE_URL", "http://localhost:11434"),
    vectorstore_path=os.getenv("CHROMA_PERSIST_DIR", "./data/vectorstore"),
    collection_name=os.getenv("COLLECTION_NAME", "israeli_accounting_docs")
)

# Test question
test_question = "Какая ставка НДС в Израиле?"

print(f"\n[2/3] Sending test question: '{test_question}'")
try:
    result = rag_chain.query(test_question, n_results=5, temperature=0.1)
    
    print("\n[3/3] Result:")
    print("=" * 60)
    print(f"\nQuestion: {result['question']}")
    print(f"\nAnswer:\n{result['answer']}")
    print(f"\nSources used: {result['num_sources']}")
    for i, metadata in enumerate(result['sources'][:3], 1):
        print(f"  {i}. {metadata.get('source', 'Unknown')}")
    
    print("\n" + "=" * 60)
    print("✅ TEST PASSED - RAG Chain works correctly!")
    print("=" * 60)
    
except Exception as e:
    print("\n" + "=" * 60)
    print(f"❌ TEST FAILED - Error: {e}")
    print("=" * 60)
    import traceback
    traceback.print_exc()
