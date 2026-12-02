# RAG Builder Skills

<p>
  <code>MCP Server</code> <code>RAG Architecture</code> <code>Product Discovery</code> <code>Agent Routing</code> <code>FastMCP</code>
</p>

A production-grade Model Context Protocol (MCP) server and modular skill registry for architecting, validating, and scaffolding Retrieval-Augmented Generation (RAG) systems. Designed for AI coding agents (Claude Code, Cursor, Windsurf) and software engineers who need to systematically bridge product requirements to low-level RAG engineering.

---

## Overview

Most RAG systems fail because technical parameters are chosen before defining product objectives and data profiles. **RAG Builder Skills** solves this through a structured two-stage decision pipeline:

1. **Product Requirements Discovery**: Clarifies the economic buyer vs. daily operator, user jobs-to-be-done (JTBD), authentication boundaries (RBAC), and user interface constraints.
2. **Technical Architecture Wizard**: Dynamically maps latency budgets, ingestion volumes, chunking boundaries, vector database topologies (e.g., Qdrant, LanceDB, pgvector), and hybrid search pipelines.
3. **Agent Scaffolding & Code Generation**: Prepares standard schema files (`product_spec.json`, `rag_config.json`) and directly guides coding agents to generate customized, modular production code.

---

## Installation & MCP Setup

### 1. As an MCP Server (Recommended)

Run the server directly with `uvx` or `uv`:

#### Claude Desktop Configuration
Add the following to your `claude_desktop_config.json`:

```json
{
  "mcpServers": {
    "rag-builder": {
      "command": "uvx",
      "args": ["--from", "git+[https://github.com/shahidi83business/rag-builder-skills](https://github.com/shahidi83business/rag-builder-skills)", "rag-builder"]
    }
  }
}

```

#### Local Development Run

If working inside the cloned repository:

```bash
uv pip install -e .
uv run rag-builder

```

Test interactive capabilities and inspect tools using the MCP Inspector:

```bash
npx @modelcontextprotocol/inspector uv run rag-builder

```

### 2. For Claude Code CLI

Install via Claude Code or register the skills tree:

```bash
claude --add-dir ./skills

```

### 3. Skills CLI

Install the skill registry using the Skills CLI:

```bash
npx skills add shahidi83business/rag-builder-skills

```

---

## Core MCP Tools

The server exposes 8 high-leverage tools for agents and developers:

| Tool | Type | Description |
| --- | --- | --- |
| `start_rag_wizard_session` | Read-only | Entry point to the two-stage RAG wizard; evaluates user personas before technical design. |
| `start_product_discovery_session` | Read-only | Guides the product specification process (buyer vs. operator, JTBD, interface style). |
| `save_product_spec` | Side-effects | Persists structured product discovery requirements into `product_spec.json`. |
| `transition_to_technical_wizard` | Read-only | Bridges the product spec to technical pipeline design, auto-injecting requirements. |
| `full_rag_wizard_architect` | Read-only | Evaluates scale, latency, vector DB selection, and hybrid search configurations. |
| `prepare_scaffold_prompt` | Side-effects | Saves technical settings to `rag_config.json` and formats the prompt for agent code generation. |
| `get_all_skills_inventory` | Read-only | Returns a structured JSON inventory of all registered modular skills in the repo. |
| `read_skill_markdown` | Read-only | Fetches the full raw markdown guide for any specific skill to guide agent reasoning. |

---

## Skills by Decision Area

This repository functions as an actionable decision tree. Agents inspect the metadata in each skill file to choose the right architecture instead of relying on generic patterns.

### Product & End-to-End Wizards

