---
name: choosing-vector-db-by-datatype
title: "Choosing Vector Database by Data Type & Scale"
description: "Evaluate whether a dedicated vector database is necessary, compare relational/in-memory alternatives, and select the optimal vector store based on content type, metadata topology, and scale."
allowed-tools:
- Read
- Grep
- Glob
- Bash
category: "vector-databases"
tags: ["selection", "text", "multimodal", "code", "comparison", "pgvector", "in-memory", "scale-evaluation"]
version: 2.0.0
---

## Overview
Selecting a vector database is not always mandatory for RAG or semantic search pipelines. This skill provides an architectural decision framework to first evaluate **whether you actually need a dedicated vector database**, compare in-memory and relational alternatives (such as NumPy/FAISS or `pgvector`), and systematically select the appropriate storage engine based on data type (text, code, multimodal), operational constraints, and scale.

---

## Step 0: The "Do You Need a Dedicated Vector DB?" Gate

Before provisioning specialized infrastructure or hosted vector clusters, evaluate your scale, latency SLA, and existing stack against the following matrix:

```
[ Incoming Corpus & Access Requirements ]
  │
  ├── Corpus < 10,000 chunks & Simple Retrieval?
  │     └── STOP: Use In-Memory FAISS, Scikit-learn, or NumPy. No separate database needed.
  │
  ├── Existing Relational Stack (PostgreSQL) & Moderate Scale (< 1M chunks)?
  │     └── STOP: Enable pgvector (HNSW/IVFFlat index). Avoid data duplication across clusters.
  │
  ├── Exact Keyword / Entity / Code Identifiers Only?
  │     └── STOP: Use Full-Text Search / BM25 (Elasticsearch, OpenSearch, SQLite FTS5).
  │
  └── Production Scale (> 100k - millions), Heavy Metadata Filtering, or Hybrid Rerank Pipelines?
        └── PROCEED: Provision a dedicated, specialized Vector Database (Qdrant, Pinecone, Milvus, Weaviate).
```

### Evaluation Criteria Matrix

| Approach | Typical Volume Range | Latency (P95) | Infra Footprint | Best When |
|:---|:---|:---|:---|:---|
| **In-Memory (NumPy / FAISS Flat)** | 100 – 10,000 chunks | < 15ms (exact scan) | Zero extra daemons (Python process RAM) | Lightweight apps, ephemeral worker scripts, embedded desktop tools |
| **Relational Extension (`pgvector`)** | 5,000 – 1,000,000 chunks | 20 – 60ms (HNSW) | Shared PostgreSQL instance | You already run Postgres, require ACID compliance, or join vectors directly with business tables |
| **Full-Text Index (BM25 / FTS5)** | Any scale | < 20ms | Native DB or search cluster | Keyword-exact lookups, SKU numbers, strict legal citations without semantic drift |
| **Dedicated Vector DB (Qdrant / Milvus / Pinecone)** | 50,000 – 100,000,000+ chunks | 10 – 40ms (HNSW/DiskANN) | Managed SaaS or dedicated container | Complex multi-tenant payload filtering, high QPS, dense+sparse hybrid search, multimodal embeddings |

---

## Problem Statement
Rushing into a specialized vector store introduces unnecessary infrastructure debt:
- Small corpora (< 10k items) incur operational and hosting costs for zero latency or accuracy benefit.
- Running separate vector clusters alongside relational databases forces manual data synchronization and distributed consistency headaches.
- Different dedicated databases excel at fundamentally different workloads (payload filtering vs. graph relations vs. enterprise horizontal sharding).

---

## Architectural Comparison Matrix (When Dedicated Vector DB is Required)

### 1. Text-Heavy & Hybrid Production Workloads

