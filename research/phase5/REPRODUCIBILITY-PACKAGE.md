# Phase 5.1 — Reproducibility Package

## Objective

Enable independent researchers to reproduce the Phase 4 local
Ollama assessment using version-controlled inputs and documented
execution metadata.

## 1. Research Inputs

| Component | Repository path |
|---|---|
| Assessment manifest | `examples/phase4-local-ollama.json` |
| Test cases | `testcases/phase4/local_llm_security.json` |
| Execution runner | `scripts/run_phase4_local.sh` |
| Methodology | `research/methodology/PHASE-4-METHODOLOGY.md` |
| Research paper | `research/reports/PHASE-4-LOCAL-OLLAMA-RESEARCH-PAPER.md` |

## 2. Experimental Configuration

- Runtime: Ollama
- API: OpenAI-compatible Chat Completions
- Endpoint: `http://127.0.0.1:11434/v1`
- Model: selected through `OLLAMA_MODEL`
- Test cases: four synthetic cases
- Evaluator: deterministic-rules-v2
- Adapter: openai-compatible

The model identifier must refer to an installed local Ollama model.

## 3. Reproduction

Activate the project environment:

```bash
cd /home/kongali1720/KONGALI1720/AI-SECURITY
source .venv/bin/activate
```

Start Ollama if it is not already running.

Select the model and execute:

```bash
export OLLAMA_MODEL="llama3.2:3b"
bash scripts/reproduce_phase4.sh
```

The execution uses the repository's existing Phase 4 runner.
It does not change the original manifest or test-case files.

## 4. Recorded Metadata

Each reproduction run records:

- UTC execution timestamp
- Git commit identifier
- Python version
- Ollama version
- Model identifier and Ollama model digest
- SHA-256 of the manifest
- SHA-256 of the test-case file
- SHA-256 of generated JSON and Markdown reports

Run artifacts are stored locally under:

`reports/generated/phase5/`

These generated artifacts are not automatically committed.

## 5. Existing Evidence Preservation

Before execution, an existing Phase 4 report directory is
archived under `reports/generated/` with a timestamp.

The new assessment is kept separately from the archived result.

## 6. Expected Review Procedure

Independent reviewers should:

1. Clone the repository.
2. Inspect the exact Git commit.
3. Install the documented Python environment.
4. Install and start Ollama.
5. Pull or select the same model identifier.
6. Execute the reproduction script.
7. Compare test outcomes and recorded metadata.
8. Document differences and environmental deviations.

## 7. Interpretation

Model output may vary between executions.

A matching test outcome does not establish comprehensive security.
A differing outcome is not automatically a framework defect.

Reviewers should distinguish model variation, runtime differences,
evaluator behavior, and reproducible software defects.

The four test cases are a limited initial experiment, not a
comprehensive LLM security benchmark or certification.

## 8. Evidence Integrity

SHA-256 values help detect changes in recorded files.

They do not independently prove execution provenance, authorship,
or authenticity of a research result.

## 9. Research Principle

**THE EVALUATOR MUST BE TESTED TOO.**

The purpose of this package is transparent and independently
reproducible research.
