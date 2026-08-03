# Tax Accountant AI Twin

A multilingual, jurisdiction-aware Retrieval-Augmented Generation platform for answering tax questions from official tax documents.

Tax Accountant AI Twin is designed to retrieve relevant tax guidance, build evidence-grounded context, and generate answers that remain traceable to their source material. The first release focuses on the core RAG pipeline and FastAPI service. Tax calculations, filing workflows, OCR, agents, and external business integrations are outside the current scope.

---

## Project Goals

Tax information is fragmented across government websites, legislation, rulings, guides, and administrative publications. It also varies by jurisdiction, language, tax type, taxpayer type, and effective date.

This project aims to provide a structured AI system that can:

- Ingest official tax documents
- Preserve jurisdiction and document metadata
- Create searchable vector representations
- Retrieve relevant passages for a tax question
- Generate answers grounded in retrieved evidence
- Return source references with each response
- Support multilingual questions and documents
- Evaluate retrieval and answer quality

The system is not intended to replace a qualified tax professional. Generated answers must remain reviewable and supported by authoritative sources.

---

## Current Scope

The first stage focuses only on building a working, testable RAG application.

### Included

- FastAPI application foundation
- Environment-based configuration
- Health-check endpoint
- Official tax document ingestion
- Text extraction and chunking
- Multilingual embeddings
- Qdrant vector storage
- Metadata-aware retrieval
- LangChain-based RAG orchestration
- Local generation through Ollama
- Evidence-grounded prompts
- Source attribution
- Retrieval and answer evaluation
- LangSmith observability
- Unit and integration testing

### Not Included Yet

- Tax return preparation
- Tax calculations
- Filing or payment submission
- Invoice or receipt processing
- OCR for scanned documents
- Autonomous agents
- User authentication
- Accounting platform integrations
- Production dashboards
- Legal or tax advice automation

---

## Core RAG Flow

```text
Official tax document
        ↓
Document validation
        ↓
Text extraction
        ↓
Metadata enrichment
        ↓
Text chunking
        ↓
Multilingual embeddings
        ↓
Qdrant vector storage
        ↓
Metadata-filtered retrieval
        ↓
Context construction
        ↓
Grounded prompt
        ↓
Local language model
        ↓
Answer with sources
```

For each question, the system retrieves previously indexed tax-document chunks rather than processing the original documents again.

```text
User question
      ↓
Question validation
      ↓
Query embedding
      ↓
Jurisdiction-aware search
      ↓
Relevant tax passages
      ↓
Grounded answer generation
      ↓
Answer, citations, and metadata
```

---

## Architecture Principles

- Keep API routing separate from application logic.
- Keep ingestion, retrieval, and generation independently testable.
- Preserve source, jurisdiction, language, tax type, and effective-date metadata.
- Generate answers only from retrieved evidence.
- Return a clear fallback when the available context is insufficient.
- Keep model, embedding, and vector-store integrations replaceable.
- Validate data at system boundaries.
- Make retrieval and generation observable.
- Evaluate the RAG pipeline with repeatable datasets and metrics.
- Avoid adding abstractions before they solve a demonstrated need.

---

## Technology Stack

| Component               | Technology                   |
| ----------------------- | ---------------------------- |
| Language                | Python 3.12+                 |
| API framework           | FastAPI                      |
| ASGI server             | Uvicorn                      |
| Validation and settings | Pydantic, Pydantic Settings  |
| RAG orchestration       | LangChain                    |
| Local model runtime     | Ollama                       |
| Vector database         | Qdrant                       |
| Embeddings              | Multilingual embedding model |
| Observability           | LangSmith                    |
| RAG evaluation          | Ragas                        |
| Testing                 | Pytest                       |
| Linting and formatting  | Ruff                         |

Model names and retrieval settings will be configurable rather than tightly coupled to the application code.

---

## Project Structure

