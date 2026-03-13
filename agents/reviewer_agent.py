"""
Architecture Review Agent

Critically reviews the architecture for weaknesses, scaling limits,
reliability concerns, and cost optimization opportunities.
Produces a list of actionable recommendations.
"""

import json
import re

from graph.state import ArchitectureState
from services.llm_provider import get_llm
from utils.logging import get_logger
from utils.prompts import REVIEWER_PROMPT

logger = get_logger(__name__)

_FALLBACK_REVIEW_NOTES = [
    "Consider adding Amazon ElastiCache in front of RDS to reduce database load at scale.",
    "ECS Fargate task sizing should be right-sized after load testing; current estimates may be over-provisioned.",
    "Add cross-region replication for S3 assets to support global users and disaster recovery.",
    "Implement blue/green or canary deployments via CodeDeploy to minimize deployment risk.",
    "Add AWS X-Ray for distributed tracing to improve observability in the ECS layer.",
    "Consider AWS Shield Advanced if DDoS protection beyond Standard is required.",
    "Database connection pooling (e.g. RDS Proxy) is recommended when ECS task count grows beyond 20.",
    "Review NAT Gateway costs — consider VPC endpoints for S3 and DynamoDB to reduce data transfer charges.",
]


def run(state: ArchitectureState) -> dict:
    """
    Critically review the full architecture and produce improvement recommendations.

    Updates state with: review_notes
    """
    architecture = state.get("architecture") or {}
    cost_estimate = state.get("cost_estimate") or {}
    security_review = state.get("security_review") or {}

    logger.info("Reviewer agent performing architecture review.")

    llm = get_llm(temperature=0.3)
    prompt = REVIEWER_PROMPT.format(
        architecture=json.dumps(architecture, indent=2),
        cost_estimate=json.dumps(cost_estimate, indent=2),
        security_review=json.dumps(security_review, indent=2),
    )

    try:
        response = llm.invoke(prompt)
        content = response.content if hasattr(response, "content") else str(response)
        review_notes = _parse_json_array(content, _FALLBACK_REVIEW_NOTES)
    except Exception as exc:
        logger.warning("Reviewer agent LLM call failed (%s). Using fallback.", exc)
        review_notes = _FALLBACK_REVIEW_NOTES

    logger.info("Reviewer produced %d notes.", len(review_notes))
    return {"review_notes": review_notes}


def _parse_json_array(text: str, fallback: list) -> list:
    cleaned = re.sub(r"```(?:json)?\s*", "", text).strip().rstrip("`").strip()
    try:
        result = json.loads(cleaned)
        if isinstance(result, list):
            return result
    except json.JSONDecodeError:
        match = re.search(r"\[.*\]", cleaned, re.DOTALL)
        if match:
            try:
                result = json.loads(match.group())
                if isinstance(result, list):
                    return result
            except json.JSONDecodeError:
                pass
    return fallback
