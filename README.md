# CodeBench-Arena 🏟️

> A real-world coding benchmark arena for modern LLMs & coding agents.

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)

## Why another benchmark?

Existing coding benchmarks (HumanEval / MBPP) are disconnected from real-world software engineering. This project focuses on:

- ✅ Real PR-level multi-file refactoring tasks
- ✅ Long-context code comprehension (>50k token repositories)
- ✅ Agent autonomous debugging & tool-use capabilities
- ✅ Chinese-native documentation, comments & commit message quality

## Supported Models

| Model | Status | Notes |
|-------|--------|-------|
| Claude Sonnet 4.5 | ✅ Ready | Primary daily driver |
| Claude Opus 4 | ✅ Ready | Complex reasoning tasks |
| GPT-5 | ✅ Ready | General coding |
| DeepSeek V3.1 | ✅ Ready | Cost-effective alternative |
| **Xiaomi MiMo V2.5** | 🚧 Q2 2026 | Awaiting API access |
| Qwen3-Coder | 🚧 Planned | Chinese coding tasks |
| Gemini 2.5 Pro | 🚧 Planned | Multimodal coding |

## Quick Start

```bash
# Clone and setup
git clone https://github.com/hkudata/CodeBench-Arena.git
cd CodeBench-Arena
pip install -r requirements.txt

# Run baseline benchmark on Claude
python scripts/run_benchmark.py --model claude-sonnet-4-5 --suite humaneval-plus

# Evaluate a custom task
python scripts/run_benchmark.py --model claude-opus-4 --task benchmarks/real-world-tasks/flask-refactor
```

## Architecture

```
CodeBench-Arena/
├── adapters/           # Model API wrappers
│   ├── base.py
│   ├── claude_adapter.py
│   ├── gpt_adapter.py
│   ├── deepseek_adapter.py
│   └── mimo_adapter.py      # TODO: Xiaomi MiMo
├── benchmarks/
│   ├── humaneval-plus/      # Extended HumanEval
│   ├── real-world-tasks/    # Production-like tasks
│   └── agent-tasks/         # Multi-step agent challenges
├── scripts/
│   └── run_benchmark.py
├── reports/
│   └── 2026-05-initial-report.md
└── docs/
    └── methodology.md
```

## Benchmark Methodology

We evaluate models across 5 dimensions:

1. **Functional Correctness** - Passes hidden tests
2. **Code Quality** - Style, type safety, edge case handling
3. **Context Utilization** - Effective use of long context (up to 200k tokens)
4. **Agentic Capability** - Multi-step planning, tool use, self-correction
5. **Documentation Quality** - Chinese/English bilingual docstring quality

See [docs/methodology.md](docs/methodology.md) for full details.

## Roadmap

- [x] Phase 1: Adapter framework & HumanEval+ baseline (May 2026)
- [ ] Phase 2: Integrate Xiaomi MiMo & publish comparison report (June 2026)
- [ ] Phase 3: Agent-level tasks with MCP tool-use (July 2026)
- [ ] Phase 4: Chinese-native coding tasks dataset (August 2026)

## Daily Usage

As a Claude Max ($100/month) subscriber with weekly usage consistently at 90%+, this benchmark is built from real-world pain points encountered in daily development. Every task represents an actual scenario where model choice directly impacts engineering velocity.

## Author

**Benjamin** - Data Science researcher background, full-stack developer, heavy Claude Code / Cursor user. Currently exploring multi-agent orchestration for DevOps automation.

📧 hkudata@gmail.com

## License

MIT License - see [LICENSE](LICENSE) for details.

## Acknowledgments

- HumanEval+ extended dataset from EvalPlus
- Anthropic for Claude API access
- OpenRouter for unified model gateway
