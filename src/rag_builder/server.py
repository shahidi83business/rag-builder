import os
import json
from pathlib import Path
from typing import Dict, Any, List, Optional
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("rag-builder")

# مسیر پوشه ریشه پروژه و مهارت‌ها
ROOT_DIR = Path(__file__).resolve().parents[2]
SKILLS_DIR = ROOT_DIR / "skills"

# کاتالوگ جامع تمام مهارت‌های موجود
RAG_SKILLS_CATALOG = {
    "chunking": [
        "semantic-chunking",
        "hierarchical-chunking",
        "sliding-window-chunking",
        "contextual-chunk-headers",
        "choosing-a-chunking-framework"
    ],
    "retrieval": [
        "hybrid-search-bm25-dense",
        "multi-pass-retrieval-with-reranking",
        "query-transformation-strategies",
        "hyde-hypothetical-document-embeddings",
        "hype-hypothetical-prompt-embeddings",
        "self-rag",
        "crag-corrective-rag",
        "raptor-hierarchical-retrieval",
        "context-enrichment-window",
        "adaptive-retrieval",
        "graph-rag",
        "explainable-retrieval"
    ],
    "vector_databases": [
        "qdrant-setup-rag",
        "qdrant-for-production-rag",
        "choosing-vector-db-by-datatype"
    ],
    "data_type_handling": [
        "rag-for-code-documentation",
        "rag-for-multimodal-content"
    ],
    "performance_optimization": [
        "optimize-retrieval-latency"
    ],
    "rag_agents": [
        "agentic-rag-routing",
        "multi-agent-rag-orchestration"
    ],
    "evaluation_metrics": [
        "retrieval-evaluation-metrics",
        "generation-evaluation-metrics",
        "rag-evaluation-frameworks"
    ],
    "deployment": [
        "production-rag-deployment",
        "index-versioning-and-reindexing"
    ],
    "ui_components": [
        "dashboard-layout",
        "data-tables",
        "empty-and-loading-states",
        "settings-pages",
        "forms-and-validation",
        "modals-and-dialogs"
    ]
}

@mcp.tool()
def get_all_skills_inventory() -> Dict[str, List[str]]:
    """فهرست دسته‌بندی‌شده از تمام مهارت‌های موجود در ریپازیتوری."""
    return RAG_SKILLS_CATALOG

@mcp.tool()
def read_skill_markdown(skill_slug: str) -> str:
    """
    خواندن متن خام مستندات یک مهارت جهت آموزش مستقیم به Agent.
    مثال: 'semantic-chunking' یا 'crag-corrective-rag'
    """
    matches = list(SKILLS_DIR.rglob(f"{skill_slug}/SKILL.md"))
    if not matches:
        return f"مهارت '{skill_slug}' در مسیر {SKILLS_DIR} یافت نشد."
    with open(matches[0], "r", encoding="utf-8") as f:
        return f.read()

@mcp.tool()
def full_rag_wizard_architect(
    data_type: str,
    query_complexity: str,
    scale: str,
    latency_sensitive: bool = False,
    need_agentic_flow: bool = False,
    need_citations: bool = True
) -> Dict[str, Any]:
    """
    موتور ویزارد تصمیم‌گیری برای ترکیب تمام مهارت‌های RAG.
    
    data_type: 'code', 'multimodal', 'text', 'tabular'
    query_complexity: 'simple', 'multi-hop', 'abstract', 'relationship-heavy'
    scale: 'small' (under 10k docs), 'medium', 'enterprise' (>1M docs)
    latency_sensitive: آیا سیستم باید زیر ۵۰۰ میلی‌ثانیه پاسخ دهد؟
    need_agentic_flow: آیا نیاز به مسیریابی پویای کوئری و چند ایجنت است؟
    """
    plan = {
        "data_handling_skill": None,
        "chunking_strategy": None,
        "vector_db_strategy": None,
        "retrieval_pipeline": [],
        "agentic_layer": None,
        "performance_layer": [],
        "evaluation_metrics": [],
        "deployment_strategy": "production-rag-deployment"
    }

    # ۱. مدیریت نوع داده
    if data_type == "code":
        plan["data_handling_skill"] = "rag-for-code-documentation"
        plan["chunking_strategy"] = "hierarchical-chunking"
    elif data_type == "multimodal":
        plan["data_handling_skill"] = "rag-for-multimodal-content"
        plan["chunking_strategy"] = "contextual-chunk-headers"
    else:
        plan["chunking_strategy"] = "semantic-chunking" if not latency_sensitive else "sliding-window-chunking"

    # ۲. پایگاه داده برداری
    if scale == "enterprise" or not latency_sensitive:
        plan["vector_db_strategy"] = "qdrant-for-production-rag"
    else:
        plan["vector_db_strategy"] = "qdrant-setup-rag"

    # ۳. استراتژی‌های بازیابی
    if query_complexity == "relationship-heavy":
        plan["retrieval_pipeline"].append("graph-rag")
    elif query_complexity == "abstract":
        plan["retrieval_pipeline"].append("raptor-hierarchical-retrieval")
    else:
        plan["retrieval_pipeline"].append("hybrid-search-bm25-dense")

    if not latency_sensitive:
        plan["retrieval_pipeline"].append("multi-pass-retrieval-with-reranking")
        plan["retrieval_pipeline"].append("crag-corrective-rag")

    if need_citations:
        plan["retrieval_pipeline"].append("explainable-retrieval")

    # ۴. ایجنت و ارکستراسیون
    if need_agentic_flow:
        plan["agentic_layer"] = "multi-agent-rag-orchestration"
    else:
        plan["agentic_layer"] = "agentic-rag-routing"

    # ۵. بهینه‌سازی و ارزیابی
    if latency_sensitive:
        plan["performance_layer"].append("optimize-retrieval-latency")
    
    plan["evaluation_metrics"] = [
        "retrieval-evaluation-metrics",
        "generation-evaluation-metrics",
        "rag-evaluation-frameworks"
    ]
    plan["deployment_lifecycle"] = "index-versioning-and-reindexing"

    return plan


