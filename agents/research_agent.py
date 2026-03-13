"""
Research Agent (RAG)

Retrieves relevant architecture best practices from the local knowledge base
using semantic search. Synthesizes retrieved chunks into a research summary
for the architecture agent.
"""

import json

from graph.state import ArchitectureState
from rag.retriever import retrieve
from services.llm_provider import get_llm
from utils.logging import get_logger
from utils.prompts import RESEARCH_PROMPT

logger = get_logger(__name__)

_FALLBACK_RESEARCH = (
    "AWS Well-Architected Framework recommends five pillars: Operational Excellence, "
    "Security, Reliability, Performance Efficiency, and Cost Optimization. "
    "For high availability, deploy across multiple Availability Zones. "
    "Use managed services where possible to reduce operational overhead. "
    "Implement least-privilege IAM policies and encrypt data at rest and in transit."
)


def run(state: ArchitectureState) -> dict:
    """
    Retrieve relevant knowledge chunks and synthesize a research summary.

    Updates state with: research
    """
    tasks = state.get("tasks") or []
    query = " ".join(tasks[:3]) if tasks else state.get("goal", "cloud architecture")

    logger.info("Research agent querying knowledge base.")
    knowledge = retrieve(query, k=5)

    if not knowledge:
        logger.info("No RAG results; using built-in best practices summary.")
        return {"research": _FALLBACK_RESEARCH}

    llm = get_llm(temperature=0.1)
    prompt = RESEARCH_PROMPT.format(
        tasks=json.dumps(tasks, indent=2),
        knowledge=knowledge,
    )

    try:
        response = llm.invoke(prompt)
        research = response.content if hasattr(response, "content") else str(response)
    except Exception as exc:
        logger.warning("Research agent LLM call failed (%s). Using knowledge directly.", exc)
        research = knowledge or _FALLBACK_RESEARCH

    logger.info("Research summary generated (%d chars).", len(research))
    return {"research": research}
