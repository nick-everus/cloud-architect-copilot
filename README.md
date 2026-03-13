# Cloud Architect Copilot

An AI-powered system that generates production-grade cloud architecture plans from high-level infrastructure goals.

Submit a plain-language infrastructure goal and receive a complete architecture plan including service recommendations, cost estimates, security review, Terraform, and a Mermaid diagram — all in one API call.

---

## System Architecture

The system runs a sequential multi-agent pipeline orchestrated by **LangGraph**:

```
User Request
    ↓
Requirement Analysis Agent   — extracts workload type, traffic, compliance requirements
    ↓
Architecture Planning Agent  — decomposes the problem into component tasks
    ↓
Research Agent (RAG)         — retrieves relevant best practices from local knowledge base
    ↓
Architecture Design Agent    — designs services, topology, scaling, and reliability strategy
    ↓
Cost Estimation Agent        — estimates monthly infrastructure costs
    ↓
Security & Compliance Agent  — evaluates against SOC2, HIPAA, FedRAMP
    ↓
Terraform Generation Agent   — generates infrastructure-as-code
    ↓
Diagram Agent                — generates a Mermaid architecture diagram
    ↓
Reviewer Agent               — identifies weaknesses and improvement opportunities
    ↓
Final Assembly → API Response
```

### Repository Structure

```
cloud-architect-copilot/
├── app/
│   └── main.py                  # FastAPI app entry point
├── api/
│   └── routes.py                # POST /plan endpoint
├── graph/
│   ├── state.py                 # LangGraph ArchitectureState TypedDict
│   └── architecture_graph.py   # StateGraph pipeline definition
├── agents/
│   ├── requirement_agent.py
│   ├── planner_agent.py
│   ├── research_agent.py
│   ├── architect_agent.py
│   ├── cost_agent.py
│   ├── security_agent.py
│   ├── terraform_agent.py
│   ├── diagram_agent.py
│   └── reviewer_agent.py
├── rag/
│   ├── embeddings.py            # Embedding generation
│   ├── ingestion.py             # Document ingestion into ChromaDB
│   └── retriever.py             # Semantic retrieval
├── knowledge/
│   ├── cloud_patterns/          # AWS, Azure, GCP architecture guidance
│   └── compliance/              # SOC2, HIPAA, FedRAMP documentation
├── schemas/
│   ├── request.py               # PlanRequest schema
│   ├── architecture_plan.py     # ArchitecturePlanResponse schema
│   └── cost_estimate.py         # CostEstimate schema
├── services/
│   ├── llm_provider.py          # LLM factory (Anthropic / OpenAI / stub)
│   └── embedding_provider.py    # Embedding factory
├── utils/
│   ├── logging.py               # Standard logging setup
│   └── prompts.py               # All agent prompt templates
├── tests/
│   └── test_pipeline.py
├── requirements.txt
├── .env.example
└── README.md
```

---

## Installation

### Prerequisites

- Python 3.12+
- An Anthropic or OpenAI API key (optional — the system runs with stub responses without one)

### Steps

```bash
# 1. Clone the repository
git clone <repo-url>
cd cloud-architect-copilot

# 2. Create a virtual environment
python3.12 -m venv .venv
source .venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Configure environment
cp .env.example .env
# Edit .env and add your ANTHROPIC_API_KEY or OPENAI_API_KEY

# 5. (Optional) Ingest the local knowledge base into ChromaDB
python rag/ingestion.py
```

---

## Running the API

```bash
python app/main.py
```

The server starts at `http://localhost:8000`.

Interactive API docs: `http://localhost:8000/docs`

### Environment variables

| Variable | Default | Description |
|---|---|---|
| `LLM_PROVIDER` | auto-detected | `anthropic` or `openai` |
| `ANTHROPIC_API_KEY` | — | Anthropic API key |
| `ANTHROPIC_MODEL` | `claude-sonnet-4-6` | Anthropic model ID |
| `OPENAI_API_KEY` | — | OpenAI API key |
| `OPENAI_MODEL` | `gpt-4o` | OpenAI model ID |
| `PORT` | `8000` | Server port |
| `LOG_LEVEL` | `INFO` | Logging level |
| `RELOAD` | `false` | Enable uvicorn auto-reload |

---

## API Reference

### POST /plan

Generate a full architecture plan from a high-level goal.

**Request**

```json
{
  "goal": "Design a highly available AWS architecture capable of supporting 1 million users."
}
```

**Response**

```json
{
  "architecture": "A highly available, multi-tier web application on AWS...",
  "services": [
    "Amazon CloudFront",
    "AWS WAF",
    "Application Load Balancer",
    "Amazon ECS (Fargate)",
    "Amazon RDS (PostgreSQL Multi-AZ)",
    "Amazon ElastiCache (Redis)",
    "Amazon S3"
  ],
  "diagram": "```mermaid\nflowchart TD\n    User --> CloudFront\n    ...\n```",
  "cost_estimate": "Estimated total: ~$992/month\n  [compute] ECS Fargate: $280/mo\n  ...",
  "security_review": "Risk: No secrets management configured\nRecommendation: Enable AWS Secrets Manager\n...",
  "terraform": "# Terraform HCL\nterraform {\n  required_providers {\n    aws = ...\n  }\n}\n...",
  "recommendations": [
    "Consider adding RDS Proxy for connection pooling at scale.",
    "Add cross-region S3 replication for disaster recovery."
  ]
}
```

### GET /health

```json
{"status": "ok"}
```

---

## Example curl Request

```bash
curl -X POST http://localhost:8000/plan \
  -H "Content-Type: application/json" \
  -d '{"goal": "Design a highly available AWS architecture capable of supporting 1 million users."}'
```

Pretty-printed output with `jq`:

```bash
curl -s -X POST http://localhost:8000/plan \
  -H "Content-Type: application/json" \
  -d '{"goal": "Design a highly available AWS architecture for 1 million users."}' \
  | jq '{architecture: .architecture, services: .services, cost: .cost_estimate}'
```

---

## Running Without an API Key

The system is designed to run end-to-end even without a configured LLM API key.
In this mode, each agent returns high-quality fallback responses so you can
validate the pipeline before adding credentials.

---

## Running Tests

```bash
pytest tests/ -v
```

---

## Knowledge Base

Architecture best practices are stored as markdown files under `knowledge/`:

- `knowledge/cloud_patterns/aws/` — AWS Well-Architected Framework, HA patterns
- `knowledge/cloud_patterns/azure/` — Azure Architecture Center guidance
- `knowledge/cloud_patterns/gcp/` — Google Cloud Architecture Framework
- `knowledge/compliance/soc2/` — SOC 2 Trust Service Criteria
- `knowledge/compliance/hipaa/` — HIPAA technical safeguards
- `knowledge/compliance/fedramp/` — FedRAMP control requirements

Add additional markdown files to these directories and run `python rag/ingestion.py`
to make them available for RAG retrieval.

---

## Future Extensions

The architecture is designed to support:

- Real cloud pricing APIs (AWS Pricing API, Azure Retail Prices)
- Deployment automation (CDK, Pulumi)
- Interactive architecture editing
- Multi-region planning
- Architecture simulation and load modeling
