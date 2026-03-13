"""Pydantic schemas for architecture plan API responses."""

from typing import Any, Optional
from pydantic import BaseModel, Field


class ArchitecturePlanResponse(BaseModel):
    """Full architecture plan returned by POST /plan."""

    architecture: str = Field(description="Narrative architecture design description")
    services: list[str] = Field(
        default_factory=list, description="List of recommended cloud services"
    )
    diagram: str = Field(description="Mermaid diagram representing the architecture topology")
    cost_estimate: str = Field(description="Approximate monthly cost breakdown")
    security_review: str = Field(description="Security risks, missing controls, and recommendations")
    terraform: str = Field(description="Example Terraform infrastructure-as-code")
    recommendations: list[str] = Field(
        default_factory=list, description="Actionable improvement recommendations"
    )
