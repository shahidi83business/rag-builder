from typing import List

def get_project_requirements(
    infrastructure_mode: str,
    vector_db: str,
    embedding_provider: str,
    llm_provider: str,
    use_reranker: bool
) -> List[str]:
    """تولید فهرست پکیج‌های متناسب با معماری پروژه."""
    reqs = ["fastapi>=0.110.0", "uvicorn>=0.29.0", "pydantic>=2.0.0"]

    if infrastructure_mode == "api_managed":
        reqs.extend(["httpx>=0.27.0", "python-dotenv>=1.0.0"])
        
        if "pinecone" in vector_db.lower():
            reqs.append("pinecone-client>=3.0.0")
        else:
            reqs.append("qdrant-client>=1.8.0")

        if "openai" in [embedding_provider, llm_provider]:
            reqs.append("openai>=1.20.0")
        if llm_provider == "anthropic":
            reqs.append("anthropic>=0.18.0")
        if use_reranker or embedding_provider == "cohere":
            reqs.append("cohere>=5.0.0")
    else:
        if "qdrant" in vector_db.lower():
            reqs.append("qdrant-client>=1.8.0")
        else:
            reqs.append("chromadb>=0.5.0")
        if use_reranker:
            reqs.append("sentence-transformers>=2.6.0")

    return sorted(set(reqs))