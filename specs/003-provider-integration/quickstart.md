# Quickstart: Testing Multi-Provider Support

This guide explains how to validate the multi-provider integration.

## Prerequisites
Ensure your `.env` contains both Qwen and Gemini credentials:
```env
QWEN_API_KEY=sk-...
QWEN_MODEL_NAME1=qwen-plus

GEMINI_API_KEY=sk-...
GEMINI_MODEL_NAME=gemini-3.1-flash-lite
```

## 1. Run Provider Connectivity Tests
To verify that the system correctly reads your configured provider and successfully connects to its API, run:
```bash
source .venv/bin/activate
pytest src/test_provider.py -v
```

## 2. Switch Providers Seamlessly
1. Open your `.env` file.
2. Add or update the `USE_PROVIDER` variable:
   ```env
   USE_PROVIDER=gemini
   ```
3. Run the benchmark to see the agents working flawlessly on Gemini:
   ```bash
   python src/benchmark/benchmark.py --data data/conversations.json
   ```
4. Change `USE_PROVIDER=qwen` in `.env` and rerun the benchmark to see the system switch back seamlessly.
