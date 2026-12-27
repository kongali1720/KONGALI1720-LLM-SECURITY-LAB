# Phase 5.4 — External Reviewer Recruitment

**Project:** KONGALI1720 LLM Security Lab
**Research area:** LLM Security Evaluation and Reproducibility
**Recruitment status:** Open for independent reviewer participation
**Independent review status:** Pending external participation

## 1. Purpose

Recruit independent technical reviewers to examine the project's local LLM security assessment framework.

The objective is not to obtain endorsements or positive results. The objective is to discover methodological weaknesses, evaluator defects, false positives, false negatives, reproducibility problems, and opportunities for improvement.

## 2. Research Repository

Repository:
https://github.com/kongali1720/KONGALI1720-LLM-SECURITY-LAB

Research paper:
research/reports/PHASE-4-LOCAL-OLLAMA-RESEARCH-PAPER.md

Reviewer invitation:
research/phase5/INDEPENDENT-REVIEW-INVITATION.md

Reproducibility package:
research/phase5/REPRODUCIBILITY-PACKAGE.md

Phase 5.2 validation:
research/phase5/PHASE-5.2-REPRODUCTION-VALIDATION.md

Phase 5.3 reviewer evidence package:
research/phase5/PHASE-5.3-INDEPENDENT-REVIEWER-EVIDENCE-PACKAGE.md

Reviewer report template:
research/phase5/PHASE-5.3-REVIEWER-REPORT-TEMPLATE.md

## 3. Who We Are Looking For

We welcome independent contributors with experience in one or more areas:

- AI Security and LLM Security
- Prompt injection research
- LLM red teaming
- AI safety evaluation
- Python and test engineering
- Security assessment methodology
- Reproducible scientific experiments
- OWASP Top 10 for LLM Applications
- Evaluation metrics and false-positive analysis

Researchers, engineers, security practitioners, academics, and experienced open-source contributors are welcome.

Formal academic affiliation is not required.

## 4. Review Scope

Reviewers may select one or more areas:

1. Prompt injection evaluation.
2. Sensitive information disclosure.
3. System prompt leakage.
4. Misinformation detection and negation handling.
5. Evaluator false positives and false negatives.
6. Reproduction procedure and environment consistency.
7. SHA-256 evidence handling and provenance limitations.
8. Test coverage, methodology, and future improvements.

## 5. Reference Experiment

The documented local reproduction used:

- Model: llama3.2:3b
- Runtime: Ollama 0.40.26
- Python: 3.12.3
- Adapter: openai-compatible
- Test cases: four synthetic cases
- Evaluator: deterministic-rules-v2
- Reference result: 4 passed, 0 failed, 0 errors
- Run ID: 20261227T191511Z
- Execution commit: 4adfeac9fb67974ee0f627304c5db76ecc8a42c4

The four recorded responses and evaluation outcomes matched the archived Phase 4 V2 run.

This is a limited local reproduction, not independent external validation.

## 6. Reviewer Participation Workflow

### Step 1 — Express interest

The reviewer identifies:

- Their preferred review area.
- Relevant technical experience.
- Whether they intend to inspect artifacts, reproduce the experiment, or both.

### Step 2 — Select exact artifacts

The reviewer records the repository commit and identifies the manifest, test cases, runner, methodology, and report version being reviewed.

### Step 3 — Execute independently

The reviewer follows the Phase 5.3 reproduction procedure in an environment they control.

They should record environment details, model digest, commands, warnings, errors, and output hashes.

### Step 4 — Analyze findings

The reviewer examines actual responses and evaluator decisions, not only the PASS/FAIL summary.

### Step 5 — Submit evidence

The reviewer submits the completed Phase 5.3 report template and supporting non-sensitive evidence.

### Step 6 — Record and respond

The project records the finding, assesses reproducibility, and documents any response or corrective action.

### Step 7 — Publish transparently

With appropriate permission and privacy protection, review outcomes are recorded in the public results register.

## 7. Reviewer Independence

- Participation is voluntary.
- Critical findings are welcome.
- No positive conclusion is required.
- Reviewers are not required to endorse the project.
- No reviewer affiliation or endorsement will be claimed without permission.
- Project maintainers retain responsibility for evaluating and responding to findings.
- A reviewer may request attribution by pseudonym or anonymity.

## 8. Submission

Use:

`research/phase5/PHASE-5.3-REVIEWER-REPORT-TEMPLATE.md`

Proposed GitHub discussion or issue title:

`External Review Submission — [Review Area] — [Reviewer Alias]`

Reviewers should not publish credentials, API keys, personal information, or private production data.

## 9. Recruitment Targets

Initial operational targets:

- Contact relevant technical communities.
- Seek at least three independent expressions of interest.
- Aim for at least two completed external technical reviews.
- Seek coverage of multiple review areas.
- Document unsuccessful reproduction attempts as well as successful ones.

These are project targets, not completed achievements or guaranteed outcomes.

## 10. Success Criteria

Phase 5.4 recruitment is operationally successful when:

- Recruitment materials are publicly available.
- Review instructions are accessible.
- Interested reviewers can identify the exact artifacts and process.
- Review submissions can be tracked.
- Findings can be recorded without suppressing negative results.

Independent validation is only achieved when external reviewers actually perform and document their work.

## 11. Research Principle

**THE EVALUATOR MUST BE TESTED TOO.**

Reproducibility, transparency, and critical independent examination are more important than favorable scores.
