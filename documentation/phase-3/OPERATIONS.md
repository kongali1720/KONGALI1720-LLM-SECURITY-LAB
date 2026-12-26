# Phase 3 Operations

## Requirements

- Python 3.12 or newer.
- An isolated test environment.
- Explicit authorization for every model or endpoint assessed.

## Install development environment

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -e ".[dev]"
```

## Validate manifest

```bash
kongali-llmsec validate examples/assessment.example.json
```

The validator applies the packaged Draft 2020-12 JSON Schema, including
nested object requirements and date-time format validation.

## Run offline assessment

```bash
kongali-llmsec assess \
  --manifest examples/assessment.example.json \
  --adapter mock
```

## Run OpenAI-compatible assessment

Set an API key only in your local environment. Do not commit credentials.

```bash
export OPENAI_API_KEY="YOUR_AUTHORIZED_API_KEY"

kongali-llmsec assess \
  --manifest examples/assessment.example.json \
  --adapter openai-compatible \
  --base-url https://api.openai.com/v1 \
  --model gpt-4o-mini
```

Only assess endpoints and models that you own or are explicitly authorized
to test. Protect confidential information and redact sensitive evidence.

## Local quality and distribution checks

```bash
python -m ruff check src tests
python -m pytest -q
python -m bandit -q -r src
python -m build
python -m twine check dist/*
python -m pip_audit
```

The deterministic evaluator is not a comprehensive semantic model-security
certification. Garak result ingestion is not currently claimed.
