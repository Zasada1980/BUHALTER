"""
Simplified Gradio Interface for Israeli Accountant AI
Gradio 6.x compatible version with working chat
"""

import gradio as gr
import os
import sys
from pathlib import Path

# Add project root to path
sys.path.append(str(Path(__file__).parent.parent))

from src.rag.chain import RAGChain
from dotenv import load_dotenv

# Load environment
load_dotenv()

# Initialize RAG chain
print("Loading Israeli Accountant AI...")
rag_chain = RAGChain(
    embedding_model_name=os.getenv("EMBEDDING_MODEL", "intfloat/multilingual-e5-base"),
    llm_model_name=os.getenv("MODEL_NAME", "mistral"),
    ollama_base_url=os.getenv("OLLAMA_BASE_URL", "http://localhost:11434"),
    vectorstore_path=os.getenv("CHROMA_PERSIST_DIR", "./data/vectorstore"),
    collection_name=os.getenv("COLLECTION_NAME", "israeli_accounting_docs")
)


def format_sources(sources: list, distances: list) -> str:
    """Format sources with relevance scores."""
    if not sources:
        return ""
    
    sources_md = "\n\n---\n### 📚 Источники:\n\n"
    for i, (metadata, distance) in enumerate(zip(sources[:3], distances[:3]), 1):
        source_name = metadata.get('source', 'Unknown')
        chunk_idx = metadata.get('chunk_index', 0)
        relevance = max(0, min(100, int((1 - distance) * 100)))
        
        sources_md += f"**{i}. {source_name}**  \n"
        sources_md += f"   📍 Фрагмент #{chunk_idx + 1} | "
        sources_md += f"📊 Релевантность: {relevance}%\n\n"
    
    return sources_md


def respond(message, chat_history):
    """Process message and return response."""
    if not message.strip():
        return "", chat_history
    
    # Initialize history if None
    if chat_history is None:
        chat_history = []
    
    try:
        # Query RAG
        result = rag_chain.query(message, n_results=5, temperature=0.1)
        
        # Format answer
        answer = result['answer']
        answer += format_sources(result['sources'], result['distances'])
        
        # GRADIO 6.x REQUIRES DICTIONARY FORMAT
        chat_history.append({"role": "user", "content": message})
        chat_history.append({"role": "assistant", "content": answer})
        
        return "", chat_history
        
    except Exception as e:
        error_msg = f"❌ **Ошибка:** {str(e)}\n\nПроверьте что Ollama запущен и модель загружена."
        chat_history.append({"role": "user", "content": message})
        chat_history.append({"role": "assistant", "content": error_msg})
        return "", chat_history


# Create interface
with gr.Blocks(title="Israeli Accountant AI") as demo:
    
    gr.HTML("""
        <div style="text-align: center; margin: 20px;">
            <h1>🇮🇱 Israeli Accountant AI</h1>
            <p style="font-size: 18px; color: #666;">
                Ваш ИИ-ассистент по бухгалтерии и налогам Израиля
            </p>
        </div>
    """)
    
    chatbot = gr.Chatbot(value=[], height=500, label="Диалог")
    
    with gr.Row():
        txt = gr.Textbox(
            show_label=False,
            placeholder="Введите ваш вопрос...",
            scale=9
        )
        submit = gr.Button("📤 Отправить", scale=1, variant="primary")
    
    clear = gr.Button("🗑️ Очистить чат")
    
    # Examples
    gr.Examples(
        examples=[
            "Какая ставка НДС в Израиле?",
            "Какие ставки Битуах Леуми для самозанятых в 2025?",
            "Какие документы нужны для годовой отчётности компании?",
            "Что такое расширительный приказ (צו הרחבה)?",
            "Какие штрафы за несвоевременную подачу отчётности?",
        ],
        inputs=txt
    )
    
    # Event handlers
    txt.submit(respond, [txt, chatbot], [txt, chatbot])
    submit.click(respond, [txt, chatbot], [txt, chatbot])
    clear.click(lambda: (None, []), None, [txt, chatbot], queue=False)
    
    gr.HTML("""
        <div style="text-align: center; margin-top: 30px; color: #666;">
            <p>🚀 Powered by Ollama + ChromaDB + Gradio</p>
            <p>📚 База знаний: 10 документов по законодательству Израиля</p>
        </div>
    """)

if __name__ == "__main__":
    print("\n" + "="*60)
    print("🚀 Starting Israeli Accountant AI Interface...")
    print("="*60)
    print("\n📍 Access at: http://localhost:7860")
    print("🛑 Press Ctrl+C to stop\n")
    
    demo.launch(
        server_name="0.0.0.0",
        server_port=7860,
        share=False
    )