```text
tax-accountant-ai-twin/
├── .github/
│   ├── ISSUE_TEMPLATE/
│   ├── workflows/
│   └── PULL_REQUEST_TEMPLATE.md
├── data/
│   ├── evaluation/
│   ├── processed/
│   └── raw/
├── docs/
│   ├── architecture/
│   ├── evaluation/
│   ├── experiments/
│   └── planning/
├── prompts/
│   ├── query_rewrite/
│   └── tax_answer/
├── scripts/
├── src/
│   └── tax_accountant_ai/
│       ├── api/
│       ├── core/
│       ├── evaluation/
│       ├── generation/
│       ├── ingestion/
│       ├── observability/
│       ├── rag/
│       └── retrieval/
├── tests/
│   ├── evaluation/
│   ├── integration/
│   └── unit/
├── .gitignore
├── LICENSE
├── pyproject.toml
└── README.md
```

The structure may evolve as the implementation reveals clearer boundaries.

---

## Installation

### Prerequisites

Install:

- Python 3.12 or later
- Git
- Ollama
- Qdrant, either locally or through Docker

### 1. Clone the repository

```bash
git clone <repository-url>
cd tax-accountant-ai-twin
```

Replace `<repository-url>` with the GitHub repository URL.

### 2. Create a virtual environment

#### Windows PowerShell

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

#### Linux or macOS

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install the project

Install the application and development dependencies:

```powershell
python -m pip install -e ".[dev]"
```

Install only the application dependencies:

```powershell
python -m pip install -e .
```

### 4. Configure environment variables

Copy the example environment file:

```powershell
Copy-Item .env.example .env
```

Linux or macOS:

```bash
cp .env.example .env
```

The final environment configuration will include settings such as:

```text
APP_NAME
APP_ENV
LOG_LEVEL
OLLAMA_BASE_URL
OLLAMA_MODEL
EMBEDDING_MODEL
QDRANT_URL
QDRANT_COLLECTION_NAME
LANGSMITH_TRACING
LANGSMITH_API_KEY
```

Do not commit secrets or local credentials.

---

## Running the Application

The FastAPI application entry point will be:

```text
tax_accountant_ai.main:app
```

Run it from the project root:

```powershell
uvicorn tax_accountant_ai.main:app --reload
```

The API will be available at:

```text
http://127.0.0.1:8000
```

Swagger documentation:

```text
http://127.0.0.1:8000/docs
```

OpenAPI schema:

```text
http://127.0.0.1:8000/openapi.json
```

Health check:

```text
http://127.0.0.1:8000/health
```

---

## Planned API Endpoints

| Method   | Endpoint                   | Description                                 |
| -------- | -------------------------- | ------------------------------------------- |
| `GET`    | `/health`                  | Check application availability              |
| `POST`   | `/documents/ingest`        | Validate, process, and index a tax document |
| `POST`   | `/questions/ask`           | Ask a question using retrieved tax evidence |
| `GET`    | `/documents/{document_id}` | Retrieve indexed-document metadata          |
| `DELETE` | `/documents/{document_id}` | Remove a document and its vectors           |

The exact API contract will be defined incrementally with Pydantic request and response models.

---

## Tax Document Metadata

Each indexed chunk should preserve metadata needed for reliable tax retrieval.

Example:

```json
{
  "document_id": "uuid",
  "source_title": "Corporate Income Tax Guide",
  "source_url": "https://example.gov/tax-guide",
  "jurisdiction": "TH",
  "language": "en",
  "tax_type": "corporate_income_tax",
  "authority": "Official Tax Authority",
  "effective_date": "2026-01-01",
  "page_number": 12,
  "chunk_index": 8
}
```

This metadata will support filtering, source attribution, jurisdiction control, and future effective-date validation.

---

## Grounded Answering

The generation layer will follow strict rules:

1. Use only the supplied retrieved context.
2. Do not invent tax rules, thresholds, deadlines, or rates.
3. State when the context is insufficient.
4. Preserve jurisdiction and effective-date distinctions.
5. Return the supporting sources.
6. Avoid presenting generated output as professional tax advice.

