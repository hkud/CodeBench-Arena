# CodeBench-Arena Methodology

## Evaluation Dimensions

### 1. Functional Correctness (40%)
- Passes all hidden test cases
- Handles edge cases properly
- No runtime errors on valid inputs

### 2. Code Quality (25%)
- Consistent style (PEP 8 / project conventions)
- Type annotations where appropriate
- Proper error handling
- Clean abstraction boundaries

### 3. Context Utilization (15%)
- Effective use of provided context
- No hallucination of external dependencies
- Proper understanding of large codebases (>50k tokens)

### 4. Agentic Capability (10%)
- Multi-step planning visible in output
- Tool use when beneficial
- Self-correction patterns

### 5. Documentation Quality (10%)
- Clear docstrings
- Bilingual support (Chinese/English)
- Architecture decision records

## Task Categories

### HumanEval-Plus
Extended version of HumanEval with:
- Additional edge cases
- Larger input sizes
- Performance constraints

### Real-World Tasks
Production-like scenarios:
- Framework migration (Flask → FastAPI)
- Database schema evolution
- API versioning
- Dependency updates with breaking changes

### Agent Tasks
Multi-step challenges:
- Debug a failing CI pipeline
- Implement a feature across multiple files
- Refactor with backward compatibility
- Write tests for legacy code

## Scoring

Each task is scored 0-100 based on the dimensions above.
Final benchmark score is the weighted average across all tasks.

## Statistical Rigor

- Minimum 3 runs per model-task pair
- Temperature = 0.2 for reproducibility
- Report mean, std dev, and best-of-3 scores
