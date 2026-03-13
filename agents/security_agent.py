"""
Security & Compliance Agent

Evaluates the architecture against security best practices and compliance
frameworks (SOC2, HIPAA, FedRAMP). Identifies risks, missing controls,
and recommended improvements.
"""

import json
import re

from graph.state import ArchitectureState
from services.llm_provider import get_llm
from utils.logging import get_logger
from utils.prompts import SECURITY_PROMPT

logger = get_logger(__name__)

_FALLBACK_SECURITY_REVIEW = {
    "security_risks": [
        "No explicit mention of secrets management (e.g. AWS Secrets Manager or HashiCorp Vault)",
        "Container image vulnerability scanning not specified",
        "Database credentials rotation policy not defined",
    ],
    "missing_controls": [
        "AWS Config rules for continuous compliance monitoring",
        "AWS CloudTrail audit logging across all regions",
        "VPC Flow Logs for network traffic analysis",
        "GuardDuty threat detection",
        "AWS Shield for DDoS protection",
    ],
    "recommendations": [
        "Enable AWS Secrets Manager for credential management",
        "Implement ECR image scanning and enforce only-signed-images policy",
        "Enable CloudTrail, Config, and GuardDuty in all regions",
        "Apply WAF rules for OWASP Top 10 protection",
        "Implement least-privilege IAM policies with regular access reviews",
        "Encrypt all data at rest using KMS customer-managed keys",
        "Enable VPC Flow Logs and export to S3/CloudWatch for analysis",
    ],
    "compliance_status": {
        "SOC2": "partial",
        "HIPAA": "not met",
        "FedRAMP": "not met",
    },
}


def run(state: ArchitectureState) -> dict:
    """
    Evaluate the architecture for security risks and compliance gaps.

    Updates state with: security_review
    """
    architecture = state.get("architecture") or {}
    requirements = state.get("requirements") or {}
    compliance = requirements.get("compliance_requirements", ["none"])

    logger.info("Security agent evaluating compliance: %s", compliance)

    llm = get_llm(temperature=0.1)
    prompt = SECURITY_PROMPT.format(
        architecture=json.dumps(architecture, indent=2),
        compliance=json.dumps(compliance),
    )

    try:
        response = llm.invoke(prompt)
        content = response.content if hasattr(response, "content") else str(response)
        security_review = _parse_json(content, _FALLBACK_SECURITY_REVIEW)
    except Exception as exc:
        logger.warning("Security agent LLM call failed (%s). Using fallback.", exc)
        security_review = _FALLBACK_SECURITY_REVIEW

    risk_count = len(security_review.get("security_risks", []))
    logger.info("Security review identified %d risks.", risk_count)
    return {"security_review": security_review}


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
