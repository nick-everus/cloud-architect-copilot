"""
LLM provider factory.

Reads LLM_PROVIDER, ANTHROPIC_API_KEY, and OPENAI_API_KEY from the environment
and returns the appropriate LangChain chat model.

Defaults to Anthropic if both providers are configured.
"""

import os
from typing import Union

from langchain_core.language_models.chat_models import BaseChatModel


def get_llm(temperature: float = 0.2) -> BaseChatModel:
    """
    Return a configured LangChain chat model based on environment variables.

    Priority:
    1. LLM_PROVIDER env var ("anthropic" or "openai")
    2. Falls back to whichever API key is present
    3. Falls back to a stub if neither key is set

    Args:
        temperature: Sampling temperature for the model.

    Returns:
        A LangChain BaseChatModel instance.
    """
    provider = os.getenv("LLM_PROVIDER", "").lower()
    anthropic_key = os.getenv("ANTHROPIC_API_KEY", "")
    openai_key = os.getenv("OPENAI_API_KEY", "")

    # Explicit provider selection
    if provider == "anthropic" or (not provider and anthropic_key):
        return _make_anthropic(temperature)

    if provider == "openai" or (not provider and openai_key):
        return _make_openai(temperature)

    # No keys configured — return a stub that returns placeholder text
    return _StubLLM()


def _make_anthropic(temperature: float) -> BaseChatModel:
    from langchain_anthropic import ChatAnthropic

    return ChatAnthropic(
        model=os.getenv("ANTHROPIC_MODEL", "claude-sonnet-4-6"),
        temperature=temperature,
        max_tokens=4096,
    )


def _make_openai(temperature: float) -> BaseChatModel:
    from langchain_openai import ChatOpenAI

    return ChatOpenAI(
        model=os.getenv("OPENAI_MODEL", "gpt-4o"),
        temperature=temperature,
    )


class _StubLLM(BaseChatModel):
    """
    Placeholder LLM used when no API keys are configured.

    Returns a canned response so the pipeline runs end-to-end without any
    external API access. Replace by setting ANTHROPIC_API_KEY or OPENAI_API_KEY.
    """

    @property
    def _llm_type(self) -> str:
        return "stub"

    def _generate(self, messages, stop=None, run_manager=None, **kwargs):
        from langchain_core.messages import AIMessage
        from langchain_core.outputs import ChatGeneration, ChatResult

        content = (
            '{"note": "No LLM configured. Set ANTHROPIC_API_KEY or OPENAI_API_KEY in .env"}'
        )
        return ChatResult(generations=[ChatGeneration(message=AIMessage(content=content))])

    async def _agenerate(self, messages, stop=None, run_manager=None, **kwargs):
        return self._generate(messages, stop=stop, run_manager=run_manager, **kwargs)
