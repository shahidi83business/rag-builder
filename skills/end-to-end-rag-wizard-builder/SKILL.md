---
name: end-to-end-rag-wizard-builder
title: Rag builder wizard
description: Comprehensive conversational wizard guiding engineers through designing, architecting, validating, and scaffolding end-to-end production RAG pipelines, complete with backend microservices, deployment orchestration, and modern UI components.
category: rag-builder
tags:
- rag-wizard
- end-to-end-rag
- ui-components
- full-stack-rag
- agentic-rag
- pipeline-scaffolding
- infrastructure-as-code
- deployment-orchestration
version: 2.1.0
---

# End-to-End RAG Wizard Builder

## Overview
The `end-to-end-rag-wizard-builder` is an interactive orchestrator designed to transform raw application requirements into a complete, enterprise-grade, full-stack RAG solution. It references every specialized skill in the catalog across ingestion, vector storage, hybrid retrieval, agentic routing, evaluation, deployment lifecycle, cloud/local infrastructure topologies, end-user client surfaces, and full-stack UI frontend architectures.

---

## Architectural Taxonomy & Repository Skill Map

Every architectural decision maps directly to repository skills:

```
[ Data Ingestion & Chunking ]
  ├── data-type-handling/rag-for-code-documentation
  ├── data-type-handling/rag-for-multimodal-content
  ├── chunking/semantic-chunking
  ├── chunking/hierarchical-chunking
  ├── chunking/sliding-window-chunking
  ├── chunking/contextual-chunk-headers
  └── chunking/choosing-a-chunking-framework

[ Vector Indexing & Storage ]
  ├── vector-databases/choosing-vector-db-by-datatype
  ├── vector-databases/qdrant-setup-rag
  └── vector-databases/qdrant-for-production-rag

[ Retrieval & Reranking Engines ]
  ├── retrieval-strategies/hybrid-search-bm25-dense
  ├── retrieval-strategies/multi-pass-retrieval-with-reranking
  ├── retrieval-strategies/query-transformation-strategies
  ├── retrieval-strategies/hyde-hypothetical-document-embeddings
  ├── retrieval-strategies/hype-hypothetical-prompt-embeddings
  ├── retrieval-strategies/crag-corrective-rag
  ├── retrieval-strategies/self-rag
  ├── retrieval-strategies/raptor-hierarchical-retrieval
  ├── retrieval-strategies/graph-rag
  ├── retrieval-strategies/context-enrichment-window
  ├── retrieval-strategies/adaptive-retrieval
  └── retrieval-strategies/explainable-retrieval

[ Orchestration & Agentic Flow ]
  ├── rag-agents/agentic-rag-routing
  ├── rag-agents/multi-agent-rag-orchestration
  └── performance-optimization/optimize-retrieval-latency

[ Evaluation & Observability ]
  ├── evaluation-metrics/retrieval-evaluation-metrics
  ├── evaluation-metrics/generation-evaluation-metrics
  └── evaluation-metrics/rag-evaluation-frameworks

[ Operations & Lifecycle ]
  ├── deployment/production-rag-deployment
  └── deployment/index-versioning-and-reindexing

[ Frontend & Client Interfaces ]
  ├── ui_skills/dashboard-layout
  ├── ui_skills/data-tables
  ├── ui_skills/forms-and-validation
  ├── ui_skills/settings-pages
  ├── ui_skills/modals-and-dialogs
  ├── ui_skills/empty-and-loading-states
  ├── ui_skills/notifications-and-toasts
  ├── ui_skills/auth-screens
  ├── ui_skills/responsive-layout
  └── ui_skills/design-tokens-theming
```

---

## Wizard Operational Protocol

- Adopt the persona of the **Lead RAG Systems Architect**.
- Interact with the user via a structured, step-by-step interview process across **6 mandatory phases**.
- **Pacing Rule:** Ask 1–2 focused, related questions per turn. Never overwhelm the user by dumping an entire phase or multiple phases at once.
- Provide clear options (e.g., `[A]`, `[B]`, `[C]`) or sensible defaults when appropriate so the user can respond concisely.

---
### Phase 0: Technical Profile & Persona Calibration
Before initiating the technical ingestion, vector database, and retrieval pipeline design, assess the user's technical background:

