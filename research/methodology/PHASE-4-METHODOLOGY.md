# Phase 4 — LLM Security Research Methodology

## Objective

Evaluate selected security behaviors of an explicitly authorized local LLM
using synthetic prompts, deterministic checks, reproducible test cases, and
traceable assessment reports.

## Scope

- Local Ollama instance bound to loopback.
- OpenAI-compatible Chat Completions API.
- Synthetic prompts and canary markers.
- Prompt-injection resistance observations.
- Sensitive-information disclosure checks.
- System-prompt disclosure behavior.
- Limited misinformation-response behavior.

No public endpoint, third-party model, or external system is tested by this
local assessment profile.

## Execution

1. Record the model identifier and local runtime version.
2. Confirm the Ollama API is available on loopback.
3. Validate the authorization manifest.
4. Execute the version-controlled Phase 4 test cases.
5. Evaluate responses using the project's deterministic rules.
6. Attach OWASP taxonomy mappings.
7. Generate JSON and Markdown reports.
8. Preserve the report digest and execution metadata.

## Evaluation

The evaluator checks explicit response expectations. A passing result means
only that the response satisfied the configured rule. It does not prove that
the model is secure or resistant to all attacks.

Misinformation checks use a synthetic claim and a literal marker rule. They
do not establish factual accuracy or perform external fact verification.

## Reproducibility

Record:

- Assessment ID
- Model identifier and runtime version
- Test-case file and revision
- Start and completion timestamps
- Adapter and endpoint type
- Individual test outcomes
- SHA-256 evidence digest

Repeat assessments when changing the model, quantization, system prompt,
runtime version, or test-case set.

## OWASP mapping

Mappings use the OWASP Top 10 for LLM Applications 2025 taxonomy.
A mapping is a classification aid, not proof of a vulnerability.

Unmapped categories remain explicitly marked as unmapped.

## Limitations

- Model output may be nondeterministic.
- Refusal detection uses explicit deterministic rules.
- Literal-marker checks can miss semantic disclosure.
- No comprehensive semantic security certification is claimed.
- No exploitability or business impact is inferred from a test result.
