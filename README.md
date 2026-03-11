# Azure Multi-Modal Compliance Orchestration Engine

This is a production-grade orchestration engine designed to audit multi-modal video content (OCR + Transcripts) against regulatory policies using a LangGraph multi-agent workflow, RAG, and Azure AI Services.

## Alignment with Resume Bullet Points

- **"Architected a multi-agent LangGraph workflow to audit multimodal video content..."**
  - **Proof:** `src/agent/graph.py` links the nodes from `src/agent/nodes.py`. The `GraphState` passes combined `transcript` and `ocr_text` through a pipeline: `RetrievalAgent` -> `AuditorAgent` -> `ReporterAgent`.
- **"Implemented vector search via Azure AI Search with grounded LLM reasoning..."**
  - **Proof:** `src/rag/index_manager.py` manages an Azure AI Search Vector index. The `AuditorAgent` in `nodes.py` utilizes strict system prompts to ground reasoning *only* in context retrieved by Azure AI Search. `ReporterAgent` uses Pydantic's `with_structured_output` for deterministic reporting.
- **"Integrated LangSmith tracing and Azure telemetry for observability..."**
  - **Proof:** Tracing is automatically inherited natively via `env` variables inside `src/config.py`. It utilizes Azure Monitor OpenTelemetry for deeper telemetry bindings.

## Architecture

1. **Ingestion Script (`scripts/ingest_mock_policies.py`)**: Chunks and pushes regulatory compliance policies into an Azure AI Search vector database.
2. **LangGraph Pipeline (`src/agent/*`)**:
   - `RetrievalAgent`: Contextualizes multi-modal transcripts and OCR. Queries Azure AI Search via vector matching.
   - `AuditorAgent`: Feeds Context + Policies to Azure OpenAI (`gpt-4o`) for strict logical reasoning.
   - `ReporterAgent`: Marshals the unstructured reasoning into a strictly typed JSON output schema representing the final compliance report.

## Setup Instructions

### Prerequisites
You must have access to:
1. **Azure OpenAI:** A `gpt-4o` deployment, and a `text-embedding-3-large` deployment.
2. **Azure AI Search:** A provisioned search resource.
3. **LangSmith:** An active account with an API key generated.

### Installation
1. Clone / Create this repository.
2. Install requirements:
   ```bash
   pip install -r requirements.txt
   ```
3. Copy the `.env` template:
   ```bash
   cp .env.example .env
   ```
4. Fill in `.env` with your precise Azure and Langsmith credentials.

### Execution

1. **Index the Mock Guidelines**:
   You must first run the ingestion script to populate Azure AI Search with the baseline regulatory rules.
   ```bash
   python scripts/ingest_mock_policies.py
   ```

2. **Run the Orchestration Engine:**
   Run the CLI engine over the mock multimodal samples representing standard and non-compliant videos.
   ```bash
   python main.py
   ```

3. **Observe in LangSmith**:
   Navigate to smith.langchain.com -> Projects -> `Video_Compliance_Auditor` to see the full observability pipeline execution.
