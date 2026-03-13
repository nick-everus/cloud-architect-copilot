"""
Requirement Analysis Agent

Interprets the user's goal and extracts structured requirements including
workload type, traffic expectations, reliability needs, cloud provider
preferences, and compliance requirements.
"""

import json
import re

from graph.state import ArchitectureState
from services.llm_provider import get_llm
from utils.logging import get_logger
from utils.prompts import REQUIREMENT_PROMPT

logger = get_logger(__name__)

_FALLBACK_REQUIREMENTS = {
    "workload_type": "web application",
    "traffic_expectations": "moderate traffic, ~10k requests/day",
    "reliability_requirements": "99.9% uptime",
    "cloud_provider": "AWS",
    "compliance_requirements": ["none"],
    "scale": "medium",
}


def run(state: ArchitectureState) -> dict:
    """
    Extract structured requirements from the user goal.

    Updates state with: requirements
    """
    goal = state["goal"]
    logger.info("Requirement agent processing goal: %s", goal[:100])

    llm = get_llm(temperature=0.1)
    prompt = REQUIREMENT_PROMPT.format(goal=goal)

    try:
        response = llm.invoke(prompt)
        content = response.content if hasattr(response, "content") else str(response)
        requirements = _parse_json(content, _FALLBACK_REQUIREMENTS)
    except Exception as exc:
        logger.warning("Requirement agent LLM call failed (%s). Using fallback.", exc)
        requirements = _FALLBACK_REQUIREMENTS

    logger.info("Requirements extracted: %s", list(requirements.keys()))
    return {"requirements": requirements}


def _parse_json(text: str, fallback: dict) -> dict:
    """Extract the first JSON object from text, falling back to a default."""
    # Strip markdown code fences if present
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
    logger.debug("Could not parse JSON from LLM response; using fallback.")
    return fallback
