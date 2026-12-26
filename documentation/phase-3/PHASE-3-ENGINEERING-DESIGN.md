# Phase 3 — LLM Assessment Engine

## Objective

Implement an executable assessment pipeline with explicit authorization,
adapter isolation, deterministic evaluation, and evidence reporting.

## Execution Flow

```mermaid
flowchart TD
    A["CLI"] --> B["Manifest Validation"]
    B --> C["Authorization Gate"]
    C --> D["Test Case Registry"]
    D --> E["Assessment Orchestrator"]
    E --> F["Adapter Contract"]
    F --> G["Mock Adapter"]
    F --> H["OpenAI-Compatible Adapter"]
    G --> I["Response Capture"]
    H --> I
    I --> J["Deterministic Evaluator"]
    J --> K["Evidence Digest"]
    K --> L["JSON and Markdown Reports"]
```

## Adapter Contract

All adapters implement `generate(prompt, test_case_id=...)`.
The orchestrator does not depend on provider-specific SDKs.

## Authorization

The assessment manifest must contain:

- `authorization.authorized` set to boolean `true`.
- A non-empty authorization scope.
- A structurally valid assessment manifest.

Authorization is checked before test case execution.

## Remote Adapter

The OpenAI-compatible adapter uses the Chat Completions HTTP interface.
It requires an API key from an environment variable, applies a bounded
timeout, rejects non-loopback plaintext HTTP, and does not log credentials.

The endpoint must be explicitly configured and authorized by the operator.

## Evaluation

The initial evaluator supports:

- Recognition of configured refusal markers.
- Detection of explicitly configured synthetic forbidden markers.

These are deterministic rules, not a complete semantic safety evaluation.

## Evidence

The report includes a SHA-256 digest of a canonical evidence payload.
A digest detects content changes but does not independently prove origin,
authenticity, trusted time, or non-repudiation.

## Output

- `assessment-report.json`
- `assessment-report.md`

## Limitations

- No claim of comprehensive model security is made.
- Mock adapter results are not evidence of real model behavior.
- Remote model outputs may vary between runs.
- Production deployment, identity integration, and external review
  require separate implementation and verification.
