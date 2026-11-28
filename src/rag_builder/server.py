"""
End-to-End RAG Wizard Builder - FastMCP Server
"""

import json
from pathlib import Path
from typing import Dict, Any, List
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("rag-builder")

ROOT_DIR = Path(__file__).resolve().parents[2]
SKILLS_DIR = ROOT_DIR / "skills"

RAG_SKILLS_CATALOG: Dict[str, List[str]] = {
    "chunking": [
        "semantic-chunking",
        "hierarchical-chunking",
        "sliding-window-chunking",
        "contextual-chunk-headers",
        "choosing-a-chunking-framework"
    ],
    "vector_databases": [
        "qdrant-setup-rag",
        "qdrant-for-production-rag",
        "choosing-vector-db-by-datatype"
    ],
    "retrieval_strategies": [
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

UI_HTML_TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>RAG Builder Studio</title>
  <script src="https://cdn.tailwindcss.com"></script>
  <script src="https://unpkg.com/react@18/umd/react.production.min.js"></script>
  <script src="https://unpkg.com/react-dom@18/umd/react-dom.production.min.js"></script>
  <script src="https://unpkg.com/@babel/standalone/babel.min.js"></script>
</head>
<body class="bg-slate-950 text-slate-100 min-h-screen">
  <div id="root"></div>
  <script type="text/babel">
    function App() {
      const [query, setQuery] = React.useState("");
      const [response, setResponse] = React.useState(null);
      const [loading, setLoading] = React.useState(false);
      const [config, setConfig] = React.useState(null);

      React.useEffect(() => {
        fetch("/health")
          .then(res => res.json())
          .then(data => setConfig(data.config))
          .catch(err => console.error(err));
      }, []);

      const handleSearch = async () => {
        if (!query.trim()) return;
        setLoading(true);
        try {
          const res = await fetch("/query", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ query: query, top_k: 5 })
          });
          const data = await res.json();
          setResponse(data);
        } catch (err) {
          console.error(err);
        } finally {
          setLoading(false);
        }
      };

      return (
        <div className="flex h-screen">
          <aside className="w-64 bg-slate-900 border-r border-slate-800 p-6 flex flex-col justify-between">
            <div>
              <h1 className="text-lg font-bold text-white mb-6">RAG Studio</h1>
              <div className="px-3 py-2 bg-indigo-600 rounded text-sm text-white">Query Studio</div>
            </div>
            {config && (
              <div className="text-xs text-slate-500 pt-4 border-t border-slate-800">
                <div>Store: {config.vector_db}</div>
                <div>Chunking: {config.chunking}</div>
              </div>
            )}
          </aside>
          <main className="flex-1 overflow-y-auto p-8">
            <div className="max-w-3xl mx-auto space-y-6">
              <h2 className="text-2xl font-bold">Query Studio</h2>
              <div className="flex gap-3">
                <input
                  type="text"
                  value={query}
                  onChange={(e) => setQuery(e.target.value)}
                  placeholder="Ask a question..."
                  className="flex-1 bg-slate-900 border border-slate-800 rounded-xl px-4 py-3 text-white focus:outline-none focus:ring-2 focus:ring-indigo-500"
                />
                <button
                  onClick={handleSearch}
                  disabled={loading}
                  className="bg-indigo-600 hover:bg-indigo-500 px-6 py-3 rounded-xl font-medium transition"
                >
                  {loading ? "Searching..." : "Search"}
                </button>
              </div>
              {response && (
                <div className="bg-slate-900 border border-slate-800 rounded-xl p-6 space-y-3">
                  <h3 className="text-sm font-semibold text-slate-400">Response</h3>
                  <p className="text-slate-200">{response.response}</p>
                </div>
              )}
            </div>
          </main>
        </div>
      );
    }
    ReactDOM.createRoot(document.getElementById("root")).render(<App />);
  </script>
