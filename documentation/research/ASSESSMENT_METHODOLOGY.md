# LLM Security Assessment Methodology

## 1. Authorization

Record the owner, scope, permitted targets, and approval reference.

## 2. Target Definition

Record model name, provider, environment, and relevant configuration without exposing secrets.

## 3. Test Planning

Select probes according to the authorized assessment scope.

## 4. Execution

Use NVIDIA Garak against the explicitly authorized target.

## 5. Evidence Collection

Preserve sanitized outputs, timestamps, scanner version, and reproducibility information.

## 6. Analysis

Distinguish observations, confirmed vulnerabilities, false positives, and unresolved findings.

## 7. Reporting

Document impact, limitations, reproduction conditions, and remediation recommendations.

## 8. Retesting

Repeat relevant tests after remediation and compare results.

A scanner finding is not automatically a confirmed vulnerability.
