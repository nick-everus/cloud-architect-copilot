
# CLAUDE.md
This file defines the full system specification for the repository. Follow it exactly when generating code.

Instructions for Claude Code when building the **Cloud Architect Copilot** system.

---

# System Overview

Cloud Architect Copilot is an AI-powered system that generates production-grade cloud architecture plans from high-level infrastructure goals.

The system uses a multi-agent architecture orchestrated with LangGraph to analyze requirements, research best practices, generate infrastructure designs, evaluate risks, and produce implementation artifacts.

Example request:

"Design a highly available AWS architecture capable of supporting 1 million users."

Example outputs:

- architecture design
- service selections
- cost estimation
- security and compliance considerations
- deployment guidance
- infrastructure-as-code templates
- architecture diagrams

The system must be structured as a modular AI architecture reasoning engine.

---

# Core Technology Requirements

The orchestration framework must be:

LangGraph

Primary language:

Python 3.12+

Primary API layer:

FastAPI

Core libraries:

LangGraph
LangChain
Pydantic
Ollama for local-first model execution

Optional cloud model integrations:

OpenAI APIs
Anthropic APIs

Optional libraries:

ChromaDB
tiktoken
httpx
networkx
python-dotenv

Avoid unnecessary frameworks.

---

# Runtime Environment

Primary development environment:

Apple Silicon Mac  
Mac Mini M4 Pro  
64GB RAM

The system must run locally during development without requiring external infrastructure.

---

# System Architecture

The system should implement a LangGraph agent orchestration pipeline.

High level flow:

User Request  
↓  
Requirement Analysis Agent  
↓  
Architecture Planning Agent  
↓  
Knowledge Retrieval Agent (RAG)  
↓  
Architecture Design Agent  
↓  
Cost Estimation Agent  
↓  
Security & Compliance Agent  
↓  
Infrastructure Generation Agent  
↓  
Architecture Diagram Agent  
↓  
Architecture Review Agent  
↓  
Final Response

Each agent should operate as an independent module.

---

# Repository Structure

Claude should generate the following repository structure.

cloud-architect-copilot/

app/
    main.py

api/
    routes.py

graph/
    architecture_graph.py
    state.py

agents/

    requirement_agent.py
    planner_agent.py
    research_agent.py
    architect_agent.py
    cost_agent.py
    security_agent.py
    terraform_agent.py
    diagram_agent.py
    reviewer_agent.py

rag/
    ingestion.py
    retriever.py
    embeddings.py

knowledge/

    cloud_patterns/
        aws/
        azure/
        gcp/

    compliance/
        soc2
        hipaa
        fedramp

schemas/

    request.py
    architecture_plan.py
    cost_estimate.py

services/

    llm_provider.py
    embedding_provider.py

utils/

    logging.py
    prompts.py

tests/

README.md
requirements.txt
.env.example

The codebase should remain modular and readable.

---

# LangGraph State Design

Claude must define a graph state object.

Example state fields:

goal
requirements
tasks
research
architecture
cost_estimate
security_review
terraform
diagram
review_notes
final_output

The LangGraph pipeline must update state progressively.

---

# Agent Responsibilities

## Requirement Agent

Interpret the user's request.

Extract:

- workload type
- traffic expectations
- reliability requirements
- cloud provider preferences
- compliance requirements

Output structured requirements.

---

## Planner Agent

Break the architecture problem into components.

Typical components:

compute  
networking  
storage  
database  
security  
observability  
scaling strategy

---

## Research Agent

Retrieve relevant architecture guidance using RAG.

Sources include:

AWS Well Architected Framework  
Azure Architecture Center  
Google Cloud Architecture Framework

This agent retrieves relevant knowledge chunks for the architecture agent.

---

## Architecture Agent

Design the system architecture.

Output:

- recommended services
- topology
- scaling strategy
- data layer design
- reliability strategy
- availability zones and redundancy

Support:

AWS  
Azure  
GCP

---

## Cost Estimation Agent

Estimate infrastructure cost using service pricing heuristics.

Include:

compute costs  
database costs  
storage costs  
network costs

Output approximate monthly estimates.

---

## Security & Compliance Agent

Evaluate architecture against compliance frameworks.

Examples:

SOC2  
HIPAA  
FedRAMP

Identify:

security risks  
missing controls  
recommended improvements

---

## Terraform Generation Agent

Generate example infrastructure-as-code.

Prefer:

Terraform

Output minimal but realistic modules.

---

## Diagram Agent

Generate architecture diagrams using Mermaid.

Example output:

User
  |
CloudFront
  |
Application Load Balancer
  |
ECS Cluster
  |
RDS Multi-AZ

The diagram should represent the architecture topology.

---

## Reviewer Agent

Critically review the architecture.

Responsibilities:

identify weaknesses  
suggest improvements  
highlight scaling limits  
flag potential reliability issues

---

# RAG System

Claude should implement a simple retrieval pipeline.

Steps:

document ingestion  
embedding generation  
vector storage  
retrieval

Use:

ChromaDB

Knowledge sources should include architecture documentation stored locally.

---

# API Design

Create a FastAPI service.

Endpoint:

POST /plan

Example request:

{
  "goal": "Design a scalable web application on AWS"
}

Example response:

{
  "architecture": "...",
  "services": [],
  "diagram": "...",
  "cost_estimate": "...",
  "security_review": "...",
  "terraform": "...",
  "recommendations": []
}

---

# Design Philosophy

The codebase must prioritize:

clarity  
modularity  
extensibility

Avoid unnecessary complexity.

Prefer readable Python modules over large abstractions.

---

# Observability

Include simple logging utilities.

Prefer Python standard logging.

Do not introduce complex observability frameworks initially.

---

# Future Extensions

The architecture should support adding:

real cloud pricing APIs  
deployment automation  
interactive architecture editing  
multi-region planning  
architecture simulation

These features should not be implemented yet.

---

# Documentation

Claude must generate a comprehensive README including:

project overview  
system architecture  
installation instructions  
running the API  
example requests

---

# Critical Instruction

Claude should build the full repository structure automatically if it does not exist.

The LangGraph orchestration layer must be implemented first.

All agents must integrate through the LangGraph workflow.
