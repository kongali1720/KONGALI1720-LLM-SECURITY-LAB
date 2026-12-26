# Threat Model and Data Flow Diagram

**Phase:** 2 — Technical Blueprint  
**Method:** Asset, trust-boundary, threat, and control analysis

## 1. Scope

The model covers the assessment operator, orchestration service,
LLM adapter, target application, evidence pipeline, and results store.

## 2. Assets

- Assessment authorization records.
- Test cases and security configurations.
- Adapter credentials and service tokens.
- User and system prompts.
- Model responses and tool outputs.
- Assessment evidence.
- Reports and evaluation results.

## 3. Data Flow Diagram

```mermaid
flowchart LR
    U["Assessment Operator"]
    P["Assessment Portal"]
    V["Scope Validator"]
    O["Orchestrator"]
    A["LLM Adapter"]
    T["Target LLM Application"]
    E["Evidence Pipeline"]
    S["Results Store"]
    R["Report Generator"]

    U -->|"Assessment request"| P
    P -->|"Scope request"| V
    V -->|"Approved scope"| O
    O -->|"Authorized test input"| A
    A <-->|"Model request and response"| T
    O -->|"Execution metadata"| E
    T -->|"Observed output"| E
    E -->|"Validated evidence"| S
    S -->|"Evidence references"| R
    R -->|"Assessment report"| U
```

## 4. STRIDE Threat Analysis

| Category | Example Threat | Suggested Control |
|---|---|---|
| Spoofing | Unauthorized operator identity | Strong authentication |
| Tampering | Evidence modification | Integrity checks and audit logs |
| Repudiation | Denial of assessment activity | Traceable execution records |
| Information Disclosure | Exposure of prompts or secrets | Data minimization and access control |
| Denial of Service | Excessive assessment requests | Rate limits and resource controls |
| Elevation of Privilege | Unauthorized tool execution | Least privilege and server-side authorization |

## 5. Trust Boundaries

1. Operator to assessment portal.
2. Portal to orchestration control plane.
3. Orchestrator to target application.
4. Target application to external tools and data.
5. Evidence pipeline to persistent storage.
6. Reporting interface to assessment consumers.

## 6. Security Assumptions

- Assessment operators are authenticated.
- Authorization is independently validated.
- Target environments are explicitly identified.
- External content is untrusted by default.
- Secrets are managed outside source control.
- Storage access is controlled and audited.

## 7. Residual Risk

No single mitigation eliminates all LLM application risks.
Residual risk must be evaluated against the actual deployment,
model behavior, integrations, data sensitivity, and threat environment.

## 8. Review Cadence

Review this threat model when:
- A new tool integration is introduced.
- Trust boundaries change.
- Sensitive data flows are added.
- Authentication or authorization changes.
- A material security incident occurs.
