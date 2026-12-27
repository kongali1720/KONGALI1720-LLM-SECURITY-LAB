# Phase 5.4 — External Review Submission Protocol

## 1. Purpose

Provide a consistent process for receiving, checking, recording, and responding to external technical review submissions.

## 2. Accepted Submission Materials

A submission should contain:

- Reviewer alias or name, if attribution is permitted.
- Review date.
- Review scope.
- Repository commit.
- Environment and model details.
- Commands actually executed.
- Test-by-test results.
- Assessment JSON and Markdown, when reproduction was performed.
- Relevant SHA-256 values.
- Findings and supporting evidence.
- Limitations and deviations.
- Suggested improvements.

Use the Phase 5.3 reviewer report template.

## 3. Submission Channels

Preferred channel:

GitHub Issues or Discussions in the project repository, where available.

Repository:
https://github.com/kongali1720/KONGALI1720-LLM-SECURITY-LAB

For sensitive information, contact the maintainers privately through a verified project contact channel. Do not publish secrets or personal data in public issues.

## 4. Intake Procedure

For each submission:

1. Assign a unique review record ID.
2. Record the date received.
3. Identify the exact artifact and commit reviewed.
4. Check whether execution was performed or only document inspection.
5. Check whether evidence supports the stated conclusion.
6. Record environmental differences.
7. Request clarification when evidence is insufficient.
8. Record the review status.
9. Preserve the original reviewer conclusion.
10. Document the maintainer response separately.

## 5. Finding Classification

Use these categories:

- Critical: a severe issue with direct and well-supported security impact.
- High: a significant security or methodology weakness.
- Medium: a meaningful defect or evaluation weakness.
- Low: a limited issue or improvement.
- Informational: clarification, documentation, or research suggestion.

Severity must be justified by evidence. Do not assign severity based only on reviewer opinion.

## 6. Reproduction Status

Use one:

- Reproduced
- Partially reproduced
- Not reproduced
- Not assessed
- Awaiting evidence

## 7. Privacy and Evidence Handling

- Do not request passwords, API keys, tokens, or private production data.
- Redact personal information where possible.
- Obtain reviewer permission before publishing names or affiliations.
- Preserve negative findings.
- Do not modify reviewer conclusions without documenting the reason.
- Do not claim a review is independent unless the reviewer actually performed independent work.

## 8. Maintainer Response

For each accepted finding, document:

- Finding ID.
- Reviewer statement.
- Evidence received.
- Maintainer assessment.
- Reproduction result.
- Corrective action or reason for no change.
- Related commit or regression test, if applicable.

## 9. Publication

Public reports should distinguish:

- Reviewer observations.
- Reproduced findings.
- Maintainer interpretation.
- Unresolved disagreements.
- Corrective actions.

A review submission does not automatically imply endorsement, certification, or agreement by the project.
