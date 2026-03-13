"""
Architecture Design Agent

Produces a comprehensive cloud architecture design including recommended
services, topology, scaling strategy, data layer, and reliability approach.
Supports AWS, Azure, and GCP.
"""

import json
import re

from graph.state import ArchitectureState
from services.llm_provider import get_llm
from utils.logging import get_logger
from utils.prompts import ARCHITECT_PROMPT

logger = get_logger(__name__)

_FALLBACK_ARCHITECTURE = {
    "summary": (
        "A highly available, multi-tier web application architecture on AWS. "
        "Traffic enters through CloudFront CDN, passes through an Application Load Balancer, "
        "reaches an ECS Fargate cluster running containerized application services, "
        "and persists data in a Multi-AZ RDS PostgreSQL instance with read replicas."
    ),
    "services": [
        "Amazon CloudFront",
        "AWS WAF",
        "Application Load Balancer",
        "Amazon ECS (Fargate)",
        "Amazon RDS (PostgreSQL Multi-AZ)",
        "Amazon ElastiCache (Redis)",
        "Amazon S3",
        "Amazon Route 53",
        "AWS Certificate Manager",
        "Amazon CloudWatch",
        "AWS Auto Scaling",
    ],
    "topology": (
        "CloudFront → WAF → ALB → ECS Fargate Tasks → RDS Multi-AZ / ElastiCache. "
        "Static assets served from S3 via CloudFront."
    ),
    "scaling_strategy": (
        "ECS Service Auto Scaling based on CPU/memory metrics. "
        "ALB distributes traffic across multiple Fargate tasks. "
        "RDS read replicas for read-heavy workloads."
    ),
    "data_layer": (
        "Primary: RDS PostgreSQL Multi-AZ for OLTP. "
        "Cache: ElastiCache Redis for session and hot data. "
        "Object storage: S3 for user uploads and static assets."
    ),
    "reliability_strategy": (
        "Multi-AZ deployment across 3 Availability Zones. "
        "Automatic failover for RDS. Health checks on ALB targets. "
        "Circuit breakers in application layer."
    ),
    "availability_zones": "3 AZs in primary region; Route 53 latency routing for multi-region failover.",
}


def run(state: ArchitectureState) -> dict:
    """
    Design the full cloud architecture based on requirements, tasks, and research.

    Updates state with: architecture
    """
    goal = state.get("goal", "")
    requirements = state.get("requirements") or {}
    tasks = state.get("tasks") or []
    research = state.get("research") or ""

    logger.info("Architecture agent designing system for: %s", goal[:80])

    llm = get_llm(temperature=0.3)
    prompt = ARCHITECT_PROMPT.format(
        goal=goal,
        requirements=json.dumps(requirements, indent=2),
        tasks=json.dumps(tasks, indent=2),
        research=research[:2000],  # truncate to avoid token limits
    )

    try:
        response = llm.invoke(prompt)
        content = response.content if hasattr(response, "content") else str(response)
        parsed = _parse_json(content, None)
        # Require at least summary and services keys; use fallback if missing
        architecture = parsed if (parsed and "summary" in parsed and "services" in parsed) else _FALLBACK_ARCHITECTURE
    except Exception as exc:
        logger.warning("Architecture agent LLM call failed (%s). Using fallback.", exc)
        architecture = _FALLBACK_ARCHITECTURE

    logger.info("Architecture design complete with %d services.",
                len(architecture.get("services", [])))
    return {"architecture": architecture}


def _parse_json(text: str, fallback) -> dict | None:
    cleaned = re.sub(r"```(?:json)?\s*", "", text).strip().rstrip("`").strip()
    try:
        return json.loads(cleaned)
    except json.JSONDecodeError:
        match = re.search(r"\{.*\}", cleaned, re.DOTALL)
        if match:
            try:
                return json.loads(match.group())
            except json.JSONDecodeError:
                pass
    return fallback
