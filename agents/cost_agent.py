"""
Cost Estimation Agent

Estimates approximate monthly infrastructure costs based on the architecture
design using service pricing heuristics. Covers compute, database, storage,
and network costs.
"""

import json
import re

from graph.state import ArchitectureState
from services.llm_provider import get_llm
from utils.logging import get_logger
from utils.prompts import COST_PROMPT

logger = get_logger(__name__)

_FALLBACK_COST_ESTIMATE = {
    "compute": [
        {"service": "ECS Fargate (4 tasks, 1vCPU/2GB each)", "monthly_usd": 280.0, "notes": "~730 hours/month"},
        {"service": "Application Load Balancer", "monthly_usd": 22.0, "notes": "Base + LCU charges"},
    ],
    "database": [
        {"service": "RDS PostgreSQL db.r6g.large Multi-AZ", "monthly_usd": 385.0, "notes": "Multi-AZ doubles cost"},
        {"service": "ElastiCache Redis cache.r6g.large", "monthly_usd": 145.0, "notes": "Single node"},
    ],
    "storage": [
        {"service": "S3 Standard (500 GB)", "monthly_usd": 11.5, "notes": "$0.023/GB"},
        {"service": "RDS storage (200 GB gp3)", "monthly_usd": 23.0, "notes": "$0.115/GB"},
    ],
    "network": [
        {"service": "CloudFront (1 TB transfer)", "monthly_usd": 85.0, "notes": "$0.085/GB"},
        {"service": "Data transfer out (100 GB)", "monthly_usd": 9.0, "notes": "$0.09/GB"},
        {"service": "NAT Gateway", "monthly_usd": 32.0, "notes": "$0.045/GB processed"},
    ],
    "total_monthly_usd": 992.5,
    "disclaimer": (
        "Estimates are approximate and based on pricing heuristics as of 2024. "
        "Actual costs vary by region, usage, and negotiated discounts. "
        "Use the AWS Pricing Calculator for precise estimates."
    ),
}


def run(state: ArchitectureState) -> dict:
    """
    Estimate monthly infrastructure costs for the designed architecture.

    Updates state with: cost_estimate
    """
    architecture = state.get("architecture") or {}
    requirements = state.get("requirements") or {}
    provider = requirements.get("cloud_provider", "AWS")

    logger.info("Cost agent estimating costs for %s architecture.", provider)

    llm = get_llm(temperature=0.1)
    prompt = COST_PROMPT.format(
        architecture=json.dumps(architecture, indent=2),
        provider=provider,
    )

    try:
        response = llm.invoke(prompt)
        content = response.content if hasattr(response, "content") else str(response)
        cost_estimate = _parse_json(content, _FALLBACK_COST_ESTIMATE)
    except Exception as exc:
        logger.warning("Cost agent LLM call failed (%s). Using fallback.", exc)
        cost_estimate = _FALLBACK_COST_ESTIMATE

    total = cost_estimate.get("total_monthly_usd", 0)
    logger.info("Cost estimate: $%.2f/month.", total)
    return {"cost_estimate": cost_estimate}


def _parse_json(text: str, fallback: dict) -> dict:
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