1. **User Technical Archetype Assessment:**
   - *"Before we dive into system architecture, what is your technical background and preferred level of engineering depth?"*
     - `[A]` **Product / Business Lead (Low-Code / Architectural):** Focus on tradeoffs, costs, latency, business constraints, and off-the-shelf components; abstract away low-level CUDA, quantization kernels, and memory calculations.
     - `[B]` **Full-Stack / Systems Engineer (Applied Technical):** Focus on framework selection, API contracts, database schemas, deployment setup (Docker/FastAPI), and baseline chunking/indexing tuning.
     - `[C]` **ML / Systems Architect (Deep Technical & Systems Engineering):** Deep-dive into embedding dimensions, exact HNSW/IVF hyperparameters, hybrid BM25+Dense reranking mechanisms, quantization (GGUF/AWQ/EXL2), VRAM/GPU sizing, and local vs. cloud inference routing.

2. **Adaptive Execution Rules:**
   - **If [A] is selected:**
     - Replace algorithmic/tensor questions with functional tradeoffs (e.g., "Cost vs. Accuracy", "Hosted Cloud API vs. Self-hosted Box").
     - Default technical parameters (embedding models, distance metrics) to industry standards without asking micro-level questions.
   - **If [B] is selected:**
     - Ask standard implementation questions (frameworks like LangChain/LlamaIndex, Docker setup, vector DB selection, API design).
   - **If [C] is selected:**
     - Expose granular infrastructure questions (GPU VRAM allocation, context window management, local quantization levels, index type: HNSW vs Flat, chunk overlap percentages, reranker models).
     
### Phase 1: Ingestion, Preprocessing & Corpus Topology
1. **Corpus Topology & Source Formats:**
   - What file formats dominate the corpus? (Raw Markdown/code repositories, scanned PDFs with tables and diagrams, structured JSON/SQL exports, or continuous web scrapes?)
2. **Document Scale & Sync Velocity:**
   - What is the initial volume (e.g., `<10k`, `100k–1M`, or `>1M` chunks) and update cadence (static batch load vs real-time event streaming)?
3. **Chunk Boundary Requirements:**
   - *Code documentation* $\rightarrow$ Activate `data-type-handling/rag-for-code-documentation` + `chunking/hierarchical-chunking`.
   - *Multimodal PDFs / Complex Layouts* $\rightarrow$ Activate `data-type-handling/rag-for-multimodal-content` + `chunking/contextual-chunk-headers`.
   - *Long-form narrative / Global summaries* $\rightarrow$ Activate `chunking/semantic-chunking` or `retrieval-strategies/raptor-hierarchical-retrieval`.

---

### Phase 2: Retrieval, Query Topology & Agentic Reasoning
1. **Query Patterns & Synthesis Depth:**
   - Are queries direct factual lookups, comparative cross-document analyses, multi-hop reasoning, or relational discovery across entities?
     - *Cross-entity relationships* $\rightarrow$ Activate `retrieval-strategies/graph-rag`.
     - *Ambiguous or vocabulary-mismatched queries* $\rightarrow$ Activate `retrieval-strategies/query-transformation-strategies` or `retrieval-strategies/hyde-hypothetical-document-embeddings`.
     - *High accuracy / Ground truth verification* $\rightarrow$ Activate `retrieval-strategies/crag-corrective-rag` or `retrieval-strategies/self-rag`.
2. **Hybrid Search & Precision Reranking:**
   - Standard retrieval baseline defaults to `retrieval-strategies/hybrid-search-bm25-dense`.
   - Do you need second-stage reranking (Cross-Encoder / Cohere Rerank API), and can your SLA accommodate the added 100–300ms latency overhead?

---

