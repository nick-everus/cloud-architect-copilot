"""
LangGraph orchestration pipeline for Cloud Architect Copilot.

Defines the StateGraph that chains all agents sequentially:

  requirement → planner → research → architect
    → cost → security → terraform → diagram → reviewer → assemble
"""

import json

from langgraph.graph import END, START, StateGraph

from agents import (
    architect_agent,
    cost_agent,
    diagram_agent,
    planner_agent,
    requirement_agent,
    research_agent,
    reviewer_agent,
    security_agent,
    terraform_agent,
)
from graph.state import ArchitectureState
from utils.logging import get_logger

logger = get_logger(__name__)


# ─── Node wrappers ────────────────────────────────────────────────────────────
# Each wrapper logs entry/exit and delegates to the agent's run() function.

def node_requirement(state: ArchitectureState) -> dict:
    logger.info("=== Node: Requirement Agent ===")
    return requirement_agent.run(state)


def node_planner(state: ArchitectureState) -> dict:
    logger.info("=== Node: Planner Agent ===")
    return planner_agent.run(state)


def node_research(state: ArchitectureState) -> dict:
    logger.info("=== Node: Research Agent ===")
    return research_agent.run(state)


def node_architect(state: ArchitectureState) -> dict:
    logger.info("=== Node: Architecture Agent ===")
    return architect_agent.run(state)


def node_cost(state: ArchitectureState) -> dict:
    logger.info("=== Node: Cost Estimation Agent ===")
    return cost_agent.run(state)


def node_security(state: ArchitectureState) -> dict:
    logger.info("=== Node: Security & Compliance Agent ===")
    return security_agent.run(state)


def node_terraform(state: ArchitectureState) -> dict:
    logger.info("=== Node: Terraform Generation Agent ===")
    return terraform_agent.run(state)


def node_diagram(state: ArchitectureState) -> dict:
    logger.info("=== Node: Diagram Agent ===")
    return diagram_agent.run(state)


def node_reviewer(state: ArchitectureState) -> dict:
    logger.info("=== Node: Reviewer Agent ===")
    return reviewer_agent.run(state)


def node_assemble(state: ArchitectureState) -> dict:
    """
    Assembles all agent outputs into the final_output dict that the API returns.
    """
    logger.info("=== Node: Assembling Final Output ===")

    architecture = state.get("architecture") or {}
    cost_estimate = state.get("cost_estimate") or {}
    security_review = state.get("security_review") or {}

    # Flatten architecture to a readable string
    arch_text = architecture.get("summary", json.dumps(architecture, indent=2))

    # Flatten cost estimate to a readable summary
    total = cost_estimate.get("total_monthly_usd", 0)
    cost_lines = [f"Estimated total: ~${total:.0f}/month"]
    for category in ("compute", "database", "storage", "network"):
        items = cost_estimate.get(category, [])
        for item in items:
            cost_lines.append(f"  [{category}] {item.get('service', '')}: ${item.get('monthly_usd', 0):.0f}/mo")
    if cost_estimate.get("disclaimer"):
        cost_lines.append(f"\nNote: {cost_estimate['disclaimer']}")
    cost_text = "\n".join(cost_lines)

    # Flatten security review to readable text
    sec_lines = []
    for risk in security_review.get("security_risks", []):
        sec_lines.append(f"Risk: {risk}")
    for control in security_review.get("missing_controls", []):
        sec_lines.append(f"Missing: {control}")
    for rec in security_review.get("recommendations", []):
        sec_lines.append(f"Recommendation: {rec}")
    sec_text = "\n".join(sec_lines)

    final_output = {
        "architecture": arch_text,
        "services": architecture.get("services", []),
        "diagram": state.get("diagram") or "",
        "cost_estimate": cost_text,
        "security_review": sec_text,
        "terraform": state.get("terraform") or "",
        "recommendations": state.get("review_notes") or [],
    }

    return {"final_output": final_output}


# ─── Graph Construction ───────────────────────────────────────────────────────

def build_graph() -> StateGraph:
    """Build and compile the LangGraph architecture pipeline."""
    graph = StateGraph(ArchitectureState)

    # Register nodes
    graph.add_node("requirement", node_requirement)
    graph.add_node("planner", node_planner)
    graph.add_node("research", node_research)
    graph.add_node("architect", node_architect)
    graph.add_node("cost", node_cost)
    graph.add_node("security", node_security)
    graph.add_node("terraform", node_terraform)
    graph.add_node("diagram", node_diagram)
    graph.add_node("reviewer", node_reviewer)
    graph.add_node("assemble", node_assemble)

    # Sequential pipeline edges
    graph.add_edge(START, "requirement")
    graph.add_edge("requirement", "planner")
    graph.add_edge("planner", "research")
    graph.add_edge("research", "architect")
    graph.add_edge("architect", "cost")
    graph.add_edge("cost", "security")
    graph.add_edge("security", "terraform")
    graph.add_edge("terraform", "diagram")
    graph.add_edge("diagram", "reviewer")
    graph.add_edge("reviewer", "assemble")
    graph.add_edge("assemble", END)

    return graph.compile()


# Singleton compiled graph — built once at import time
architecture_graph = build_graph()
