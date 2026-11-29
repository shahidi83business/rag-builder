---
name: rag-skills
description: Use this skill when building, debugging, designing, or improving Retrieval-Augmented Generation systems, including product requirements discovery, end-to-end architecture wizards, chunking, vector database selection, hybrid search, reranking, multimodal RAG, code documentation RAG, retrieval latency, evaluation metrics, UI components, and production deployment.
---

# RAG Skills Router & Execution Catalog

This skill routes RAG implementation and design tasks to the appropriate guide in this repository. Use it whenever an AI agent, developer, or system architect begins building, refactoring, evaluating, or designing a Retrieval-Augmented Generation pipeline.

## How to Use This Skill

1. **Check Initial Stage**:
   - If starting a new system from scratch or defining product scope $\rightarrow$ Route directly to **Product Discovery** (`skills/product-requirements-architect/SKILL.md`).
   - If architectural specs are clear and full-stack technical configuration is required $\rightarrow$ Route to **End-to-End Wizard** (`skills/end-to-end-rag-wizard-builder/SKILL.md`).
   - If diagnosing or optimizing an existing pipeline component $\rightarrow$ Match the bottleneck against the **Decision & Diagnostic Matrix** below.
2. Open the matching guide under `skills/`.
3. Adhere to the guide's decision trees, explicit trade-offs, and verification metrics.
4. Use lightweight pseudocode patterns, then refer to the linked external open-source references for battle-tested production implementations.

---

## Decision & Diagnostic Matrix

| If the User's Intent or Bottleneck is... | Core Domain | Recommended Route |
| :--- | :--- | :--- |
| Starting a new RAG project, clarifying buyers vs. end-users, or defining JTBD/UI scope | **Product Discovery** | `skills/product-requirements-architect/SKILL.md` |
| Designing full-stack RAG architecture, decision tree traversal, and code prep | **Architecture Wizard** | `skills/end-to-end-rag-wizard-builder/SKILL.md` |
| Answers drop context mid-sentence or lose heading structure | Chunking Boundaries | `skills/chunking/hierarchical-chunking/SKILL.md`<br>`skills/chunking/semantic-chunking/SKILL.md` |
| Deciding whether a vector DB is needed vs. In-Memory FAISS or PostgreSQL `pgvector` | DB Decision Gate | `skills/vector-databases/choosing-vector-db-by-datatype/SKILL.md` |
| Specific keyword hits, IDs, or exact codes are missed in dense search | Lexical vs Semantic Match | `skills/retrieval-strategies/hybrid-search-bm25-dense/SKILL.md` |
| Low Precision@K; irrelevant context pollutes prompt windows | Candidate Re-scoring | `skills/retrieval-strategies/multi-pass-retrieval-with-reranking/SKILL.md` |
| High RAM cost or scaling beyond 5M vectors | Vector DB Infrastructure | `skills/vector-databases/qdrant-for-production-rag/SKILL.md` |
| Ingestion of Python/TypeScript codebases, schemas, or APIs | Data Modality: Code | `skills/data-type-handling/rag-for-code-documentation/SKILL.md` |
| Processing tables, charts, scanned PDFs, or diagrams | Data Modality: Visual | `skills/data-type-handling/rag-for-multimodal-content/SKILL.md` |
| P95 retrieval latency exceeds acceptable thresholds (>200ms) | Latency & Caching | `skills/performance-optimization/optimize-retrieval-latency/SKILL.md` |
| Hallucinations, ungrounded answers, or missing CI regression gates | Evaluation & Guardrails | `skills/evaluation-metrics/rag-evaluation-frameworks/SKILL.md`<br>`skills/evaluation-metrics/generation-evaluation-metrics/SKILL.md` |
| Multi-hop reasoning across scattered entity relationships | Entity Linking | `skills/retrieval-strategies/graph-rag/SKILL.md` |
| Implementing frontend chat layouts, tables, and settings interfaces | User Interface | `skills/ui_skills/dashboard-layout/SKILL.md`<br>`skills/ui_skills/data-tables/SKILL.md` |

---

## Skill Routes

### Product Discovery & Full-Stack Wizard

- `skills/product-requirements-architect/SKILL.md`: Mandatory Stage 1 trigger for new RAG applications. Guides structured interviews to delineate buyer persona vs. end-user operators, core Jobs-to-be-Done (JTBD), UI aesthetics, and localization before committing to technical architecture. Outputs `product_spec.json`.
- `skills/end-to-end-rag-wizard-builder/SKILL.md`: Stage 2 orchestration engine. Ingests product specifications, evaluates vector database necessity, determines chunking and hybrid retrieval strategies, and outputs `rag_config.json` with instructions for LLM-driven direct code generation.

### Chunking

- `skills/chunking/semantic-chunking/SKILL.md`: Chunk by semantic boundary shifts instead of arbitrary fixed token limits.
- `skills/chunking/hierarchical-chunking/SKILL.md`: Preserve document hierarchy across sections, headings, and nested structures with parent-child indexing.
- `skills/chunking/sliding-window-chunking/SKILL.md`: Add deterministic token overlap to preserve sentence context near borders.
- `skills/chunking/contextual-chunk-headers/SKILL.md`: Prepend inherited document metadata and section paths to chunk text.
- `skills/chunking/choosing-a-chunking-framework/SKILL.md`: Select chunking libraries and parsing frameworks based on corpus formats.

### Vector Databases