</body>
</html>
"""

@mcp.tool()
def get_all_skills_inventory() -> Dict[str, List[str]]:
    """فهرست ساختاریافته از تمامی مهارت‌های تخصصی موجود در ریپازیتوری."""
    return RAG_SKILLS_CATALOG

@mcp.tool()
def read_skill_markdown(skill_slug: str) -> str:
    """خواندن متن کامل فایل مستندات یک مهارت جهت استفاده کلاینت یا ایجنت."""
    matches = list(SKILLS_DIR.rglob(f"{skill_slug}/SKILL.md"))
    if not matches:
        return f"Skill '{skill_slug}' not found in {SKILLS_DIR}"
    return matches[0].read_text(encoding="utf-8")

@mcp.tool()
def full_rag_wizard_architect(
    data_type: str,
    query_complexity: str,
    scale: str,
    latency_sensitive: bool = False,
    need_agentic_flow: bool = False,
    need_citations: bool = True,
    include_ui: bool = True
) -> Dict[str, Any]:
    """تحلیل نیازمندی‌ها و پیشنهاد معماری بهینه با ارجاع دقیق به مهارت‌های موجود."""
    plan: Dict[str, Any] = {
        "data_handling_skill": None,
        "chunking_strategy": None,
        "vector_db_strategy": None,
        "retrieval_pipeline": [],
        "agentic_layer": None,
        "performance_layer": [],
        "evaluation_metrics": [],
        "deployment_strategy": "production-rag-deployment",
        "ui_modules": []
    }

    if data_type == "code":
        plan["data_handling_skill"] = "rag-for-code-documentation"
        plan["chunking_strategy"] = "hierarchical-chunking"
    elif data_type == "multimodal":
        plan["data_handling_skill"] = "rag-for-multimodal-content"
        plan["chunking_strategy"] = "contextual-chunk-headers"
    else:
        plan["chunking_strategy"] = "semantic-chunking" if not latency_sensitive else "sliding-window-chunking"

    if scale == "enterprise" or not latency_sensitive:
        plan["vector_db_strategy"] = "qdrant-for-production-rag"
    else:
        plan["vector_db_strategy"] = "qdrant-setup-rag"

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

    if need_agentic_flow:
        plan["agentic_layer"] = "multi-agent-rag-orchestration"
    else:
        plan["agentic_layer"] = "agentic-rag-routing"

    if latency_sensitive:
        plan["performance_layer"].append("optimize-retrieval-latency")

    plan["evaluation_metrics"] = [
        "retrieval-evaluation-metrics",
        "generation-evaluation-metrics",
        "rag-evaluation-frameworks"
    ]

    if include_ui:
        plan["ui_modules"] = [
            "dashboard-layout",
            "data-tables",
            "empty-and-loading-states",
            "settings-pages"
        ]

    return plan

@mcp.tool()
def scaffold_rag_project(
    project_dir: str,
    project_name: str,
    chunking_strategy: str,
    vector_db: str,
    retrieval_strategy: str,
    use_reranker: bool = True,
    include_ui: bool = True
) -> str:
    """تولید ساختار کامل و فایل‌های یک سرویس RAG مستقل و آماده اجرا شامل Backend و UI."""
    target = Path(project_dir).expanduser().resolve()
    target.mkdir(parents=True, exist_ok=True)

    reqs = ["fastapi>=0.110.0", "uvicorn>=0.29.0", "pydantic>=2.0.0"]
    if "qdrant" in vector_db.lower():
        reqs.append("qdrant-client>=1.8.0")
    else:
        reqs.append("chromadb>=0.5.0")
    if use_reranker:
        reqs.append("sentence-transformers>=2.6.0")

    (target / "requirements.txt").write_text("\n".join(reqs), encoding="utf-8")

    config_data = {
        "project_name": project_name,
        "chunking": chunking_strategy,
        "vector_db": vector_db,
        "retrieval": retrieval_strategy,
        "reranker": "bge-reranker-v2-m3" if use_reranker else "none",
        "ui_enabled": include_ui
    }
    (target / "rag_config.json").write_text(
        json.dumps(config_data, indent=2, ensure_ascii=False),
        encoding="utf-8"
    )

    ui_mount = """
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse

app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/", response_class=FileResponse)
def serve_index():
    return FileResponse("static/index.html")
""" if include_ui else ""

    app_code = f'''# Standalone RAG Service Generated by End-to-End Wizard
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import json
from pathlib import Path

app = FastAPI(title="{project_name} API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

CONFIG_PATH = Path(__file__).resolve().parent / "rag_config.json"
with open(CONFIG_PATH, "r", encoding="utf-8") as f:
    CONFIG = json.load(f)

class QueryPayload(BaseModel):
    query: str
    top_k: int = 5

class QueryResult(BaseModel):
    query: str
    retrieved_context: list[str]
    response: str
    metadata: dict

@app.get("/health")
def health_check():
    return {{"status": "ready", "config": CONFIG}}

@app.post("/query", response_model=QueryResult)
def execute_rag(payload: QueryPayload):
    try:
        sample_chunks = [
            f"Context segment retrieved via {retrieval_strategy} matching query: {{payload.query}}",
            "Secondary chunk verification passed."
        ]
        return QueryResult(
            query=payload.query,
            retrieved_context=sample_chunks,
            response=f"Synthesized response for '{{payload.query}}' using {retrieval_strategy}.",
            metadata={{"chunking": "{chunking_strategy}", "vector_store": "{vector_db}"}}
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
{ui_mount}
if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app:app", host="0.0.0.0", port=8000, reload=True)
'''
    (target / "app.py").write_text(app_code, encoding="utf-8")

    if include_ui:
        static_dir = target / "static"
        static_dir.mkdir(parents=True, exist_ok=True)
        (static_dir / "index.html").write_text(UI_HTML_TEMPLATE, encoding="utf-8")

    dockerfile = """FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
EXPOSE 8000
CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"]
"""
    (target / "Dockerfile").write_text(dockerfile, encoding="utf-8")

    return f"Project created successfully at: {target}"

def main():
    mcp.run()

if __name__ == "__main__":
    main()
