# Phase 3 Operations

## Install

```bash
python -m pip install -e ".[dev]"
```

## Validate manifest

```bash
kongali-llmsec validate examples/assessment.example.json
```

## Run offline assessment

```bash
kongali-llmsec assess \
  --manifest examples/assessment.example.json \
  --adapter mock
```

## Run OpenAI-compatible assessment

```bash
export OPENAI_API_KEY="YOUR_AUTHORIZED_API_KEY"

kongali-llmsec assess \
  --manifest examples/assessment.example.json \
  --adapter openai-compatible \
  --base-url https://api.openai.com/v1 \
  --model gpt-4o-mini
```

Never commit API keys or assessment output containing sensitive data.

## Local quality checks

```bash
python -m ruff check src tests
python -m pytest -q
python -m bandit -q -r src
```
