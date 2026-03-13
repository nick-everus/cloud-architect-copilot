"""Pydantic schemas for incoming API requests."""

from pydantic import BaseModel, Field


class PlanRequest(BaseModel):
    """Request body for POST /plan."""

    goal: str = Field(
        ...,
        description="High-level infrastructure goal, e.g. 'Design a highly available AWS architecture for 1M users'",
        min_length=10,
    )
