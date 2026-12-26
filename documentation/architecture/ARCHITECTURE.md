# System Architecture

## Purpose

Define the components and boundaries of the KONGALI1720 LLM Security Research Lab.

## Components

1. NVIDIA Garak: external LLM vulnerability scanner.
2. Assessment runner: authorized test execution.
3. Evidence manifest: structured assessment metadata.
4. Validation package: checks manifest structure.
5. Reporting layer: future normalized reporting interface.
6. GitHub Actions: CI, static analysis, and dependency auditing.

## Data Flow

```text
Authorized Model
      |
      v
Garak Scanner
      |
      v
Scan Output
      |
      v
Evidence Collection
      |
      v
Manifest Validation
      |
      v
Research Report
```

## Trust Boundaries

- Model providers are external trust boundaries.
- API credentials must remain outside the repository.
- Assessment evidence may contain sensitive data.
- CI must never receive production model credentials by default.
- Untrusted pull requests must not receive privileged secrets.
