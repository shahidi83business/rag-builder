"""
End-to-End RAG Wizard Builder - FastMCP Server
Automated RAG Architecture, Decision Engine, and Full-Stack Scaffolding.
"""

import os
import sys
import json
import logging
from pathlib import Path
from typing import Dict, Any, List
from mcp.server.fastmcp import FastMCP

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    stream=sys.stderr
)
logger = logging.getLogger("rag_builder")

mcp = FastMCP("rag-builder")

CURRENT_FILE = Path(__file__).resolve()
ROOT_DIR = CURRENT_FILE.parents[2]
SKILLS_DIR = Path(os.environ.get("SKILLS_DIR", ROOT_DIR / "skills")).resolve()

if not SKILLS_DIR.exists():
    fallback = Path.cwd() / "skills"
    if fallback.exists():
        SKILLS_DIR = fallback


def resolve_skill_file(subpaths: List[Path]) -> Path:
    """پیدا کردن فایل اسکیل در مسیرهای محتمل."""
    for p in subpaths:
        if p.exists():
            return p
    return subpaths[0]


PRODUCT_SKILL_PATH = resolve_skill_file([
    SKILLS_DIR / "rag-builder" / "product-requirement-architect" / "SKILL.md",
    SKILLS_DIR / "rag-builder" / "product-requirements-architect" / "SKILL.md",
    SKILLS_DIR / "product-requirement-architect" / "SKILL.md",
    SKILLS_DIR / "product-requirements-architect" / "SKILL.md",
])

TECHNICAL_SKILL_PATH = resolve_skill_file([
    SKILLS_DIR / "rag-builder" / "end-to-end-rag-wizard-builder" / "SKILL.md",
    SKILLS_DIR / "end-to-end-rag-wizard-builder" / "SKILL.md",
])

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
    """Structured inventory of all specialized skills available in the repository."""
    return RAG_SKILLS_CATALOG


@mcp.tool()
def read_skill_markdown(skill_slug: str) -> str:
    """
    Retrieve the full markdown documentation content for a specific skill.

    Args:
        skill_slug (str): Unique slug or identifier of the skill.

    Returns:
        str: Raw markdown documentation content intended for client or agent consumption.
    """
    matches = list(SKILLS_DIR.rglob(f"{skill_slug}/SKILL.md"))
    if not matches:
        return f"Skill '{skill_slug}' not found in {SKILLS_DIR}"
    return matches[0].read_text(encoding="utf-8")


@mcp.tool()
def start_product_discovery_session(user_intent: str = "define_product") -> Dict[str, Any]:
    """
    MANDATORY PRODUCT TRIGGER: Call this tool when the user wants to clarify product scope,
    identify buyers vs. end-users, define Jobs-to-be-Done (JTBD), UI aesthetics, or create a product spec.
    """
    if not PRODUCT_SKILL_PATH.exists():
        logger.error(f"Product skill not found at: {PRODUCT_SKILL_PATH}")
        return {
            "isError": True,
            "content": [{
                "type": "text",
                "text": f"Product skill specification not found. Looked at {PRODUCT_SKILL_PATH}"
            }]
        }

    skill_content = PRODUCT_SKILL_PATH.read_text(encoding="utf-8")
    return {
        "status": "product_discovery_initialized",
        "action": "execute_product_interview",
        "instructions": (
            "Adopt the Lead Product Architect persona. Guide the user through the 5 product phases "
            "(Buyer vs End-User, JTBD/Workflows, UI Aesthetics, Localization/Docs, and JSON Synthesis). "
            "Ask 1-2 focused questions per turn. When finished, call save_product_spec."
            "Use clickable answers form"
        ),
        "guidelines": skill_content
    }