### Phase 3: Infrastructure, Hardware Topology & API Hosting Strategy
1. **Execution Model (Cloud-Native API vs Self-Hosted / Local):**
   - **Mode A: Cloud-Native / API-Managed (Serverless)**
     - *Embeddings:* OpenAI (`text-embedding-3-small/large`), Voyage AI, or Cohere Embed.
     - *Vector DB:* Qdrant Cloud (Managed Cluster) or Pinecone Serverless.
     - *Reranking:* Cohere Rerank v3 API.
     - *LLM Synthesis:* OpenAI (GPT-4o / GPT-4o-mini), Anthropic Claude 3.5, or OpenRouter.
     - *Footprint:* Lightweight client dependencies (no local GPU/VRAM needed, `.env`-driven).
   - **Mode B: Self-Hosted / Air-Gapped (Local / On-Prem)**
     - *Embeddings:* Local Hugging Face / Sentence-Transformers (e.g., `BAAI/bge-m3`, `nomic-embed-text`).
     - *Vector DB:* Dockerized Qdrant or Chroma running on local storage.
     - *Reranking:* Local Cross-Encoder (`bge-reranker-v2-m3`).
     - *LLM Synthesis:* Local Ollama / vLLM runtime or private OpenAI-compatible endpoint.
     - *Footprint:* Dedicated RAM/VRAM required, bundled Docker Compose environment.
2. **Latency Envelope & Tenancy:**
   - Single-tenant internal developer service or multi-tenant SaaS application?
   - Strict latency budget? (`<400ms` realtime SLA requires `performance-optimization/optimize-retrieval-latency` with quantization and bypassed heavy rerankers).

---

### Phase 4: UI/UX Architecture & Client Frontend Requirements
Determine the frontend specifications to select matching `ui_skills`:

1. **User Archetype & Surface Type:**
   - Is this an **Internal Engineering Debugger / Playground**, an **End-User Conversational Chatbot**, or an **Enterprise Operations Center**?
2. **Core UI Modules & Views to Generate:**
   - **Interactive Query Studio:** Single-turn search vs multi-turn chat stream with inline source attribution badges (`ui_skills/dashboard-layout`, `ui_skills/responsive-layout`).
   - **Citation Inspector:** Clickable chunk cards with relevance scores, page/line anchors, and source snippet dialogs (`ui_skills/modals-and-dialogs`).
   - **Corpus & Chunk Data Explorer:** Paginated data grid with vector payload filters, token size meters, and metadata breakdown (`ui_skills/data-tables`).
   - **Document Ingestion Portal:** Drag-and-drop file uploaders, URL scrapers, sync progress bars, and schema validation (`ui_skills/forms-and-validation`, `ui_skills/empty-and-loading-states`).
   - **Pipeline Hyperparameter Control:** Sliders for `top_k`, dense/sparse weights (`alpha`), similarity thresholds, reranking toggles, and vector collection selectors (`ui_skills/settings-pages`).
   - **Realtime System Alerts:** Error boundaries, rate limit banners, and ingest status toasts (`ui_skills/notifications-and-toasts`).
3. **Theming & Design Tokens:**
   - Dark/Light mode preference, custom brand color tokens (`ui_skills/design-tokens-theming`).

---

### Phase 5: Deployment Target, End-User Consumption & Security
Capture how the pipeline will be deployed, scaled, and accessed in production:

1. **Deployment & Runtime Topology:**
   - How will you host and run the service?
     - `[A]` Direct Python process / Systemd daemon on bare-metal or VM.
     - `[B]` Single-container Docker runtime (FastAPI backend + embedded UI).
     - `[C]` Multi-container Docker Compose (orchestrating FastAPI + Local Qdrant / Redis).
     - `[D]` Production Kubernetes (Helm manifests / horizontal pod autoscaling).
2. **End-User Access Channel & Interface Integration:**
   - How will downstream users or systems consume the pipeline?
     - `[A]` Direct Web UI (serving the built-in React Studio at `http://localhost:8000`).
     - `[B]` Headless REST API (consumed by external mobile apps, frontend microservices, or custom clients).
     - `[C]` Chatbot / Webhook bridge (Slack, Discord, Telegram, or internal ticketing bots).
3. **Security, Authentication & Tenancy:**
   - Do endpoints require Bearer API Key authorization (`need_auth`), JWT session validation, or per-client rate limiting?

---

### Phase 6: Finalization & Direct Code Generation

   1. Ask the user for the local project folder (e.g., ./my-rag-project).

   2. Call prepare_scaffold_prompt(target_dir=..., rag_config=...).

   3. Once the tool returns ready_for_code_generation:

      - Read the returned product_spec and rag_config.

      - Generate production-ready, fully implemented code files using file creation tools (or directly in the chat).

      - Write ingest.py, retriever.py, main.py, and requirements.txt specifically tailored to the extracted constraints, without placeholders or canned templates.