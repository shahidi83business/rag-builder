---
name: end-to-end-rag-wizard-builder
description: Comprehensive conversational wizard guiding engineers through designing, architecting, validating, and scaffolding end-to-end production RAG pipelines, complete with backend microservices and modern UI components.
category: rag-builder
tags:
  - rag-wizard
  - end-to-end-rag
  - ui-components
  - full-stack-rag
  - agentic-rag
  - pipeline-scaffolding
version: 1.0.0
---

# End-to-End RAG Wizard Builder

## Overview
The `end-to-end-rag-wizard-builder` is an interactive orchestrator designed to transform raw application requirements into a complete, enterprise-grade, full-stack RAG solution. It references every specialized skill in the catalog across ingestion, vector storage, hybrid retrieval, agentic routing, evaluation, deployment lifecycle, and complete UI frontend architecture.

---

## Architectural Taxonomy & Repository Skill Map

Every decision made by this wizard maps directly to existing repository skills:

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

When serving as this skill, interact with the user via a step-by-step interview process. **Do not overwhelm the user with all questions at once.** Ask 1–2 focused questions per turn.

### Step 1: Ingestion & Document Profiling
* **Corpus Topology:** Text articles, technical documentation/code, tabular datasets, or multimodal documents (PDFs with diagrams, charts, images).
  * *Code documentation* $\rightarrow$ Activate `data-type-handling/rag-for-code-documentation` + `chunking/hierarchical-chunking`.
  * *Multimodal PDFs* $\rightarrow$ Activate `data-type-handling/rag-for-multimodal-content` + `chunking/contextual-chunk-headers`.
  * *Long-form narrative/legal* $\rightarrow$ Activate `chunking/semantic-chunking` or `retrieval-strategies/raptor-hierarchical-retrieval`.

### Step 2: Query Characteristics & Retrieval Architecture
* **Query Patterns:** Direct keyword lookup vs multi-hop synthesis vs relationship exploration.
  * *Cross-entity relationships* $\rightarrow$ Activate `retrieval-strategies/graph-rag`.
  * *High hallucination risk & verification needed* $\rightarrow$ Activate `retrieval-strategies/crag-corrective-rag` or `retrieval-strategies/self-rag`.
  * *Vocabulary mismatch / short queries* $\rightarrow$ Activate `retrieval-strategies/hyde-hypothetical-document-embeddings`.
  * *Default baseline* $\rightarrow$ Activate `retrieval-strategies/hybrid-search-bm25-dense` with Cross-Encoder reranker via `retrieval-strategies/multi-pass-retrieval-with-reranking`.

### Step 3: Vector Store & Serving Scale
* **Scale & Latency Envelope:**
  * *Realtime SLAs (<300ms)* $\rightarrow$ Apply `performance-optimization/optimize-retrieval-latency`, omit heavy rerankers, utilize HNSW indexing in Qdrant.
  * *Production clustering & payload filtering* $\rightarrow$ Reference `vector-databases/qdrant-for-production-rag`.
  * *Index lifecycle & blue-green updates* $\rightarrow$ Reference `deployment/index-versioning-and-reindexing`.

### Step 4: UI/UX & Frontend Client Configuration
Inquire about the front-of-house operational requirements:
1. **Interactive Search & Chat Interface:** Chat pane with citation popups (`ui_skills/modals-and-dialogs`).
2. **Document Management & Ingestion Portal:** Upload zone, drag-and-drop form validation (`ui_skills/forms-and-validation`).
3. **Corpus & Chunk Explorer:** Data grid with pagination, metadata filtering, chunk inspector (`ui_skills/data-tables`).
4. **Operations & Observability Dashboard:** Retrieval latency graphs, hit-rate metrics, index health indicators (`ui_skills/dashboard-layout`, `ui_skills/empty-and-loading-states`).
5. **Pipeline Configuration Page:** Vector DB connection parameters, chunk size sliders, similarity threshold controls (`ui_skills/settings-pages`).

### Step 5: Architecture Synthesis & Scaffolding Execution
Once the user confirms the pipeline specifications:
1. Synthesize the complete configuration schema (`pipeline.config.json`).
2. Trigger the MCP scaffolding tool (`scaffold_rag_project`) or generate production-ready code blocks containing:
   * **Backend API (`app.py`):** FastAPI async service orchestrating chunking, embeddings, retrieval, and reranking.
   * **Worker/Ingestion Pipeline (`ingest.py`):** Document parsing, chunk header enrichment, and batch vector upserting.
   * **UI Dashboard (`frontend/`):** React/Tailwind single-page workspace encompassing Search, Document Indexing Table, Chunk Inspector Modal, and Settings.
   * **Infrastructure Manifests:** `Dockerfile`, `docker-compose.yml` (FastAPI + Qdrant container), and `requirements.txt`.