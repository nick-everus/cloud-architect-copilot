"""
Simple logging configuration for Cloud Architect Copilot.

Uses Python standard logging. One call to configure() at startup is sufficient.
"""

import logging
import sys


def configure(level: str = "INFO") -> None:
    """Configure root logger with a consistent format."""
    numeric_level = getattr(logging, level.upper(), logging.INFO)
    logging.basicConfig(
        level=numeric_level,
        format="%(asctime)s | %(levelname)-8s | %(name)s | %(message)s",
        datefmt="%Y-%m-%dT%H:%M:%S",
        handlers=[logging.StreamHandler(sys.stdout)],
    )


def get_logger(name: str) -> logging.Logger:
    """Return a named logger. Call configure() before using loggers."""
    return logging.getLogger(name)
