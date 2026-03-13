"""
Architecture Diagram Agent

Generates a Mermaid flowchart diagram representing the architecture topology.
The diagram shows components and traffic flow between them.
"""

import json
import re

from graph.state import ArchitectureState
from services.llm_provider import get_llm
from utils.logging import get_logger
from utils.prompts import DIAGRAM_PROMPT

logger = get_logger(__name__)

_FALLBACK_DIAGRAM = """```mermaid
flowchart TD
    User(["👤 User"])
    CF["Amazon CloudFront\n(CDN + WAF)"]
    ALB["Application Load Balancer"]
    ECS["ECS Fargate\n(Application Cluster)"]
    Cache["ElastiCache Redis\n(Session Cache)"]
    RDS[("RDS PostgreSQL\nMulti-AZ")]
    S3["Amazon S3\n(Static Assets)"]
    CW["CloudWatch\n(Monitoring)"]

    User --> CF
    CF --> ALB
    CF --> S3
    ALB --> ECS
    ECS --> Cache
    ECS --> RDS
    ECS --> CW
    RDS --> CW
```"""


def run(state: ArchitectureState) -> dict:
    """
    Generate a Mermaid architecture diagram for the designed system.

    Updates state with: diagram
    """
    architecture = state.get("architecture") or {}

    logger.info("Diagram agent generating Mermaid diagram.")

    llm = get_llm(temperature=0.2)
    prompt = DIAGRAM_PROMPT.format(architecture=json.dumps(architecture, indent=2))

    try:
        response = llm.invoke(prompt)
        content = response.content if hasattr(response, "content") else str(response)
        diagram = _extract_diagram(content)
    except Exception as exc:
        logger.warning("Diagram agent LLM call failed (%s). Using fallback.", exc)
        diagram = _FALLBACK_DIAGRAM

    logger.info("Diagram generated (%d chars).", len(diagram))
    return {"diagram": diagram}


def _extract_diagram(text: str) -> str:
    """Extract the Mermaid diagram block from the response."""
    # Prefer the full fenced block
    match = re.search(r"(```mermaid.*?```)", text, re.DOTALL)
    if match:
        return match.group(1).strip()

    # Accept raw mermaid content without fences
    if "flowchart" in text or "graph" in text:
        return f"```mermaid\n{text.strip()}\n```"

    return _FALLBACK_DIAGRAM