| Database | Primary Strengths | Trade-offs & Weaknesses | Recommended For |
|:---|:---|:---|:---|
| **[Qdrant](https://qdrant.tech/documentation/)** | Open-source, payload indexing, native hybrid dense+sparse (BM42/SPLADE), payload-aware HNSW | Smaller cloud community than Pinecone | Production RAG, strict metadata filtering, cost-conscious self-hosting |
| **[Pinecone](https://docs.pinecone.io/)** | Fully managed serverless, zero infrastructure ops, auto-scaling | Closed source, vendor lock-in, consumption pricing spikes | Enterprise with strict zero-maintenance mandates |
| **[Weaviate](https://docs.weaviate.io/weaviate/introduction)** | Modular vectorizer plugins, GraphQL interface, schema-first design | Higher memory overhead, steeper learning curve | Teams requiring unified vector + graph object relationships |
| **[ChromaDB](https://docs.trychroma.com/)** | Zero-config embedded SQLite/DuckDB mode, pythonic API | Limited distributed clustering, weaker high-concurrency scaling | Local prototyping, local agents, small-to-medium scale applications |
| **[Milvus](https://milvus.io/docs)** | Cloud-native microservices architecture, horizontal scalability to billions of vectors | High operational complexity (requires Kafka, etcd, MinIO) | Large enterprise data platforms with dedicated DevOps support |

### 2. Codebases, Schemas & Structured Entities

| Database | Primary Strengths | Trade-offs & Weaknesses | Recommended For |
|:---|:---|:---|:---|
| **[Qdrant](https://qdrant.tech/documentation/)** | High-performance metadata payload filtering (filter by repo, language, branch) | No native AST code parser built-in | Code search with deep repository and file-tree filters |
| **[Weaviate](https://docs.weaviate.io/weaviate/introduction)** | Cross-references between classes, modules, and functions via graph links | Ingestion setup complexity | Code dependency graphs and call-hierarchy exploration |
| **[Elasticsearch / OpenSearch](https://www.elastic.co/guide/en/elasticsearch/reference/current/index.html)** | Industry-standard BM25 analyzer tokenizers combined with dense vector kNN | High resource consumption; vector search is not first-class | Exact function/symbol matching combined with semantic retrieval |
| **[ChromaDB](https://docs.trychroma.com/)** | Drop-in SQLite file storage without local network ports | Single-node bottlenecks | Local IDE plugins, developer co-pilots, offline code assistants |

### 3. Multimodal (Cross-Modal Text, Images & Audio)

| Database | Primary Strengths | Trade-offs & Weaknesses | Recommended For |
|:---|:---|:---|:---|
| **[Qdrant](https://qdrant.tech/documentation/)** | Named vectors per single point (store text vector, image vector, and patch vector in one record) | Requires manual coordination of external embedding models | Custom multimodal pipelines with multi-vector querying |
| **[Weaviate](https://docs.weaviate.io/weaviate/introduction)** | Built-in CLIP / Multi2Vec modules, automatic media ingestion | Resource heavy when running integrated inference modules | Direct text-to-image or image-to-image search with automated transformations |
| **[Milvus](https://milvus.io/docs)** | Multi-vector search execution with flexible reranking weights | Heavy container footprints | Large-scale production multimodal repositories (> 5M media items) |
| **[Pinecone](https://docs.pinecone.io/)** | Namespace partitioning, integrated sparse-dense vector vectors | Limited native multi-vector joint reranking | Simple dual-index multimodal architectures |

---

## Implementation & Selection Framework

### Step 1: Volume & Infrastructure Audit
- Quantify the total expected document chunks over the next 12 months.
- If total chunks $\le 10,000$, select **In-Memory FAISS / NumPy** or embedded **ChromaDB**.
- If your system already relies on PostgreSQL, benchmark **`pgvector`** before evaluating external services.

### Step 2: Query Pattern & Filter Complexity
- **Simple semantic similarity:** Any flat or HNSW index satisfies the requirement.
- **Complex payload constraints (e.g., `tenant_id == X AND timestamp > Y AND status IN (...)`):** Select **Qdrant** or **Milvus** to execute pre-filtering during HNSW traversal without recall degradation.
- **Exact keywords + Semantic context:** Select a solution offering native dense-sparse hybrid indexing (**Qdrant**, **Pinecone**, or **Elasticsearch**).

### Step 3: Deployment Envelope & Operational Capability
- **Air-Gapped / On-Prem / Local:** Choose **Qdrant (Docker)** or **ChromaDB**. Avoid complex distributed clusters unless dedicated infrastructure engineers are available.
- **Serverless / Managed Cloud:** Choose **Qdrant Cloud** or **Pinecone Serverless**.

### Step 4: Prototyping & Migration Strategy
- Store canonical vector IDs alongside persistent business entity IDs.
- Never treat the vector database as the primary source of truth; always keep the original raw chunks in persistent object storage (S3, MinIO, or disk).
- Decouple retrieval interfaces using standard repository adapters (`VectorStoreAdapter`) to allow zero-downtime database swapping.

---

## When to Use This Skill
- Designing a new RAG system from scratch and deciding whether vector infrastructure is required.
- Evaluating whether to migrate from PostgreSQL/Elasticsearch to a specialized vector database.
- Selecting between embedded, cloud-managed, and self-hosted vector engines.
- Architecting multimodal or code-specific retrieval pipelines.

## When NOT to Use This Skill
- When an existing production database already meets performance, latency, and cost SLAs.
- For static datasets (< 1,000 docs) where simple linear scan (`exact Cosine Similarity`) runs under 5ms.
- When an upstream framework (such as a fully managed platform like AWS Bedrock Knowledge Bases or GCP Vertex Search) abstracts the underlying vector storage layer.

## Related Skills
- [Qdrant Setup for RAG](../qdrant-setup-rag/SKILL.md) - Setting up Qdrant locally and in production
- [Hybrid Search BM25 + Dense](../../retrieval-strategies/hybrid-search-bm25-dense/SKILL.md) - Combining lexical and vector retrieval
- [RAG for Code Documentation](../../data-type-handling/rag-for-code-documentation/SKILL.md) - Code-specific RAG architectures
- [RAG for Multimodal Content](../../data-type-handling/rag-for-multimodal-content/SKILL.md) - Multimodal ingestion and querying

## Metrics & Success Criteria
- **Architectural Minimalism:** Vector DB is only introduced when scale, filtering, or QPS mandates it.
- **Cost Efficiency:** Zero unnecessary recurring cloud cluster or RAM expenses for small-scale datasets.
- **Retrieval P95 Latency:** Search latency adheres to the target envelope (< 50ms for dedicated stores, < 15ms for in-memory).
- **Zero Lock-In:** Raw chunk storage remains independent of the chosen vector indexing engine.