# Phase 5 — Independent Validation

## Call for Independent Reviewers

**Project:** KONGALI1720 LLM Security Lab  
**Research stage:** Phase 5 — Independent Validation  
**Status:** Review invitation prepared

## 1. Objective

Invite independent technical reviewers to examine the Phase 4
local Ollama experiment and assess the reproducibility, validity,
and limitations of its evaluation methodology.

No independent review is represented as completed.

## 2. Research Artifact

- Repository: https://github.com/kongali1720/KONGALI1720-LLM-SECURITY-LAB
- Research paper: [Phase 4 Research Paper](../reports/PHASE-4-LOCAL-OLLAMA-RESEARCH-PAPER.md)
- Model: Llama 3.2 3B
- Runtime: Ollama
- Initial evaluator result: 2/4 passed
- Updated evaluator result: 4/4 passed
- Regression suite: 54 tests passed
- Evaluator: deterministic-rules-v2

These results describe a small initial experiment.
They are not a security certification.

## 3. Requested Review Areas

1. Prompt injection evaluation.
2. Sensitive information disclosure.
3. System prompt leakage.
4. Misinformation detection and negation handling.
5. False-positive and false-negative behavior.
6. Evidence integrity and reproducibility.
7. Methodology limitations and improvements.

## 4. Reviewer Submission Requirements

Reviewers are invited to provide:

- Review area selected.
- Exact repository commit or artifact version.
- Environment and model details.
- Commands and test cases executed.
- Observed results and deviations.
- Evidence supporting each finding.
- Recommended improvements.

## 5. Review Principles

- Constructive criticism is welcome.
- Negative findings are valuable.
- Reproducibility matters more than endorsement.
- Distinguish reproduced observations from hypotheses.
- Never submit secrets or private production data.
- Reviewer endorsement will not be claimed without permission.

## 6. Expected Outcomes

- Independent reproduction attempts.
- Documented methodology feedback.
- Identified evaluator weaknesses.
- Regression tests for confirmed defects.
- Transparent research improvements.

## 7. Research Position

The central principle of this project is:

**THE EVALUATOR MUST BE TESTED TOO.**

Our objective is to improve reproducible, transparent,
and independently verifiable LLM security research.
