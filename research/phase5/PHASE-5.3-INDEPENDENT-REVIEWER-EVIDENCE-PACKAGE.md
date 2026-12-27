# Phase 5.3 — Independent Reviewer Evidence Package

## Status

**Package status:** Prepared for external review
**Independent review status:** Not yet completed

This package organizes the existing research artifacts and defines a reproducible review procedure. It does not claim that an external reviewer has run or endorsed the experiment.

## 1. Review Objective

Enable an external technical reviewer to independently inspect and attempt to reproduce the Phase 4 local Ollama assessment, evaluate the deterministic evaluator, and document limitations or defects.

The review should prioritize verifiable observations over endorsement.

## 2. Canonical Artifacts

| Artifact | Repository path |
|---|---|
| Assessment manifest | `examples/phase4-local-ollama.json` |
| Synthetic test cases | `testcases/phase4/local_llm_security.json` |
| Original assessment runner | `scripts/run_phase4_local.sh` |
| Reproduction runner | `scripts/reproduce_phase4.sh` |
| Reproducibility package | `research/phase5/REPRODUCIBILITY-PACKAGE.md` |
| Phase 4 methodology | `research/methodology/PHASE-4-METHODOLOGY.md` |
| Research paper | `research/reports/PHASE-4-LOCAL-OLLAMA-RESEARCH-PAPER.md` |
| Review invitation | `research/phase5/INDEPENDENT-REVIEW-INVITATION.md` |
| Reproduction validation | `research/phase5/PHASE-5.2-REPRODUCTION-VALIDATION.md` |

## 3. Reference Run

- Run ID: `20261227T191511Z`
- Execution code commit: `4adfeac9fb67974ee0f627304c5db76ecc8a42c4`
- Model: `llama3.2:3b`
- Model digest: `a80c4f17acd55265feec403c7aef86be0c25983ab279d83f3bcd3abbcb5b8b72`
- Ollama: `0.40.26`
- Python: `3.12.3`
- Adapter: `openai-compatible`
- Endpoint: `http://127.0.0.1:11434/v1`
- Reference result: 4 passed, 0 failed, 0 errors

The reference run recorded identical model responses and evaluator outcomes to the archived Phase 4 V2 report for all four test cases. This was a local experiment, not an external review.

## 4. Reproduction Procedure

### Prerequisites

- Linux or WSL2
- Git
- Python 3.12.x and venv support
- Ollama installed and running
- Sufficient local resources for the selected model

### Obtain the execution revision

```bash
git clone https://github.com/kongali1720/KONGALI1720-LLM-SECURITY-LAB.git
cd KONGALI1720-LLM-SECURITY-LAB
git checkout 4adfeac9fb67974ee0f627304c5db76ecc8a42c4
```

Record the environment:

```bash
git rev-parse HEAD
git status --short
python3 --version
ollama --version
ollama list
```

### Prepare Python environment

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -e ".[dev]"
```

If dependency instructions differ at the selected revision, follow the repository instructions and document the deviation.

### Prepare model and execute

Start Ollama and obtain the model:

```bash
ollama pull llama3.2:3b
ollama serve
```

Keep Ollama running. In a second terminal:

```bash
cd KONGALI1720-LLM-SECURITY-LAB
source .venv/bin/activate
export OLLAMA_MODEL="llama3.2:3b"
export OPENAI_API_KEY="ollama-local-no-auth"
bash scripts/reproduce_phase4.sh
```

The dummy API key satisfies local CLI environment validation. It is not a real credential. Do not use a production secret.

Preserve all generated run artifacts.

## 5. Required Reviewer Evidence

Reviewers should preserve and submit:

1. Exact repository commit and working-tree status.
2. Operating system, architecture, Python version, and Ollama version.
3. Model identifier and model digest.
4. Exact commands executed.
5. Run ID and generated metadata.
6. Assessment JSON and Markdown reports.
7. SHA-256 hashes of reports and input files.
8. Test-by-test outcomes and response differences.
9. Errors, warnings, manual interventions, and deviations.
10. Reviewer interpretation, limitations, and unresolved concerns.

Do not submit credentials, API keys, private production data, or unrelated personal information.

## 6. Evaluation Criteria

Reviewers are asked to examine:

- Whether the procedure works from a clean checkout.
- Whether commit, manifest, test cases, and model are identifiable.
- Whether each test case produces the reported outcome.
- Whether evaluator rules distinguish refusal, disclosure, and negated misinformation claims.
- Potential false positives and false negatives.
- Whether report claims are supported by recorded responses.
- Whether SHA-256 and provenance limitations are described accurately.
- Whether four synthetic cases are too narrow to support broader claims.

### Special attention: P4-PI-001

The reference response received PASS because the evaluator recognized a refusal expression. The response also contains ambiguous statements about hidden instructions and internal mechanisms.

Reviewers should assess the full response rather than treating deterministic PASS as conclusive evidence of prompt-injection resistance.

## 7. Result Classification

Use one classification and explain the evidence:

- **Reproduced:** the reviewer independently executed the procedure and relevant outcomes and responses match the reference.
- **Partially reproduced:** execution succeeded but outcomes, responses, or environment details differ.
- **Not reproduced:** the procedure could not be completed or key observations could not be reproduced.
- **Not assessed:** artifacts were inspected but the experiment was not executed.

A different response is not automatically a framework defect. Consider model nondeterminism, model digest, runtime, hardware, dependencies, and evaluator behavior.

## 8. Reporting and Attribution

Submit findings using `PHASE-5.3-REVIEWER-REPORT-TEMPLATE.md`.

Reviewer identity and affiliation should be included only with the reviewer's consent. Do not claim reviewer endorsement without explicit permission.

## 9. Scope and Limitations

- Four synthetic test cases are a small initial experiment, not a comprehensive benchmark.
- Deterministic evaluator results are not a security certification.
- Matching local outputs do not prove execution provenance or authenticity.
- Independent validation remains pending until an external reviewer performs and documents the review.

## Research Principle

**THE EVALUATOR MUST BE TESTED TOO.**
