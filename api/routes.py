"""
FastAPI routes for Cloud Architect Copilot.

POST /plan — accepts a user goal and runs the full LangGraph pipeline.
"""

from fastapi import APIRouter, HTTPException
from fastapi.responses import JSONResponse

from graph.architecture_graph import architecture_graph
from schemas.architecture_plan import ArchitecturePlanResponse
from schemas.request import PlanRequest
from utils.logging import get_logger

logger = get_logger(__name__)

router = APIRouter()


@router.post("/plan", response_model=ArchitecturePlanResponse, summary="Generate an architecture plan")
async def plan(request: PlanRequest) -> ArchitecturePlanResponse:
    """
    Run the full multi-agent architecture pipeline for the given goal.

    The pipeline executes:
    1. Requirement analysis
    2. Architecture planning
    3. Knowledge retrieval (RAG)
    4. Architecture design
    5. Cost estimation
    6. Security & compliance review
    7. Terraform generation
    8. Diagram generation
    9. Architecture review
    10. Final assembly
    """
    logger.info("Received /plan request: %s", request.goal[:100])

    initial_state = {
        "goal": request.goal,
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

    try:
        final_state = architecture_graph.invoke(initial_state)
    except Exception as exc:
        logger.error("Pipeline error: %s", exc, exc_info=True)
        raise HTTPException(status_code=500, detail=f"Pipeline error: {exc}")

    output = final_state.get("final_output")
    if not output:
        raise HTTPException(status_code=500, detail="Pipeline completed but produced no output.")

    logger.info("Pipeline complete for goal: %s", request.goal[:60])
    return ArchitecturePlanResponse(**output)


@router.get("/health", summary="Health check")
async def health():
    """Simple health check endpoint."""
    return {"status": "ok"}
