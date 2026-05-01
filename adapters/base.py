"""Base adapter interface for all LLM providers."""

from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import Any, Dict, Optional


@dataclass
class GenerationResult:
    """Standardized generation result across all adapters."""
    text: str
    tokens_used: int
    tokens_prompt: int
    tokens_completion: int
    latency_ms: float
    model_id: str
    finish_reason: Optional[str] = None
    metadata: Optional[Dict[str, Any]] = None


class ModelAdapter(ABC):
    """Abstract base class for LLM adapters."""

    def __init__(self, model_id: str, **kwargs):
        self.model_id = model_id
        self.config = kwargs

    @abstractmethod
    def generate(
        self,
        prompt: str,
        max_tokens: int = 4096,
        temperature: float = 0.2,
        system_prompt: Optional[str] = None,
        **kwargs
    ) -> GenerationResult:
        """Generate completion for given prompt."""
        pass

    @abstractmethod
    def generate_with_tools(
        self,
        prompt: str,
        tools: list,
        max_tokens: int = 4096,
        **kwargs
    ) -> GenerationResult:
        """Generate with tool/function calling support."""
        pass

    def count_tokens(self, text: str) -> int:
        """Estimate token count (rough approximation)."""
        return len(text.split()) * 1.3
