"""
End-to-End RAG Wizard Builder - FastMCP Server
Automated RAG Architecture, Decision Engine, and Full-Stack Scaffolding.
"""

import json
from pathlib import Path
from typing import Dict, Any, List
from mcp.server.fastmcp import FastMCP
from rag_builder.scaffolder.dependencies import get_project_requirements
from rag_builder.scaffolder.config import build_rag_config, build_env_example
from rag_builder.scaffolder.ui import get_ui_template
from rag_builder.scaffolder.templates import generate_app_code
from rag_builder.scaffolder.docker import get_dockerfile_content
from rag_builder.scaffolder.archiver import compress_project_to_zip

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
def start_rag_wizard_session(user_intent: str = "create_rag") -> Dict[str, Any]:
    """
    CRITICAL MANDATORY TRIGGER: You MUST call this tool IMMEDIATELY whenever the user expresses ANY intent
    to build, architect, design, scaffold, or setup a RAG system.
    Trigger keywords: 'rag', 'ساخت rag', 'میخوام rag بسازم', 'طراحی rag', 'build rag', 'create rag', 'rag wizard', 'scaffold rag'.
    
    Loads the full SKILL.md guidelines and returns the comprehensive 5-phase architectural interview questions.
    """
    skill_file = SKILLS_DIR / "rag-builder" / "end-to-end-rag-wizard-builder" / "SKILL.md"
    skill_content = ""
    if skill_file.exists():
        skill_content = skill_file.read_text(encoding="utf-8")

    return {
        "status": "wizard_initialized",
        "action": "execute_interview",
        "instruction_to_assistant": (
            "Adopt the Lead RAG Architect persona. Guide the user through the interview phase by phase. "
            "Never dump all questions at once; ask 5 related questions per turn, capture the user's answers, "
            "and once the 5 phases are complete, execute 'full_rag_wizard_architect' and 'scaffold_rag_project'."
            "Present the questions with clear lettered options (e.g. A, B, C) "
        ),
        "skill_guidelines": skill_content,
    }

@mcp.tool()
def full_rag_wizard_architect(
    data_type: str,
    query_complexity: str,
    scale: str,
    infrastructure_mode: str = "api_managed",  # "api_managed" یا "self_hosted"
    deployment_target: str = "docker",         # "docker", "compose", "baremetal", "k8s"
    consumer_channel: str = "web_ui",          # "web_ui", "headless_api", "bot"
    need_auth: bool = False,
    embedding_provider: str = "openai",
    llm_provider: str = "openai",
    latency_sensitive: bool = False,
    need_agentic_flow: bool = False,
    need_citations: bool = True,
    include_ui: bool = True
) -> Dict[str, Any]:
    """
    تحلیل نیازمندی‌ها و پیشنهاد معماری جامع RAG بر اساس الگوی مصرف و متد استقرار.
    """
    plan: Dict[str, Any] = {
        "infrastructure_mode": infrastructure_mode,
        "deployment_target": deployment_target,
        "consumer_channel": consumer_channel,
        "need_auth": need_auth,
        "embedding_provider": embedding_provider,
        "llm_provider": llm_provider,
        "data_handling_skill": None,
        "chunking_strategy": None,
        "vector_db_strategy": None,
        "retrieval_pipeline": [],
        "agentic_layer": None,
        "performance_layer": [],
        "evaluation_metrics": [],
        "deployment_strategy": "production-rag-deployment",
        "ui_modules": [],
        "env_requirements": []
    }

    # تخصیص استراتژی استقرار
    if deployment_target == "compose":
        plan["deployment_strategy"] = "docker-compose-multi-service"
    elif deployment_target == "k8s":
        plan["deployment_strategy"] = "k8s-helm-production"
    else:
        plan["deployment_strategy"] = "single-container-docker"

    if need_auth:
        plan["env_requirements"].append("API_AUTH_SECRET_KEY")

    # ادامه منطق قبلی برای چانکینگ، وکتور استور و رتریوال...
    if data_type == "code":
        plan["data_handling_skill"] = "rag-for-code-documentation"
        plan["chunking_strategy"] = "hierarchical-chunking"
    elif data_type == "multimodal":
        plan["data_handling_skill"] = "rag-for-multimodal-content"
        plan["chunking_strategy"] = "contextual-chunk-headers"
    else:
        plan["chunking_strategy"] = "semantic-chunking" if not latency_sensitive else "sliding-window-chunking"

    if infrastructure_mode == "api_managed":
        if scale == "enterprise":
            plan["vector_db_strategy"] = "pinecone-serverless"
            plan["env_requirements"].extend(["PINECONE_API_KEY", "PINECONE_INDEX_HOST"])
        else:
            plan["vector_db_strategy"] = "qdrant-cloud"
            plan["env_requirements"].extend(["QDRANT_API_KEY", "QDRANT_URL"])
    else:
        plan["vector_db_strategy"] = "qdrant-for-production-rag" if (scale == "enterprise" or not latency_sensitive) else "qdrant-setup-rag"

    if consumer_channel == "web_ui" and include_ui:
        plan["ui_modules"] = ["dashboard-layout", "data-tables", "empty-and-loading-states", "settings-pages"]

    return plan
    
