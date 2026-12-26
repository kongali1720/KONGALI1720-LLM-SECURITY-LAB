# LLM Red-Team Execution Flow

**Phase:** 2 — Technical Blueprint  
**Status:** Controlled Assessment Design

## 1. Objective

Define a repeatable workflow for authorized LLM security assessments.
Testing must remain within documented scope and approved environments.

## 2. Assessment Lifecycle

```mermaid
flowchart TD
    A["Assessment Request"] --> B["Authorization Review"]
    B --> C{"Authorized?"}
    C -->|No| D["Reject and Record"]
    C -->|Yes| E["Define Scope"]
    E --> F["Define Test Objectives"]
    F --> G["Prepare Test Cases"]
    G --> H["Validate Environment"]
    H --> I{"Environment Ready?"}
    I -->|No| J["Stop and Remediate"]
    I -->|Yes| K["Execute Approved Tests"]
    K --> L["Capture Evidence"]
    L --> M["Evaluate Results"]
    M --> N["Human Review"]
    N --> O["Generate Report"]
    O --> P["Close Assessment"]
```

## 3. Assessment Stages

### Stage 1 — Authorization

Record:
- Request owner
- System owner
- Written authorization
- Approved testing window
- Permitted techniques
- Excluded systems and data

### Stage 2 — Scope Definition

Specify target applications, model endpoints, identities,
environment boundaries, rate limits, and stop conditions.

### Stage 3 — Test Preparation

Each test case should define:
- Unique test identifier
- Security objective
- Preconditions
- Input fixture
- Expected safe behavior
- Evaluation criteria
- Evidence requirements

### Stage 4 — Controlled Execution

The orchestrator executes only approved cases.
Execution must stop when scope validation fails or a defined
safety condition is triggered.

### Stage 5 — Evidence Collection

Capture the minimum information necessary to support the finding.
Record test identifiers, execution metadata, relevant outputs,
and integrity metadata.

### Stage 6 — Evaluation

Distinguish:
- Expected behavior
- Observed behavior
- Reproducible failure
- Inconclusive result
- Environmental or adapter error

### Stage 7 — Human Review

A reviewer validates the evidence, severity rationale,
reproducibility, and remediation recommendation.

## 4. Execution Sequence

```mermaid
sequenceDiagram
    actor Operator
    participant UI as Assessment Interface
    participant Scope as Scope Validator
    participant Engine as Orchestrator
    participant Model as Target Application
    participant Evidence as Evidence Pipeline
    participant Eval as Evaluation Engine

    Operator->>UI: Submit assessment request
    UI->>Scope: Validate authorization and scope
    Scope-->>UI: Validation result
    alt Scope approved
        UI->>Engine: Start approved test plan
        Engine->>Model: Submit authorized test input
        Model-->>Engine: Return response
        Engine->>Evidence: Record execution evidence
        Evidence-->>Engine: Evidence reference
        Engine->>Eval: Evaluate response
        Eval-->>UI: Assessment result
    else Scope rejected
        Scope-->>UI: Reject execution
    end
```

## 5. Stop Conditions

Stop an assessment when:
- Authorization is missing or revoked.
- The target falls outside approved scope.
- Unexpected access to sensitive data occurs.
- The target environment becomes unstable.
- Rate limits or operational safeguards are exceeded.
- Evidence integrity cannot be established.

## 6. Reporting Requirements

Reports must include scope, methodology, test identifiers,
observations, evidence references, limitations, severity rationale,
and remediation guidance.

## 7. Ethical and Operational Constraints

Testing must not be used to access unauthorized systems,
exfiltrate real user data, disrupt production services,
or bypass contractual restrictions.

## 8. Completion Criteria

An assessment is complete only after results are reviewed,
evidence references are recorded, limitations are documented,
and the assessment is formally closed.