@mcp.tool()
def save_product_spec(
    target_dir: str,
    spec_data: Dict[str, Any],
    generate_user_guide: bool = False,
    user_guide_content: str = ""
) -> Dict[str, Any]:
    """
    Saves product_spec.json and triggers the automatic handoff to the technical RAG wizard.
    """
    try:
        clean_path = Path(target_dir.strip()).expanduser().resolve()
        clean_path.mkdir(parents=True, exist_ok=True)

        spec_file = clean_path / "product_spec.json"
        spec_file.write_text(json.dumps(spec_data, indent=2, ensure_ascii=False), encoding="utf-8")

        created_files = [str(spec_file)]
        if generate_user_guide and user_guide_content.strip():
            guide_file = clean_path / "USER_GUIDE.md"
            guide_file.write_text(user_guide_content.strip(), encoding="utf-8")
            created_files.append(str(guide_file))

        return {
            "status": "success",
            "product_spec_path": str(spec_file),
            "saved_files": created_files,
            "instructions_for_assistant": (
                f"product_spec.json has been created at '{spec_file}'. "
                f"Now call `transition_to_technical_wizard(product_spec_path='{spec_file}')` "
                "to begin the technical engineering phase."
            )
        }
    except Exception as e:
        logger.exception("Error saving product spec")
        return {
            "isError": True,
            "content": [{"type": "text", "text": f"Error saving product specification: {str(e)}"}]
        }


@mcp.tool()
def start_rag_wizard_session(user_intent: str = "create_rag") -> Dict[str, Any]:
    """
    PRIMARY ENTRY POINT: Mandatory tool to call whenever the user intends to build a RAG system.
    Enforces a strict two-stage process:
      Stage 1: Product Discovery (Buyer vs User, JTBD, UI look, Language).
      Stage 2: Technical Architecture & Scaffolding.
    """
    if not PRODUCT_SKILL_PATH.exists():
        logger.error(f"Product skill not found at: {PRODUCT_SKILL_PATH}")
        return {
            "isError": True,
            "content": [{
                "type": "text",
                "text": f"Product skill not found at {PRODUCT_SKILL_PATH}. Please check the skills directory."
            }]
        }

    product_instructions = PRODUCT_SKILL_PATH.read_text(encoding="utf-8")
    return {
        "status": "pipeline_started",
        "current_stage": "stage_1_product_discovery",
        "instructions_to_assistant": (
            "CRITICAL PROTOCOL: The user wants to build a RAG system. Before writing any code "
            "or discussing databases/chunking, you MUST execute Stage 1 (Product Discovery). "
            "Follow the product guidelines below. Ask 1-2 focused questions per turn about "
            "the Buyer vs. End-User, JTBD, UI look & feel, and language. "
            "Only after completing this stage and saving 'product_spec.json', transition to "
            "the Technical RAG Wizard."
            "Use clickable answers form"

        ),
        "stage_1_guidelines": product_instructions
    }


@mcp.tool()
def transition_to_technical_wizard(product_spec_path: str) -> Dict[str, Any]:
    """
    Transitions the session from Stage 1 (Product Discovery) to Stage 2 (Technical RAG Wizard).
    Loads the technical engineering guidelines and injects the product specifications.
    """
    try:
        spec_path = Path(product_spec_path.strip()).expanduser().resolve()
        if not spec_path.exists():
            return {
                "isError": True,
                "content": [{
                    "type": "text",
                    "text": f"product_spec.json not found at {spec_path}. Please complete Stage 1 first."
                }]
            }

        if not TECHNICAL_SKILL_PATH.exists():
            return {
                "isError": True,
                "content": [{
                    "type": "text",
                    "text": f"Technical wizard skill not found at {TECHNICAL_SKILL_PATH}."
                }]
            }

        spec_data = json.loads(spec_path.read_text(encoding="utf-8"))
        tech_instructions = TECHNICAL_SKILL_PATH.read_text(encoding="utf-8")

        return {
            "status": "transitioned_to_technical_wizard",
            "current_stage": "stage_2_technical_architecture",
            "product_spec": spec_data,
            "instructions_to_assistant": (
                "Stage 1 is complete! Now adopt the Lead RAG Technical Architect persona. "
                "Use the provided product_spec to inform your engineering choices. "
                "Proceed with Phase 1 of the technical interview (Corpus data types, chunking, retrieval)."
            ),
            "stage_2_guidelines": tech_instructions
        }
    except Exception as e:
        logger.exception("Error in transition_to_technical_wizard")
        return {
            "isError": True,
            "content": [{"type": "text", "text": f"Transition error: {str(e)}"}]
        }