- `skills/vector-databases/choosing-vector-db-by-datatype/SKILL.md`: Gatekeeper evaluation to verify if a dedicated vector DB is required or if In-Memory FAISS, SQLite, or `pgvector` suffices across text, code, and multimodal data.
- `skills/vector-databases/qdrant-setup-rag/SKILL.md`: Set up Qdrant for RAG with metadata payload schemas and payload-accelerated filtering.
- `skills/vector-databases/qdrant-for-production-rag/SKILL.md`: Operate Qdrant in production environments using scalar quantization, on-disk vectors, and sharding.

### Retrieval Strategies

- `skills/retrieval-strategies/hybrid-search-bm25-dense/SKILL.md`: Combine sparse keyword matching (BM25/SPLADE) with dense semantic embeddings via Reciprocal Rank Fusion (RRF).
- `skills/retrieval-strategies/multi-pass-retrieval-with-reranking/SKILL.md`: Retrieve broadly with bi-encoders, then rescore top candidates with a cross-encoder model.
- `skills/retrieval-strategies/query-transformation-strategies/SKILL.md`: Rewrite, decompose, step-back, or expand user queries before vector lookups.
- `skills/retrieval-strategies/hyde-hypothetical-document-embeddings/SKILL.md`: Generate hypothetical answer documents to bridge query-document semantic gaps.
- `skills/retrieval-strategies/hype-hypothetical-prompt-embeddings/SKILL.md`: Index reverse prompt hypotheses alongside source content for reverse question answering.
- `skills/retrieval-strategies/self-rag/SKILL.md`: Integrate reflection tokens for self-assessment of retrieval necessity and hallucination validation.
- `skills/retrieval-strategies/raptor-hierarchical-retrieval/SKILL.md`: Build recursive tree-structured summaries for corpus-level thematic retrieval.
- `skills/retrieval-strategies/context-enrichment-window/SKILL.md`: Retrieve granular chunks and inject surrounding sentence windows into LLM generation context.
- `skills/retrieval-strategies/adaptive-retrieval/SKILL.md`: Dynamically route queries between direct generation, single retrieval, and multi-step workflows based on query complexity.
- `skills/retrieval-strategies/explainable-retrieval/SKILL.md`: Improve attribution with precise citation offsets, snippet anchors, and verification scores.
- `skills/retrieval-strategies/crag-corrective-rag/SKILL.md`: Validate retrieved confidence scores and trigger fallback web/corpus searches on ambiguity.
- `skills/retrieval-strategies/graph-rag/SKILL.md`: Traverse knowledge graph entity relationships to resolve multi-hop, non-local queries.

### Data Type Handling

- `skills/data-type-handling/rag-for-code-documentation/SKILL.md`: AST-aware partitioning, function/class signature indexing, and syntax-aware retrieval.
- `skills/data-type-handling/rag-for-multimodal-content/SKILL.md`: Multi-vector and dual-encoder indexing for diagrams, tables, charts, and image-text pairs.

### Performance Optimization

- `skills/performance-optimization/optimize-retrieval-latency/SKILL.md`: Sub-50ms retrieval via exact and semantic caching, HNSW exploration parameter tuning, and asynchronous pipelining.

### Evaluation Metrics

- `skills/evaluation-metrics/retrieval-evaluation-metrics/SKILL.md`: Benchmark retrieval stages with MRR, nDCG, HitRate@K, Context Precision, and Context Recall.
- `skills/evaluation-metrics/generation-evaluation-metrics/SKILL.md`: Score generation output for faithfulness, answer relevancy, and hallucination rates via LLM-as-a-judge.
- `skills/evaluation-metrics/rag-evaluation-frameworks/SKILL.md`: Integrate automated evaluation tools (Ragas, TruLens, DeepEval) into CI/CD regression gates.

### RAG Agents

- `skills/rag-agents/agentic-rag-routing/SKILL.md`: Implement semantic and function routers to dynamically select indexes, corpora, or external search tools.
- `skills/rag-agents/multi-agent-rag-orchestration/SKILL.md`: Coordinate specialized planner, researcher, critic, and writer agents for complex research synthesis.

### Deployment

- `skills/deployment/production-rag-deployment/SKILL.md`: Containerization, FastAPI serving architectures, health checks, rate limits, and zero-downtime deployments.
- `skills/deployment/index-versioning-and-reindexing/SKILL.md`: Blue/green collection swapping, schema migration, and embedding version upgrades without service interruption.

### UI Components

- `skills/ui_skills/dashboard-layout/SKILL.md`: Modular layouts for chat sidebars, conversation histories, and status banners.
- `skills/ui_skills/data-tables/SKILL.md`: High-density tabular display for chunk management, ingestion logs, and index statistics.
- `skills/ui_skills/empty-and-loading-states/SKILL.md`: Streaming skeletons, retrieval progress bars, and informative empty dataset states.
- `skills/ui_skills/settings-pages/SKILL.md`: Administrative configuration interfaces for API keys, similarity thresholds, and model selection.
- `skills/ui_skills/forms-and-validation/SKILL.md`: Document upload forms, validation schemas, and real-time ingestion status indicators.
- `skills/ui_skills/modals-and-dialogs/SKILL.md`: Interactive modals for source document inspections, citation overlays, and confirmation dialogs.

---

## Success Criteria

- New RAG initiatives consistently execute the product discovery stage before selecting engineering stacks.
- Technical architecture decisions avoid premature infrastructure complexity (e.g., dedicated vector stores when simple in-memory indices suffice).
- The pipeline design establishes strict boundary definitions for chunks, evaluation criteria, and metadata schemas up front.
- Downstream code generation relies on explicit, structured JSON specifications rather than static boilerplate templates.