# Azure Multi-Modal Compliance Orchestrator

[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/release/python-3100/)
[![Azure](https://img.shields.io/badge/azure-%230072C6.svg?style=flat&logo=microsoftazure&logoColor=white)](https://azure.microsoft.com/en-us/)
[![LangChain](https://img.shields.io/badge/LangChain-1C3C3C?style=flat&logo=langchain&logoColor=white)](https://python.langchain.com/)

An enterprise-grade orchestration engine designed to audit multi-modal video content (OCR + Transcripts) against regulatory policies. It relies on a multi-agent **LangGraph** workflow backed by **Azure AI Services** and **RAG** for grounded, deterministic policy enforcement.

I built this project to experiment with stateful agent workflows and enforce strict outputs using Pydantic and Azure OpenAI.

## Features & Architecture

* **RAG Vector Enforcement:** Uses `Azure AI Search` and `text-embedding-3-large` to fetch contextual regulatory rules dynamically.
* **Multi-Agent LangGraph Workflow**: 
  * `RetrievalAgent`: Contextualizes transcripts and OCR against the vector index.
  * `AuditorAgent`: Feeds context and evidence to `gpt-4o` for strict logical reasoning.
  * `ReporterAgent`: Marshals the unstructured reasoning into a strictly typed JSON output schema (Pydantic).
* **Observability Out-of-the-Box:** Natively integrates with **LangSmith** for granular LLM traces and **Azure Monitor OpenTelemetry** for latency/dependency tracking.

## Getting Started

### Prerequisites
You need access to a few paid cloud resources to run everything locally:
- **Azure OpenAI:** A deployed `gpt-4o` and `text-embedding-3-large` model.
- **Azure AI Search:** A provisioned search resource.
- **LangSmith:** Free tier account for agent tracing.

### Installation

1. Clone the repo and install the dependencies:
   ```bash
   git clone https://github.com/lokeshverma16/compliance_engine.git
   cd compliance_engine
   pip install -r requirements.txt
   ```

2. Copy the `.env` template and add your API keys:
   ```bash
   cp .env.example .env
   ```

### Execution

1. **Seed the Vector DB**:
   Run the ingestion script to populate Azure AI Search with the mock regulatory policies (e.g., guidelines against youth vaping, financial disclosure requirements).
   ```bash
   python scripts/ingest_mock_policies.py
   ```

2. **Run the Orchestrator:**
   Kick off the LangGraph engine. It streams simulated multi-modal video data (found in `/mock_data`) into the pipeline.
   ```bash
   python main.py
   ```

3. **Check LangSmith**:
   Log in to `smith.langchain.com` and open the `Video_Compliance_Auditor` project to trace the exact LLM prompt loops, retrieval latency, and graph transitions.
