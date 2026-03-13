"""
LangGraph state definition for the Cloud Architect Copilot pipeline.

State is updated progressively as each agent processes its stage.
"""

from typing import Any, Optional
from typing_extensions import TypedDict


class ArchitectureState(TypedDict):
    """Shared state object threaded through the entire agent pipeline."""

    # Initial user input
    goal: str

    # Requirement agent output — structured extraction of user intent
    requirements: Optional[dict[str, Any]]

    # Planner agent output — list of architecture component tasks
    tasks: Optional[list[str]]

    # Research agent output — relevant knowledge chunks from RAG
    research: Optional[str]

    # Architecture agent output — full architecture design
    architecture: Optional[dict[str, Any]]

    # Cost estimation agent output
    cost_estimate: Optional[dict[str, Any]]

    # Security & compliance agent output
    security_review: Optional[dict[str, Any]]

    # Terraform generation agent output
    terraform: Optional[str]

    # Diagram agent output — Mermaid diagram string
    diagram: Optional[str]

    # Reviewer agent output — list of review notes and recommendations
    review_notes: Optional[list[str]]

    # Final assembled response
    final_output: Optional[dict[str, Any]]
