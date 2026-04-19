"""
LLM provider factory.

Reads LLM_PROVIDER plus provider-specific environment variables and returns the
appropriate LangChain chat model.

Defaults to a local Ollama model so the project can run without cloud API keys.
"""

import os

from langchain_core.language_models.chat_models import BaseChatModel

DEFAULT_OLLAMA_BASE_URL = "http://localhost:11434"
DEFAULT_OLLAMA_MODEL = "llama3.2:3b"
DEFAULT_OLLAMA_NUM_PREDICT = 4096


def get_llm(temperature: float = 0.2) -> BaseChatModel:
    """
    Return a configured LangChain chat model based on environment variables.

    Priority:
    1. LLM_PROVIDER env var ("ollama", "anthropic", "openai", or "stub")
    2. Defaults to Ollama for local-first development
    3. Falls back to Anthropic or OpenAI when keys are configured
    4. Falls back to a stub if no runtime is available

    Args:
        temperature: Sampling temperature for the model.

    Returns:
        A LangChain BaseChatModel instance.
    """
    provider = os.getenv("LLM_PROVIDER", "").strip().lower()
    anthropic_key = os.getenv("ANTHROPIC_API_KEY", "").strip()
    openai_key = os.getenv("OPENAI_API_KEY", "").strip()

    if provider == "stub":
        return _StubLLM()

    if provider == "ollama":
        return _safe_make(_make_ollama, temperature)

    if provider == "anthropic":
        return _safe_make(_make_anthropic, temperature)

    if provider == "openai":
        return _safe_make(_make_openai, temperature)

    # Local-first default: prefer Ollama, then optional cloud providers.
    for factory in (_make_ollama,):
        llm = _safe_make(factory, temperature, raise_on_error=False)
        if llm is not None:
            return llm

    if anthropic_key:
        llm = _safe_make(_make_anthropic, temperature, raise_on_error=False)
        if llm is not None:
            return llm

    if openai_key:
        llm = _safe_make(_make_openai, temperature, raise_on_error=False)
        if llm is not None:
            return llm

    return _StubLLM()


def _safe_make(factory, temperature: float, raise_on_error: bool = True) -> BaseChatModel | None:
    """Create an LLM instance and gracefully fall back when integrations are missing."""
    try:
        return factory(temperature)
    except Exception:
        if raise_on_error:
            return _StubLLM()
        return None


def _make_ollama(temperature: float) -> BaseChatModel:
    from langchain_ollama import ChatOllama

    return ChatOllama(
        model=os.getenv("OLLAMA_MODEL", DEFAULT_OLLAMA_MODEL),
        base_url=os.getenv("OLLAMA_BASE_URL", DEFAULT_OLLAMA_BASE_URL),
        temperature=temperature,
        num_predict=_get_int_env("OLLAMA_NUM_PREDICT", DEFAULT_OLLAMA_NUM_PREDICT),
    )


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


def _get_int_env(name: str, default: int) -> int:
    value = os.getenv(name, "").strip()
    if not value:
        return default
    try:
        return int(value)
    except ValueError:
        return default


class _StubLLM(BaseChatModel):
    """
    Placeholder LLM used when no runtime is configured.

    Returns a canned response so the pipeline runs end-to-end without any
    external model access. Replace by setting OLLAMA_MODEL, ANTHROPIC_API_KEY,
    or OPENAI_API_KEY in .env.
    """

    @property
    def _llm_type(self) -> str:
        return "stub"

    def _generate(self, messages, stop=None, run_manager=None, **kwargs):
        from langchain_core.messages import AIMessage
        from langchain_core.outputs import ChatGeneration, ChatResult

        content = (
            '{"note": "No LLM configured. Set OLLAMA_MODEL in .env for local use, or add an API key."}'
        )
        return ChatResult(generations=[ChatGeneration(message=AIMessage(content=content))])

    async def _agenerate(self, messages, stop=None, run_manager=None, **kwargs):
        return self._generate(messages, stop=stop, run_manager=run_manager, **kwargs)