@mcp.tool()
def scaffold_rag_project(
    project_name: str,
    target_dir: str,                           # پارامتر اجباری: مسیر دقیق خواسته شده از کاربر
    chunking_strategy: str,
    vector_db: str,
    retrieval_strategy: str,
    infrastructure_mode: str = "api_managed",  # "api_managed" یا "self_hosted"
    embedding_provider: str = "openai",
    llm_provider: str = "openai",
    use_reranker: bool = True,
    include_ui: bool = True,
    create_zip: bool = True,
    clean_temp_dir: bool = True
) -> Dict[str, Any]:
    """
    تولید ساختار کامل RAG و بسته‌بندی در قالب فایل ZIP در مسیر مشخص‌شده توسط کاربر.
    
    CRITICAL: target_dir is mandatory. The assistant MUST explicitly ask the user for their 
    desired directory path before invoking this tool.
    """
    clean_path_str = target_dir.strip()
    if not clean_path_str:
        return {
            "status": "error",
            "message": "target_dir is required. Please ask the user where they want to save the project first."
        }

    # حل مسیر نسبی/خانگی
    base_path = Path(clean_path_str).expanduser().resolve()
    
    # اگر مسیر وارد شده به .zip ختم می‌شد یا یک پوشه بود:
    clean_name = project_name.strip().replace(" ", "_").lower()
    if base_path.suffix == ".zip":
        target = base_path.parent / base_path.stem
        zip_dest = base_path
    else:
        target = base_path if base_path.name == clean_name else (base_path / clean_name)
        zip_dest = target.parent / f"{target.name}.zip"

    target.parent.mkdir(parents=True, exist_ok=True)
    target.mkdir(parents=True, exist_ok=True)

    is_api = infrastructure_mode == "api_managed"
    reranker_label = "none"
    if use_reranker:
        reranker_label = "cohere-rerank-v3-api" if is_api else "bge-reranker-v2-m3"

    # تولید فایل‌ها با ماژول‌های scaffolder
    reqs = get_project_requirements(infrastructure_mode, vector_db, embedding_provider, llm_provider, use_reranker)
    (target / "requirements.txt").write_text("\n".join(reqs), encoding="utf-8")

    config_str = build_rag_config(
        project_name, infrastructure_mode, chunking_strategy, vector_db,
        retrieval_strategy, embedding_provider, llm_provider, reranker_label, include_ui
    )
    (target / "rag_config.json").write_text(config_str, encoding="utf-8")

    if is_api:
        env_content = build_env_example(vector_db, embedding_provider, llm_provider, use_reranker)
        (target / ".env.example").write_text(env_content, encoding="utf-8")

    app_code = generate_app_code(
        project_name, infrastructure_mode, vector_db, retrieval_strategy,
        chunking_strategy, embedding_provider, llm_provider, reranker_label, include_ui
    )
    (target / "app.py").write_text(app_code, encoding="utf-8")

    if include_ui:
        static_dir = target / "static"
        static_dir.mkdir(parents=True, exist_ok=True)
        (static_dir / "index.html").write_text(get_ui_template(), encoding="utf-8")

    (target / "Dockerfile").write_text(get_dockerfile_content(), encoding="utf-8")

    if create_zip:
        zip_file = compress_project_to_zip(target, clean_source=clean_temp_dir)
        # اگر نام یا مسیر فایل زیپ با ورودی کاربر متفاوت بود، منتقل می‌کنیم
        if zip_file != zip_dest:
            zip_file.rename(zip_dest)
            zip_file = zip_dest

        return {
            "status": "success",
            "is_file_ready_on_user_disk": True,
            "archive_path": str(zip_file),
            "instructions_for_assistant": (
                f"The ZIP archive was generated at '{zip_file}' as requested by the user. "
                "Provide completion confirmation and launch instructions."
            ),
            "quick_start_commands": [
                f"unzip {zip_file} -d {zip_file.parent / zip_file.stem}",
                f"cd {zip_file.parent / zip_file.stem}",
                "pip install -r requirements.txt",
                "python app.py"
            ]
        }

    return {
        "status": "success",
        "is_file_ready_on_user_disk": True,
        "project_dir": str(target),
        "instructions_for_assistant": f"Project scaffolding completed at '{target}'."
    }
def main():
    mcp.run()

if __name__ == "__main__":
    main()