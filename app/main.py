"""
Cloud Architect Copilot — API entry point.

Run with:
    python app/main.py

Or via uvicorn directly:
    uvicorn app.main:app --reload
"""

import sys
import os

# Ensure the project root is on the Python path so all modules resolve correctly
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from dotenv import load_dotenv

load_dotenv()  # Load .env before any module reads env vars

import uvicorn
from fastapi import FastAPI

from api.routes import router
from utils.logging import configure, get_logger

configure(level=os.getenv("LOG_LEVEL", "INFO"))
logger = get_logger(__name__)

app = FastAPI(
    title="Cloud Architect Copilot",
    description=(
        "AI-powered cloud architecture planning system. "
        "Submit a high-level infrastructure goal and receive a full architecture plan "
        "including design, cost estimate, security review, Terraform, and diagrams."
    ),
    version="0.1.0",
)

app.include_router(router)


@app.on_event("startup")
async def startup_event():
    logger.info("Cloud Architect Copilot starting up.")
    logger.info("API docs available at http://localhost:8000/docs")


if __name__ == "__main__":
    uvicorn.run(
        "app.main:app",
        host=os.getenv("HOST", "0.0.0.0"),
        port=int(os.getenv("PORT", 8000)),
        reload=os.getenv("RELOAD", "false").lower() == "true",
        log_level=os.getenv("LOG_LEVEL", "info").lower(),
    )
