# Threat Model

## Assets

- Model API credentials.
- Assessment evidence.
- Research reports.
- CI workflow permissions.
- Source code and dependencies.

## Threats

| Threat | Mitigation |
|---|---|
| Credential leakage | Secret exclusion and rotation |
| Malicious dependencies | Dependency auditing |
| Unsafe workflow permissions | Least privilege |
| Untrusted pull requests | No privileged secret exposure |
| Sensitive evidence exposure | Sanitization and access control |
| False positive findings | Manual verification |

## Security Principles

- Least privilege.
- Data minimization.
- Reproducible evidence.
- Authorized assessment only.
- Responsible disclosure.

## Limitations

This document is an initial threat model and requires review as the system evolves.
