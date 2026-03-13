"""Pydantic schemas for cost estimation outputs."""

from pydantic import BaseModel, Field


class ServiceCost(BaseModel):
    service: str
    monthly_usd: float
    notes: str = ""


class CostEstimate(BaseModel):
    """Structured monthly cost estimate for an architecture."""

    compute: list[ServiceCost] = Field(default_factory=list)
    database: list[ServiceCost] = Field(default_factory=list)
    storage: list[ServiceCost] = Field(default_factory=list)
    network: list[ServiceCost] = Field(default_factory=list)
    total_monthly_usd: float = 0.0
    currency: str = "USD"
    disclaimer: str = "Estimates are approximate and based on pricing heuristics."
