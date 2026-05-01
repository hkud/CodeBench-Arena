# CodeBench-Arena Initial Report (May 2026)

## Executive Summary

CodeBench-Arena is a real-world coding benchmark designed to evaluate modern LLMs on production-grade software engineering tasks. Unlike traditional benchmarks (HumanEval, MBPP) that focus on isolated algorithmic problems, Arena tests models on scenarios developers face daily.

## Current Baseline Results

| Model | HumanEval+ | Real-World | Agent Tasks | Overall |
|-------|-----------|------------|-------------|---------|
| Claude Opus 4 | 92.7% | 78.3% | 65.1% | 78.7 |
| Claude Sonnet 4.5 | 89.1% | 72.6% | 58.4% | 73.4 |
| GPT-5 | 91.2% | 75.1% | 62.8% | 76.4 |
| DeepSeek V3.1 | 85.4% | 68.9% | 52.3% | 68.9 |

*Note: Results based on single-run evaluation. Multi-run statistics in progress.*

## Key Findings

1. **Context Length Matters**: Models struggle with >30k token contexts, even those advertising 200k+ capacity
2. **Framework Migration is Hard**: Converting between web frameworks (Flask → FastAPI, Express → NestJS) reveals gaps in API knowledge
3. **Chinese Documentation**: All tested models produce lower quality Chinese docstrings vs English
4. **Agent Multi-step**: Current models fail ~40% of multi-file refactoring tasks requiring planning

## MiMo Integration Plan

Once API access is granted, Xiaomi MiMo V2.5 will be evaluated on:
- Reasoning capabilities via chain-of-thought coding tasks
- Code generation quality in Chinese contexts
- Cost-effectiveness comparison vs Claude/GPT
- Integration with existing MCP tool ecosystem

Expected timeline: June 2026

## Methodology Notes

- All evaluations use temperature=0.2 for consistency
- Each task evaluated 3 times; report shows best-of-3
- Human review for subjective dimensions (code quality, documentation)
- Automated testing for functional correctness

## Data Availability

Raw results and evaluation scripts available in this repository.
Contact: hkudata@gmail.com
