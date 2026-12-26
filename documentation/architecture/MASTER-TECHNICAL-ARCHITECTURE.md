# Master Technical Architecture

**Project:** KONGALI1720 LLM Security Lab  
**Document:** Master Technical Architecture  
**Phase:** 2 — Technical Blueprint  
**Status:** Engineering Design

## 1. Purpose

This document defines the logical architecture of the LLM Security Lab.
It describes the boundaries between assessment orchestration, model
interaction, security evaluation, evidence collection, and reporting.

The architecture is intended to support repeatable, controlled, and
auditable LLM security testing.

## 2. Design Principles

- Explicit authorization and defined assessment scope.
- Separation of orchestration, execution, and evaluation.
- Reproducible test cases and versioned configurations.
- Evidence integrity and traceable execution records.
- Data minimization and protection of sensitive inputs.
- Fail-closed handling of invalid or incomplete test configurations.
- Human review for security conclusions with material impact.

## 3. Logical Architecture

```mermaid
flowchart TD
    A["Authorized Security Operator"] --> B["Assessment Interface"]
    B --> C["Scope and Policy Validation"]
    C --> D["Assessment Orchestrator"]
    D --> E["Test Case Registry"]
    D --> F["LLM Adapter Layer"]
    F --> G["Target Model or Application"]
    G --> H["Response Capture"]
    H --> I["Security Evaluation Engine"]
    E --> I
    I --> J["Evidence Pipeline"]
    J --> K["Sanitization and Integrity Checks"]
    K --> L["Results Store"]
    L --> M["Report Generator"]
    M --> N["Security Assessment Report"]
```

## 4. Core Components

| Component | Responsibility |
|---|---|
| Assessment Interface | Operator interaction and assessment initiation |
| Scope Validator | Authorization, scope, and policy checks |
| Orchestrator | Controlled execution of assessment cases |
| Test Case Registry | Versioned test definitions and metadata |
| LLM Adapter | Controlled communication with target systems |
| Response Capture | Collection of model and application responses |
| Evaluation Engine | Deterministic and rule-based assessment |
| Evidence Pipeline | Evidence normalization and integrity |
| Results Store | Structured assessment records |
| Report Generator | Human-readable assessment output |

## 5. Component Boundaries

The adapter layer must not independently expand assessment scope.
The evaluator must distinguish observed behavior from inferred findings.
The reporting layer must preserve references to the underlying evidence.

Secrets, credentials, and unnecessary personal data must not be stored
in ordinary assessment logs.

## 6. Trust Boundaries

```mermaid
flowchart TB
    subgraph TB1["Operator Trust Boundary"]
        A["Operator"]
        B["Assessment Interface"]
    end

    subgraph TB2["Control Plane"]
        C["Scope Validator"]
        D["Orchestrator"]
        E["Test Registry"]
    end

    subgraph TB3["Execution Boundary"]
        F["LLM Adapter"]
        G["Target LLM Application"]
    end

    subgraph TB4["Evidence Boundary"]
        H["Response Capture"]
        I["Evidence Sanitizer"]
        J["Results Store"]
    end

    A --> B
    B --> C
    C --> D
    E --> D
    D --> F
    F <--> G
    G --> H
    H --> I
    I --> J
```

## 7. Security Requirements

1. Every assessment must have a defined scope.
2. Invalid configurations must be rejected before execution.
3. Adapter credentials must be protected and access-controlled.
4. Evidence must carry execution identifiers and timestamps.
5. Sensitive values must be redacted where appropriate.
6. Evaluation results must be reproducible from retained metadata.
7. Report generation must not silently alter original evidence.

## 8. Reliability and Failure Handling

- Timeouts must be explicit and recorded.
- Adapter errors must not be interpreted as model vulnerabilities.
- Partial executions must be marked as incomplete.
- Failed evidence validation must prevent evidence promotion.
- Retries must be bounded and recorded.

## 9. Architecture Decision Records

Material design changes should be documented with:
- Context
- Decision
- Alternatives considered
- Security implications
- Operational consequences

## 10. Scope Limitations

This document describes a logical engineering design. It does not claim
that every component is implemented, deployed, or independently verified.
Implementation status must be established through code, tests, and
deployment evidence.
