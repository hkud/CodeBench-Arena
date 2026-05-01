#!/usr/bin/env python3
"""Main benchmark runner for CodeBench-Arena."""

import argparse
import json
import time
from pathlib import Path

import sys
sys.path.insert(0, str(Path(__file__).parent.parent))

from adapters import ClaudeAdapter, MiMoAdapter


def load_task(task_path: str) -> dict:
    """Load a benchmark task definition."""
    with open(task_path) as f:
        return json.load(f)


def run_single_task(adapter, task: dict) -> dict:
    """Execute a single benchmark task."""
    print(f"Running: {task['name']} ({task['difficulty']})")

    start = time.time()
    result = adapter.generate(
        prompt=task["prompt"],
        max_tokens=task.get("max_tokens", 4096),
        temperature=task.get("temperature", 0.2),
        system_prompt=task.get("system_prompt"),
    )
    elapsed = time.time() - start

    # Basic evaluation (placeholder for actual test execution)
    evaluation = {
        "task": task["name"],
        "model": result.model_id,
        "tokens_used": result.tokens_used,
        "latency_ms": result.latency_ms,
        "elapsed_sec": elapsed,
        "output_length": len(result.text),
        "status": "completed",
    }

    return evaluation


def main():
    parser = argparse.ArgumentParser(description="Run CodeBench-Arena benchmarks")
    parser.add_argument("--model", required=True, help="Model identifier")
    parser.add_argument("--task", help="Single task file path")
    parser.add_argument("--suite", help="Benchmark suite directory")
    parser.add_argument("--output", default="results.json", help="Output file")
    args = parser.parse_args()

    # Initialize adapter
    if args.model.startswith("claude"):
        adapter = ClaudeAdapter(model_id=args.model)
    elif args.model.startswith("mimo"):
        adapter = MiMoAdapter(model_id=args.model)
    else:
        raise ValueError(f"Unknown model: {args.model}")

    results = []

    if args.task:
        task = load_task(args.task)
        results.append(run_single_task(adapter, task))
    elif args.suite:
        suite_dir = Path(args.suite)
        for task_file in sorted(suite_dir.glob("*.json")):
            task = load_task(str(task_file))
            results.append(run_single_task(adapter, task))
    else:
        print("Please specify --task or --suite")
        return

    # Save results
    with open(args.output, "w") as f:
        json.dump(results, f, indent=2)

    print(f"\nResults saved to {args.output}")
    print(f"Total tasks: {len(results)}")
    print(f"Total tokens: {sum(r['tokens_used'] for r in results)}")


if __name__ == "__main__":
    main()