@mcp.tool()
def scaffold_rag_project(
    project_dir: str,
    project_name: str,
    chunking_strategy: str,
    vector_db: str,
    retrieval_strategy: str,
    use_reranker: bool = True
) -> str:
    """
    تولید ساختار کامل و فایل‌های پایتونی یک سرویس RAG مستقل و آماده استقرار.
    project_dir: مسیر فولدری که پروژه باید در آن ساخته شود (مثلا /home/amirreza/my-rag-app)
    """
    target = Path(project_dir).expanduser().resolve()
    target.mkdir(parents=True, exist_ok=True)

    # ۱. فایل نیازمندی‌ها
    reqs = ["fastapi>=0.110.0", "uvicorn>=0.29.0", "pydantic>=2.0.0"]
    if "qdrant" in vector_db.lower():
        reqs.append("qdrant-client>=1.8.0")
    else:
        reqs.append("chromadb>=0.5.0")
    if use_reranker:
        reqs.append("sentence-transformers>=2.6.0")

    (target / "requirements.txt").write_text("\n".join(reqs), encoding="utf-8")

    # ۲. فایل کانفیگ پایپ‌لاین
    config_data = {
        "project_name": project_name,
        "chunking": chunking_strategy,
        "vector_db": vector_db,
        "retrieval": retrieval_strategy,
        "reranker": "bge-reranker-v2-m3" if use_reranker else "none"
    }
    (target / "rag_config.json").write_text(json.dumps(config_data, indent=2, ensure_ascii=False), encoding="utf-8")

    # ۳. فایل اجرایی FastAPI
    app_code = f'''# Standalone RAG Service Generated by Wizard
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import json

app = FastAPI(title="{project_name} API", version="1.0.0")

with open("rag_config.json", "r", encoding="utf-8") as f:
    CONFIG = json.load(f)

class QueryPayload(BaseModel):
    query: str
    top_k: int = 5

@app.get("/health")
def health_check():
    return {{"status": "ready", "config": CONFIG}}

@app.post("/query")
def execute_rag(payload: QueryPayload):
    # پایپ‌لاین بازیابی بر اساس: {retrieval_strategy}
    # چانکینگ استفاده‌شده: {chunking_strategy}
    # وکتور استور: {vector_db}
    return {{
        "query": payload.query,
        "retrieved_context": [
            f"نمونه کانتکست بازیابی‌شده از کالکشن با استراتژی {retrieval_strategy}"
        ],
        "response": "این یک خروجی آزمایشی از پایپ‌لاین مستقرشده RAG است."
    }}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app:app", host="0.0.0.0", port=8000, reload=True)
'''
    (target / "app.py").write_text(app_code, encoding="utf-8")

    # ۴. فایل Dockerfile
    dockerfile = """FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
EXPOSE 8000
CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"]
"""
    (target / "Dockerfile").write_text(dockerfile, encoding="utf-8")

    return f"پروژه RAG با موفقیت در مسیر زیر ساخته شد:\n{target}\nفایل‌های ساخته‌شده: app.py, requirements.txt, rag_config.json, Dockerfile"
def main():
    mcp.run()

if __name__ == "__main__":
    main()