* [Product Requirements Architect](https://www.google.com/search?q=skills/product-requirements-architect/SKILL.md) — Identify personas, JTBD, RBAC, and interface needs.
* [End-to-End RAG Wizard Builder](https://www.google.com/search?q=skills/end-to-end-rag-wizard-builder/SKILL.md) — Comprehensive technical decision engine for entire RAG stacks.

### Chunking

* [Semantic Chunking](https://www.google.com/search?q=skills/chunking/semantic-chunking/SKILL.md) — Split documents along semantic variance boundaries.
* [Hierarchical Chunking](https://www.google.com/search?q=skills/chunking/hierarchical-chunking/SKILL.md) — Parent-child chunking for preserving global context with local precision.
* [Sliding Window Chunking](https://www.google.com/search?q=skills/chunking/sliding-window-chunking/SKILL.md) — Overlap-based splitting to eliminate border context loss.
* [Contextual Chunk Headers](https://www.google.com/search?q=skills/chunking/contextual-chunk-headers/SKILL.md) — Prepend parent document breadcrumbs and headers to chunks.
* [Choosing a Chunking Framework](https://www.google.com/search?q=skills/chunking/choosing-a-chunking-framework/SKILL.md) — Selection matrix across chunking tools and parsers.

### Vector Databases

* [Qdrant Setup for RAG](https://www.google.com/search?q=skills/vector-databases/qdrant-setup-rag/SKILL.md) — Configure payloads, payload schema indexing, and HNSW graphs.
* [Qdrant for Production RAG](https://www.google.com/search?q=skills/vector-databases/qdrant-for-production-rag/SKILL.md) — Scalar quantization, on-disk vectors, and distributed sharding.
* [Choosing Vector DB by Datatype](https://www.google.com/search?q=skills/vector-databases/choosing-vector-db-by-datatype/SKILL.md) — Decision matrix for dense, sparse, code, and multimodal vectors.

### Retrieval Strategies

* [Hybrid Search BM25 Dense](https://www.google.com/search?q=skills/retrieval-strategies/hybrid-search-bm25-dense/SKILL.md) — Reciprocal Rank Fusion (RRF) combining keyword and dense search.
* [Multi-Pass Retrieval with Reranking](https://www.google.com/search?q=skills/retrieval-strategies/multi-pass-retrieval-with-reranking/SKILL.md) — Bi-encoder candidate fetching followed by cross-encoder re-scoring.
* [Query Transformation Strategies](https://www.google.com/search?q=skills/retrieval-strategies/query-transformation-strategies/SKILL.md) — Query rewriting, step-back prompting, and sub-query decomposition.
* [HyDE - Hypothetical Document Embeddings](https://www.google.com/search?q=skills/retrieval-strategies/hyde-hypothetical-document-embeddings/SKILL.md) — Bridge lexical gaps via hypothetical answer generation.
* [HyPE - Hypothetical Prompt Embeddings](https://www.google.com/search?q=skills/retrieval-strategies/hype-hypothetical-prompt-embeddings/SKILL.md) — Precompute query hypotheses at document indexing time.
* [Self-RAG](https://www.google.com/search?q=skills/retrieval-strategies/self-rag/SKILL.md) — Self-reflective tokens to validate retrieval need and citation faithfulness.
* [RAPTOR - Hierarchical Retrieval](https://www.google.com/search?q=skills/retrieval-strategies/raptor-hierarchical-retrieval/SKILL.md) — Recursive tree clustering and summarization for broad-corpus queries.
* [Context Enrichment Window](https://www.google.com/search?q=skills/retrieval-strategies/context-enrichment-window/SKILL.md) — Dynamically expand retrieved chunks with neighboring sentence windows.
* [Adaptive Retrieval](https://www.google.com/search?q=skills/retrieval-strategies/adaptive-retrieval/SKILL.md) — Dynamic routing across direct generation, single-hop, and multi-hop paths.
* [Explainable Retrieval with Citations](https://www.google.com/search?q=skills/retrieval-strategies/explainable-retrieval/SKILL.md) — Grounded attribution, character offsets, and source verification.
* [CRAG - Corrective RAG](https://www.google.com/search?q=skills/retrieval-strategies/crag-corrective-rag/SKILL.md) — Confidence scoring with fallback web or corpus searches on ambiguity.
* [Graph RAG](https://www.google.com/search?q=skills/retrieval-strategies/graph-rag/SKILL.md) — Entity-relationship extraction and graph traversals for multi-hop synthesis.

### Data Type Handling

* [RAG for Code Documentation](https://www.google.com/search?q=skills/data-type-handling/rag-for-code-documentation/SKILL.md) — AST-aware splitting, symbol extraction, and API reference ingestion.
* [RAG for Multimodal Content](https://www.google.com/search?q=skills/data-type-handling/rag-for-multimodal-content/SKILL.md) — ColPali/CLIP multi-vector indexing for diagrams, scans, and tables.

### Performance Optimization

* [Optimize Retrieval Latency](https://www.google.com/search?q=skills/performance-optimization/optimize-retrieval-latency/SKILL.md) — Exact/semantic caching, ANN search tuning, and asynchronous pipelining.

### Evaluation Metrics

* [Retrieval Evaluation Metrics](https://www.google.com/search?q=skills/evaluation-metrics/retrieval-evaluation-metrics/SKILL.md) — Measure recall@K, MRR, nDCG, and context precision.
* [Generation Evaluation Metrics](https://www.google.com/search?q=skills/evaluation-metrics/generation-evaluation-metrics/SKILL.md) — Score faithfulness, answer relevancy, and hallucinations via LLM-as-a-judge.
* [RAG Evaluation Frameworks](https://www.google.com/search?q=skills/evaluation-metrics/rag-evaluation-frameworks/SKILL.md) — CI/CD integration with Ragas, TruLens, and DeepEval regression gates.

### RAG Agents

* [Agentic RAG Routing](https://www.google.com/search?q=skills/rag-agents/agentic-rag-routing/SKILL.md) — Dynamically route queries across collections, web tools, or SQL engines.
* [Multi-Agent RAG Orchestration](https://www.google.com/search?q=skills/rag-agents/multi-agent-rag-orchestration/SKILL.md) — Planner, researcher, critic, and synthesizer multi-agent setups.

### UI Components

* [Dashboard Layout](https://www.google.com/search?q=skills/ui_skills/dashboard-layout/SKILL.md) — Chat layouts, conversation sidebars, and health banners.
* [Data Tables](https://www.google.com/search?q=skills/ui_skills/data-tables/SKILL.md) — High-density tabular representations for index management and chunks.
* [Empty & Loading States](https://www.google.com/search?q=skills/ui_skills/empty-and-loading-states/SKILL.md) — Skeletons, streaming feedback, and step indicators.
* [Settings Pages](https://www.google.com/search?q=skills/ui_skills/settings-pages/SKILL.md) — Admin panels for similarity thresholds, vector DB connections, and API keys.
* [Forms & Validation](https://www.google.com/search?q=skills/ui_skills/forms-and-validation/SKILL.md) — Document upload flows and ingestion status tracking.
* [Modals & Dialogs](https://www.google.com/search?q=skills/ui_skills/modals-and-dialogs/SKILL.md) — Source verification viewers and citation modals.

### Deployment

* [Production RAG Deployment](https://www.google.com/search?q=skills/deployment/production-rag-deployment/SKILL.md) — FastAPI serving architectures, health checks, rate limits, and containers.
* [Index Versioning and Reindexing](https://www.google.com/search?q=skills/deployment/index-versioning-and-reindexing/SKILL.md) — Zero-downtime blue/green reindexing and embedding migrations.

---


## Tools

This MCP server exposes 8 specialized tools:

1. `start_rag_wizard_session`: Interactive step-by-step RAG architecture discovery.
2. `start_product_discovery_session`: Product requirements and persona mapping.
3. `save_product_spec`: **(Writes to disk)** Saves product requirements to `product_spec.json`.
4. `transition_to_technical_wizard`: Reads `product_spec.json` and passes parameters to engineering design.
5. `full_rag_wizard_architect`: Technical pipeline evaluator (Vector DB, chunking, retrieval).
6. `prepare_scaffold_prompt`: **(Writes to disk)** Writes technical setup to `rag_config.json` and outputs code scaffolding prompt.
7. `get_all_skills_inventory`: Returns full catalog of skills available in the repo.
8. `read_skill_markdown`: Fetches raw markdown documentation for specific skills.

## Repository Validation Scripts

Verify the consistency of frontmatter, headers, and catalog links:

```bash
# Validate frontmatter and document structure
python scripts/validate-skills.py

# Rebuild catalog indexes across the repository
python scripts/generate-index.py

```

---

## Contributing

We welcome community skill additions and architectural improvements. Please read [CONTRIBUTING.md](CONTRIBUTING.md) and check `templates/skill-template.md` before opening a pull request.

---

## License

MIT License — see [LICENSE](https://www.google.com/search?q=LICENSE) for details.

```

```