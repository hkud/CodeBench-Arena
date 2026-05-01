"""Model adapters for CodeBench-Arena."""

from .base import GenerationResult, ModelAdapter
from .claude_adapter import ClaudeAdapter
from .mimo_adapter import MiMoAdapter

__all__ = ["GenerationResult", "ModelAdapter", "ClaudeAdapter", "MiMoAdapter"]
