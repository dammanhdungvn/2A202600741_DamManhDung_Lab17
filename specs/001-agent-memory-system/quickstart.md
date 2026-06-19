# Quickstart & Validation Guide

## Prerequisites
- Python >= 3.11
- `uv` installed for package management
- Valid `.env` with `QWEN_API_KEY`, `QWEN_MODEL_NAME1`, `QWEN_BASE_URL`

## Environment Setup
```bash
uv venv
source .venv/bin/activate
uv pip install langchain langgraph langchain-openai python-dotenv tabulate pytest
```

## Running TDD Tests
To validate the TDD constraints (MUST be 100% passing):
```bash
pytest src/test_agents.py -v
```

## Running Benchmarks
To evaluate the agent memory performance matrix:
```bash
python src/benchmark.py
```
Expected Output: A tabular format detailing the 6 required metrics (Agent tokens, Prompt tokens, Recall, Quality, Memory growth, Compactions) for both Baseline and Advanced Agents.
