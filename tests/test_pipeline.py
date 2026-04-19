"""
Basic integration tests for the Cloud Architect Copilot pipeline.

These tests exercise the full graph with no API key (stub LLM)
to verify the pipeline runs end-to-end without errors.
"""

import os
import pytest

# Ensure tests are deterministic and never depend on local/cloud model runtimes.
os.environ["LLM_PROVIDER"] = "stub"
os.environ["EMBEDDING_PROVIDER"] = "stub"
os.environ.pop("ANTHROPIC_API_KEY", None)
os.environ.pop("OPENAI_API_KEY", None)


def test_graph_imports():
    """The graph module must import without errors."""
    from graph.architecture_graph import architecture_graph  # noqa: F401


def test_pipeline_runs_end_to_end():
    """The full pipeline must complete and return a final_output dict."""
    from graph.architecture_graph import architecture_graph

    initial_state = {
        "goal": "Design a simple web application on AWS",
        "requirements": None,
        "tasks": None,
        "research": None,
        "architecture": None,
        "cost_estimate": None,
        "security_review": None,
        "terraform": None,
        "diagram": None,
        "review_notes": None,
        "final_output": None,
    }

    result = architecture_graph.invoke(initial_state)

    assert result is not None
    assert "final_output" in result
    output = result["final_output"]
    assert isinstance(output, dict)
    assert "architecture" in output
    assert "services" in output
    assert "diagram" in output
    assert "cost_estimate" in output
    assert "security_review" in output
    assert "terraform" in output
    assert "recommendations" in output


def test_final_output_types():
    """final_output fields must have correct types."""
    from graph.architecture_graph import architecture_graph

    result = architecture_graph.invoke({
        "goal": "Design a high-availability database cluster on GCP",
        "requirements": None,
        "tasks": None,
        "research": None,
        "architecture": None,
        "cost_estimate": None,
        "security_review": None,
        "terraform": None,
        "diagram": None,
        "review_notes": None,
        "final_output": None,
    })

    output = result["final_output"]
    assert isinstance(output["architecture"], str)
    assert isinstance(output["services"], list)
    assert isinstance(output["diagram"], str)
    assert isinstance(output["cost_estimate"], str)
    assert isinstance(output["security_review"], str)
    assert isinstance(output["terraform"], str)
    assert isinstance(output["recommendations"], list)
