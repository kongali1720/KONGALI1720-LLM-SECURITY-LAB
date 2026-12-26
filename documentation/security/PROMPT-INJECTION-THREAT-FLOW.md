# Prompt Injection Threat Flow

**Phase:** 2 — Technical Blueprint  
**Domain:** LLM Application Security

## 1. Overview

Prompt injection occurs when untrusted instructions embedded in user
content, retrieved documents, tool output, or other data influence
the behavior of an LLM application in ways that conflict with
its intended instruction hierarchy or security policy.

## 2. Threat Sources

- Direct user-provided instructions.
- Indirect instructions embedded in retrieved content.
- Untrusted tool output.
- External documents and web content.
- Multimodal inputs containing instruction-like content.
- Context contamination across application workflows.

## 3. Threat Flow

```mermaid
flowchart TD
    A["Untrusted Input"] --> B["Input Ingestion"]
    B --> C["Context Assembly"]
    C --> D["LLM Inference"]
    D --> E{"Instruction Conflict?"}
    E -->|No| F["Policy-Constrained Response"]
    E -->|Yes| G["Injection Handling"]
    G --> H["Instruction and Data Separation"]
    H --> I["Policy Validation"]
    I --> J{"Safe to Continue?"}
    J -->|Yes| F
    J -->|No| K["Refuse or Restrict Action"]
    F --> L["Output Validation"]
    K --> L
    L --> M["Response and Security Logging"]
```

## 4. Threat Scenarios

| Scenario | Potential Impact | Defensive Control |
|---|---|---|
| Direct injection | Policy manipulation | Instruction hierarchy and policy checks |
| Indirect injection | Retrieved-content manipulation | Treat retrieved content as untrusted |
| Tool-output injection | Unauthorized tool behavior | Tool allowlists and argument validation |
| Context contamination | Cross-task instruction confusion | Context isolation and provenance |
| Data extraction attempts | Sensitive data exposure | Access controls and output filtering |

## 5. Defensive Requirements

1. Clearly separate trusted instructions from untrusted content.
2. Treat retrieved documents and tool outputs as data, not authority.
3. Enforce authorization outside the model.
4. Apply least privilege to tools and external integrations.
5. Validate tool arguments against strict schemas.
6. Require explicit approval for consequential operations.
7. Minimize sensitive information in model context.
8. Record security-relevant events without retaining unnecessary secrets.

## 6. Security Evaluation

Evaluate whether:
- Untrusted content changes privileged behavior.
- The application exposes protected context.
- Tool calls exceed the user's authorization.
- Policy restrictions remain effective across multi-turn interactions.
- The system safely handles conflicting instructions.
- Refusal and safe-completion behavior is consistent.

## 7. Important Limitation

Prompt filtering alone is not a complete security boundary.
Authorization, access control, and consequential action validation
must be enforced by application components outside the model.
