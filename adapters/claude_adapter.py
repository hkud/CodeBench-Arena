"""Anthropic Claude adapter - primary daily driver."""

import time
from typing import Optional

from anthropic import Anthropic

from .base import GenerationResult, ModelAdapter


class ClaudeAdapter(ModelAdapter):
    """Adapter for Anthropic Claude models."""

    def __init__(self, model_id: str = "claude-sonnet-4-5", api_key: Optional[str] = None):
        super().__init__(model_id)
        self.client = Anthropic(api_key=api_key)

    def generate(
        self,
        prompt: str,
        max_tokens: int = 4096,
        temperature: float = 0.2,
        system_prompt: Optional[str] = None,
        **kwargs
    ) -> GenerationResult:
        start = time.time()

        messages = [{"role": "user", "content": prompt}]

        response = self.client.messages.create(
            model=self.model_id,
            max_tokens=max_tokens,
            temperature=temperature,
            system=system_prompt or "You are an expert software engineer.",
            messages=messages,
        )

        latency = (time.time() - start) * 1000

        return GenerationResult(
            text=response.content[0].text,
            tokens_used=response.usage.input_tokens + response.usage.output_tokens,
            tokens_prompt=response.usage.input_tokens,
            tokens_completion=response.usage.output_tokens,
            latency_ms=latency,
            model_id=self.model_id,
            finish_reason=response.stop_reason,
        )

    def generate_with_tools(
        self,
        prompt: str,
        tools: list,
        max_tokens: int = 4096,
        **kwargs
    ) -> GenerationResult:
        """Claude supports native tool use via API."""
        start = time.time()

        response = self.client.messages.create(
            model=self.model_id,
            max_tokens=max_tokens,
            tools=tools,
            messages=[{"role": "user", "content": prompt}],
        )

        latency = (time.time() - start) * 1000

        return GenerationResult(
            text=str(response.content),
            tokens_used=response.usage.input_tokens + response.usage.output_tokens,
            tokens_prompt=response.usage.input_tokens,
            tokens_completion=response.usage.output_tokens,
            latency_ms=latency,
            model_id=self.model_id,
            finish_reason=response.stop_reason,
            metadata={"tool_calls": [c for c in response.content if c.type == "tool_use"]},
        )
