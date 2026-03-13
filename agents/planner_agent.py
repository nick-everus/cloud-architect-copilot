"""
Architecture Planning Agent

Breaks the architecture problem into a set of component tasks that subsequent
agents (research, design, cost, security) will address.
"""

import json
import re

from graph.state import ArchitectureState
from services.llm_provider import get_llm
from utils.logging import get_logger
from utils.prompts import PLANNER_PROMPT

logger = get_logger(__name__)

_FALLBACK_TASKS = [
    "Design compute layer (EC2 Auto Scaling / ECS / Lambda)",
    "Design networking (VPC, subnets, route tables, NAT gateway)",
    "Design storage strategy (S3 buckets, EBS volumes)",
    "Design database layer (RDS Multi-AZ, read replicas)",
    "Define security controls (IAM, Security Groups, WAF, KMS)",
    "Set up observability (CloudWatch, alerting, distributed tracing)",
    "Define scaling strategy (auto-scaling policies, load balancers)",
]


def run(state: ArchitectureState) -> dict:
    """
    Decompose the architecture goal into component tasks.

    Updates state with: tasks
    """
    requirements = state.get("requirements") or {}
    logger.info("Planner agent decomposing architecture for provider: %s",
                requirements.get("cloud_provider", "unknown"))

    llm = get_llm(temperature=0.2)
    prompt = PLANNER_PROMPT.format(requirements=json.dumps(requirements, indent=2))

    try:
        response = llm.invoke(prompt)
        content = response.content if hasattr(response, "content") else str(response)
        tasks = _parse_json_array(content, _FALLBACK_TASKS)
    except Exception as exc:
        logger.warning("Planner agent LLM call failed (%s). Using fallback.", exc)
        tasks = _FALLBACK_TASKS

    logger.info("Planner produced %d tasks.", len(tasks))
    return {"tasks": tasks}


def _parse_json_array(text: str, fallback: list) -> list:
    """Extract the first JSON array from text."""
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