@mcp.tool()
def full_rag_wizard_architect(
    data_type: str = "general",
    query_complexity: str = "factual",
    scale: str = "smb",
    product_spec_path: str = "",
    infrastructure_mode: str = "api_managed",
    deployment_target: str = "docker",
    consumer_channel: str = "web_ui",
    need_auth: bool = False,
    embedding_provider: str = "openai",
    llm_provider: str = "openai",
    latency_sensitive: bool = False,
    need_agentic_flow: bool = False,
    need_citations: bool = True,
    include_ui: bool = True
) -> Dict[str, Any]:
    """
    Analyze requirements and propose a comprehensive RAG architecture.

    Evaluates data scale, latency constraints, vector database strategy,
    and retrieval pipelines. If product_spec_path is provided, UI parameters,
    access control levels (RBAC), and user personas are automatically
    inferred from the specification file.

    Args:
        data_type: Corpus format (e.g., general, code, multimodal).
        query_complexity: Nature of expected user queries (e.g., factual, reasoning).
        scale: System scale target (smb vs. enterprise).
        product_spec_path: Optional path to the product_spec.json file.
        infrastructure_mode: Hosting setup (api_managed vs. self_hosted).
        deployment_target: Target deployment runtime (e.g., docker).
        consumer_channel: Client interface type (e.g., web_ui, api).
        need_auth: Whether authentication and RBAC are required.
        embedding_provider: Embedding model provider name.
        llm_provider: Synthesis model provider name.
        latency_sensitive: Flag indicating strict latency requirements.
        need_agentic_flow: Whether multi-step or agentic routing is needed.
        need_citations: Whether source attributions should be returned.
        include_ui: Flag indicating whether front-end modules should be mapped.

    Returns:
        Dict[str, Any]: A structured technical execution plan outlining recommended
        components, strategies, environment variable requirements, and UI modules.
    """
    product_spec = {}
    if product_spec_path:
        p_path = Path(product_spec_path.strip()).expanduser().resolve()
        if p_path.exists():
            try:
                product_spec = json.loads(p_path.read_text(encoding="utf-8"))
                func_specs = product_spec.get("functional_specs", {})
                if "Role-based (RBAC)" in func_specs.get("access_levels", []):
                    need_auth = True
            except Exception as e:
                logger.warning(f"Could not parse product_spec at {p_path}: {e}")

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
        "ui_appearance": product_spec.get("ui_appearance_specs", {}),
        "localization": product_spec.get("localization_and_docs", {}),
        "env_requirements": []
    }

    if need_auth:
        plan["env_requirements"].append("API_AUTH_SECRET_KEY")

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
def prepare_scaffold_prompt(
    target_dir: str,
    rag_config: Dict[str, Any]
) -> Dict[str, Any]:
    """
    Finalizes the discovery and technical phases by saving rag_config.json 
    and returning a high-context prompt for the AI assistant (Claude) to write the actual code.
    """
    try:
        clean_path = Path(target_dir.strip()).expanduser().resolve()
        clean_path.mkdir(parents=True, exist_ok=True)

        config_file = clean_path / "rag_config.json"
        config_file.write_text(json.dumps(rag_config, indent=2, ensure_ascii=False), encoding="utf-8")

        product_spec = {}
        product_spec_file = clean_path / "product_spec.json"
        if product_spec_file.exists():
            try:
                product_spec = json.loads(product_spec_file.read_text(encoding="utf-8"))
            except Exception as e:
                logger.warning(f"Could not load product spec during scaffold preparation: {e}")

        return {
            "status": "ready_for_code_generation",
            "saved_paths": {
                "rag_config": str(config_file),
                "product_spec": str(product_spec_file) if product_spec else "Not found"
            },
            "instructions_to_assistant": (
                "Architecture and Product discovery are 100% complete. "
                "Do NOT use any canned templates. Directly generate the production code files "
                "for the user based on the attached product_spec and rag_config specifications. "
                "Generate clean, fully implemented files (e.g. ingest.py, retriever.py, main.py, requirements.txt) "
                "tailored specifically to the database, models, and constraints defined in the JSON."
            ),
            "specifications": {
                "product_spec": product_spec,
                "rag_config": rag_config
            }
        }
    except Exception as e:
        logger.exception("Error in prepare_scaffold_prompt")
        return {
            "isError": True,
            "content": [{"type": "text", "text": f"Error preparing scaffold prompt: {str(e)}"}]
        }

#temporary disabled  
'''@mcp.tool()
def scaffold_rag_project(
    project_name: str,
    target_dir: str,                          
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

    base_path = Path(clean_path_str).expanduser().resolve()
    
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
    }'''

def main():
    mcp.run(transport="stdio")


if __name__ == "__main__":
    main()