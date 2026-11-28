import json
from typing import Dict, Any, List

def build_rag_config(
    project_name: str,
    infrastructure_mode: str,
    chunking_strategy: str,
    vector_db: str,
    retrieval_strategy: str,
    embedding_provider: str,
    llm_provider: str,
    reranker_label: str,
    include_ui: bool
) -> str:
    """تولید رشته JSON قالب‌بندی‌شده برای پیکربندی RAG."""
    config_data: Dict[str, Any] = {
        "project_name": project_name,
        "infrastructure_mode": infrastructure_mode,
        "chunking": chunking_strategy,
        "vector_db": vector_db,
        "retrieval": retrieval_strategy,
        "embedding_provider": embedding_provider,
        "llm_provider": llm_provider,
        "reranker": reranker_label,
        "ui_enabled": include_ui
    }
    return json.dumps(config_data, indent=2, ensure_ascii=False)

def build_env_example(
    vector_db: str,
    embedding_provider: str,
    llm_provider: str,
    use_reranker: bool
) -> str:
    """تولید خطوط فایل .env.example متناسب با سرویس‌های ابری."""
    lines: List[str] = ["# Environment Variables & API Keys"]
    
    if "pinecone" in vector_db.lower():
        lines.extend(["PINECONE_API_KEY=your_pinecone_key", "PINECONE_INDEX_HOST=your_index_host"])
    else:
        lines.extend(["QDRANT_API_KEY=your_qdrant_cloud_key", "QDRANT_URL=https://your-cluster-url:6333"])

    if embedding_provider in ["openai", "voyage", "cohere"]:
        lines.append(f"{embedding_provider.upper()}_API_KEY=your_embedding_key")
        
    if llm_provider in ["openai", "anthropic", "openrouter"]:
        key_name = f"{llm_provider.upper()}_API_KEY"
        if not any(k.startswith(key_name) for k in lines):
            lines.append(f"{key_name}=your_llm_key")
            
    if use_reranker and not any("COHERE_API_KEY" in k for k in lines):
        lines.append("COHERE_API_KEY=your_cohere_key")

    return "\n".join(lines) + "\n"