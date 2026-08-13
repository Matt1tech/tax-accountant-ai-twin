# Tax Accountant AI Twin

A multilingual, jurisdiction-aware Retrieval-Augmented Generation (RAG)
platform for answering tax questions from official tax documents.

Tax Accountant AI Twin is built as a production-inspired AI engineering
project using the modern LangChain ecosystem. Rather than reimplementing
mature RAG infrastructure, the project focuses on engineering reliable
retrieval, prompt management, evaluation, observability, and LLMOps
around tax-specific business logic.

---

## Engineering Philosophy

This project follows a **LangChain-first** approach.

Official LangChain components are used whenever they provide a
well-supported solution:

- Document loading
- Text splitting
- Embeddings
- Vector stores
- Retrievers
- Prompt templates
- RAG orchestration

Custom engineering is focused on:

- Tax metadata enrichment
- Jurisdiction-aware retrieval
- Source validation
- Prompt versioning
- Evaluation
- Observability
- LLMOps
- FastAPI integration
- Testing

---

## Current Scope

Stage 1 focuses on building a production-inspired Retrieval-Augmented Generation (RAG) system using the LangChain ecosystem.

The foundation now includes document ingestion, metadata-aware retrieval, prompt versioning, LCEL orchestration, streaming responses, and a tested FastAPI API.

The next phase focuses on production readiness through dependency injection improvements, observability, evaluation, and LLMOps.

### Included

- FastAPI foundation
- Environment-based configuration
- Health endpoint
- LangChain document loading
- LangChain `Document` objects
- Tax metadata enrichment
- RecursiveCharacterTextSplitter
- Ingestion orchestration
- Ollama integration (planned in Sprint 3)
- Qdrant integration (planned in Sprint 3)
- LangSmith observability
- Ragas evaluation
- Unit and integration testing

### Not Included Yet

- Tax calculations
- Filing workflows
- OCR
- Autonomous agents
- Accounting integrations
- Authentication

---

## Current RAG Flow

```text
Documents
    ↓
LangChain Document Loader
    ↓
Tax Metadata Enrichment
    ↓
RecursiveCharacterTextSplitter
    ↓
Ollama Embeddings
    ↓
Qdrant Vector Store
    ↓
Metadata-aware Retriever
    ↓
Prompt Versioning
    ↓
LCEL RAG Chain
    ↓
ChatOllama
    ↓
Structured Response
    ↓
FastAPI API
```

---

## Technology Stack

Component Technology

---

Language Python 3.12+
API FastAPI
Validation Pydantic
RAG Framework LangChain
Text Splitters LangChain Text Splitters
Local Models Ollama
Vector Database Qdrant
Observability LangSmith
Evaluation Ragas
Testing Pytest
Linting Ruff

---

## Project Structure

```text
src/
└── tax_accountant_ai/
    ├── api/
    ├── core/
    ├── generation/
    ├── ingestion/
    │   ├── document_loader.py
    │   ├── ingestion_service.py
    │   ├── metadata.py
    │   ├── metadata_enricher.py
    │   └── text_splitter.py
    ├── retrieval/
    ├── evaluation/
    └── observability/
```

---

## Development Roadmap

### Sprint 1 ✅

- FastAPI foundation
- Configuration
- Logging
- Health endpoint

### Sprint 2 ✅

- LangChain document loading
- Tax metadata enrichment
- RecursiveCharacterTextSplitter
- Ingestion pipeline
- Unit testing

### Sprint 3 ✅

- Ollama embeddings
- Qdrant vector store
- Metadata-aware retrieval
- Prompt versioning
- ChatOllama
- LCEL RAG chain
- Streaming responses
- FastAPI RAG endpoint
- Complete unit test suite

### Sprint 3.5

- Refactor dependency injection
- Improve shared service lifecycle
- Improve error handling
- Add structured logging around RAG operations
- Add POST /documents/ingest
- Reuse the existing ingestion + Qdrant pipeline
- Add upload validation and API response schema
- Add endpoint tests
- Test with a larger real tax PDF
- Run full regression tests before Sprint 4

### Sprint 4

- LangSmith tracing
- Ragas evaluation
- Evaluation datasets
- Prompt experiments
- Observability
- LLMOps

---

## Development Status

```text
Repository setup              ✅
FastAPI foundation            ✅
Configuration                 ✅
Logging                       ✅
Health endpoint               ✅
LangChain ingestion           ✅
Metadata enrichment           ✅
Text splitting                ✅
Embeddings                    ✅
Qdrant vector store           ✅
Metadata retrieval            ✅
Prompt versioning             ✅
LCEL chain                    ✅
Streaming responses           ✅
FastAPI endpoint              ✅
Unit testing                  ✅
Observability                 🚧
Evaluation                    🚧
LLMOps                        🚧
```

---

## AI Engineering Skills Demonstrated

- LangChain
- LCEL (LangChain Expression Language)
- Prompt Versioning
- Retrieval-Augmented Generation
- Metadata-aware Retrieval
- FastAPI
- Ollama
- Qdrant
- Streaming Responses
- Dependency Injection
- Unit Testing
- Software Architecture
- Prompt Engineering
- LLM Application Development

---

## License

MIT License.
