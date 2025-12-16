"""
Data Preparation Script
Loads documents, splits into chunks, generates embeddings, and stores in ChromaDB.
"""

import os
import sys
from pathlib import Path

# Add project root to path
sys.path.append(str(Path(__file__).parent.parent))

from src.data_processing.document_loader import DocumentLoader
from src.data_processing.text_splitter import TextSplitter
from src.rag.embeddings import EmbeddingsModel
from src.rag.retriever import DocumentRetriever
from dotenv import load_dotenv

# Load environment
load_dotenv()

def prepare_data():
    """Main data preparation pipeline."""
    
    print("=" * 60)
    print("ISRAELI ACCOUNTANT AI - Data Preparation")
    print("=" * 60)
    
    # Step 1: Load documents
    print("\n[1/4] Loading documents...")
    loader = DocumentLoader("data/raw")
    documents = loader.load_documents()
    
    if not documents:
        print("❌ No documents found in data/raw/")
        return
    
    # Step 2: Split into chunks
    print("\n[2/4] Splitting into chunks...")
    splitter = TextSplitter(chunk_size=1000, chunk_overlap=200)
    chunks = splitter.split_documents(documents)
    
    # Step 3: Generate embeddings
    print("\n[3/4] Generating embeddings...")
    embedding_model = EmbeddingsModel(
        os.getenv("EMBEDDING_MODEL", "intfloat/multilingual-e5-base")
    )
    
    texts = [chunk['content'] for chunk in chunks]
    embeddings = embedding_model.embed_documents(texts)
    
    # Step 4: Store in ChromaDB
    print("\n[4/4] Storing in ChromaDB...")
    retriever = DocumentRetriever(
        persist_directory=os.getenv("CHROMA_PERSIST_DIR", "data/vectorstore"),
        collection_name=os.getenv("COLLECTION_NAME", "israeli_accounting_docs")
    )
    
    # Prepare metadata and IDs
    metadatas = [chunk['metadata'] for chunk in chunks]
    ids = [f"chunk_{i}" for i in range(len(chunks))]
    
    retriever.add_documents(
        documents=texts,
        embeddings=embeddings,
        metadatas=metadatas,
        ids=ids
    )
    
    print("\n" + "=" * 60)
    print("✅ DATA PREPARATION COMPLETE!")
    print("=" * 60)
    print(f"Total documents: {len(documents)}")
    print(f"Total chunks: {len(chunks)}")
    print(f"Ready for queries!")
    print("=" * 60)

if __name__ == "__main__":
    prepare_data()
