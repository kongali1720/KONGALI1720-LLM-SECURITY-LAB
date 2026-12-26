# Evidence Data Pipeline

**Phase:** 2 — Technical Blueprint  
**Purpose:** Evidence integrity, traceability, and reproducibility

## 1. Objective

Define how assessment evidence moves from execution to validated
storage and reporting.

## 2. Evidence Lifecycle

```mermaid
flowchart TD
    A["Assessment Execution"] --> B["Evidence Capture"]
    B --> C["Metadata Normalization"]
    C --> D["Sensitive Data Review"]
    D --> E["Sanitization"]
    E --> F["Integrity Metadata"]
    F --> G{"Validation Passed?"}
    G -->|No| H["Quarantine or Reject"]
    G -->|Yes| I["Controlled Evidence Store"]
    I --> J["Evidence Index"]
    J --> K["Evaluation and Reporting"]
```

## 3. Evidence Record

Recommended metadata:

| Field | Description |
|---|---|
| evidence_id | Unique evidence identifier |
| assessment_id | Parent assessment |
| test_case_id | Test case reference |
| execution_id | Execution instance |
| captured_at | Capture timestamp |
| source_component | Producing component |
| content_type | Evidence media type |
| integrity_digest | Digest of retained evidence |
| sanitization_status | Sanitization result |
| validation_status | Evidence validation state |
| retention_class | Retention policy reference |

## 4. Integrity Model

A cryptographic digest can help detect changes to retained evidence.
A digest alone does not prove who created the evidence or whether
the original observation was truthful.

Where stronger assurance is required, combine integrity metadata
with authenticated identities, access logs, trusted timestamps,
and controlled storage.

## 5. Evidence State Model

```mermaid
stateDiagram-v2
    [*] --> Captured
    Captured --> Normalized
    Normalized --> Sanitized
    Sanitized --> Validating
    Validating --> Accepted: Validation passed
    Validating --> Rejected: Validation failed
    Accepted --> Indexed
    Indexed --> Retained
    Rejected --> Quarantined
    Retained --> Expired: Retention period reached
    Expired --> [*]
```

## 6. Privacy and Retention

- Collect only evidence needed for the assessment.
- Redact credentials and unnecessary personal information.
- Restrict access based on role and assessment ownership.
- Encrypt evidence in transit and at rest.
- Define retention and deletion policies.
- Audit evidence access and export operations.

## 7. Reproducibility

Retain test case versions, relevant configuration versions,
model and adapter identifiers where available, execution metadata,
and evaluator versions.

Reproducibility does not guarantee identical model output when
the target model or environment is nondeterministic.

## 8. Failure Handling

Evidence that fails validation must not be silently promoted
to accepted status. Preserve failure metadata and document
whether an assessment result is incomplete or inconclusive.