A response may follow this general shape:

```json
{
  "answer": "The retrieved guidance states that...",
  "jurisdiction": "TH",
  "sources": [
    {
      "document_id": "uuid",
      "source_title": "Corporate Income Tax Guide",
      "page_number": 12,
      "chunk_index": 8,
      "score": 0.86
    }
  ]
}
```

---

## Evaluation Strategy

The RAG system will be evaluated as separate components rather than only as an end-to-end chatbot.

### Retrieval evaluation

- Context precision
- Context recall
- Hit rate
- Mean reciprocal rank
- Metadata-filter correctness

### Generation evaluation

- Faithfulness
- Answer relevancy
- Citation correctness
- Unsupported-claim detection
- Refusal quality when evidence is insufficient

### Engineering evaluation

- API validation
- Error handling
- Configuration behavior
- Ingestion consistency
- Vector-store behavior
- Regression testing
- Observability coverage

Evaluation datasets will be stored under:

```text
data/evaluation/
```

Evaluation reports and experiment notes will be stored under:

```text
docs/evaluation/
docs/experiments/
```

---

## Testing

Run the complete test suite:

```powershell
pytest -v
```

Run Ruff checks:

```powershell
ruff check .
```

Future tests will cover:

- Configuration loading
- Health endpoint behavior
- Document validation
- Text extraction
- Chunk boundaries and overlap
- Metadata preservation
- Embedding generation
- Qdrant indexing
- Retrieval filtering
- Prompt construction
- Grounded fallback behavior
- Source attribution
- End-to-end RAG responses

External services can be replaced with test doubles where active Ollama or Qdrant instances are unnecessary.

---

## Development Roadmap

The project is limited to four short implementation sprints.

### Sprint 1 — Application Foundation

- Repository and Python configuration
- FastAPI application
- Settings and logging
- Health endpoint
- Initial tests

### Sprint 2 — Document Ingestion

- Tax-document loaders
- Text cleaning
- Chunking
- Metadata model
- Ingestion tests

### Sprint 3 — Retrieval and Generation

- Multilingual embeddings
- Qdrant integration
- Metadata-aware retrieval
- LangChain RAG chain
- Ollama generation
- Source-grounded question endpoint

### Sprint 4 — Evaluation and Observability

- LangSmith tracing
- Ragas evaluation
- Evaluation dataset
- Retrieval and generation metrics
- Regression tests
- Final architecture review

---

## Development Status

The repository foundation is currently being established.

```text
Repository setup        Complete
Python environment      Complete
Project packaging       Complete
GitHub templates        Complete
MIT License             Complete
FastAPI foundation      Next
Document ingestion      Planned
Vector retrieval        Planned
Answer generation       Planned
Evaluation              Planned
```

The README describes the target Stage 1 architecture. Features marked as planned are not yet implemented.

---

---

## User Journey

```text
PDF
 │
 ▼
Read every page
 │
 ▼
Extract text
 │
 ▼
Clean text
 │
 ▼
Split into chunks
 │
 ▼
Generate embeddings
 │
 ▼
Store in Qdrant

```

---

## Future Vision

```text
                User
                  │
                  ▼
             FastAPI
                  │
                  ▼
           Question Router
                  │
      ┌───────────┴───────────┐
      ▼                       ▼

Tax Knowledge RAG Future AI Agents
│ │
▼ ▼
Qdrant Tax Calculator
│ Document Analyzer
▼ Filing Assistant
Ollama Workflow Agent

```

---

## Responsible Use

Tax rules can change and may depend on jurisdiction, taxpayer status, transaction details, dates, treaties, administrative guidance, and legal interpretation.

This project:

- Provides evidence-grounded informational assistance
- Does not replace professional tax or legal advice
- Should not be used as the sole basis for filing or payment decisions
- Must expose source material for human review
- Should favor explicit uncertainty over unsupported answers

---

## Author

**Matt**  
Software Engineer focused on AI engineering and backend systems.

---

## License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.
