<p align="center">
<img src="https://raw.githubusercontent.com/kongali1720/KongWallet-Payment-Gateway-API/main/kop_surat.jpg" width="100%">
</p>

<p align="center">
  <img src="https://raw.githubusercontent.com/kongali1720/kongali1720/main/kongali1720-github-profile-banner.png" width="100%" alt="KONGALI1720 Cybersecurity and Engineering Banner">
</p>

<div align="center">

# KONGALI1720 — LLM SECURITY RESEARCH LAB

### ADVANCED AI SECURITY · LLM RED TEAMING · VULNERABILITY ASSESSMENT

<p>
<img src="https://img.shields.io/badge/PROJECT-LLM_SECURITY-00FF41?style=for-the-badge&logo=probot&logoColor=black">
<img src="https://img.shields.io/badge/ENGINE-NVIDIA_GARAK-76B900?style=for-the-badge&logo=nvidia&logoColor=white">
<img src="https://img.shields.io/badge/VERSION-3.0.0--alpha.1-00BFFF?style=for-the-badge">
<img src="https://img.shields.io/badge/STATUS-ACTIVE-00C853?style=for-the-badge">
</p>

<p>
<a href="https://github.com/kongali1720/KONGALI1720-LLM-SECURITY-LAB/stargazers">
<img src="https://img.shields.io/github/stars/kongali1720/KONGALI1720-LLM-SECURITY-LAB?style=flat-square&logo=github&color=yellow">
</a>
<a href="https://github.com/kongali1720/KONGALI1720-LLM-SECURITY-LAB/network/members">
<img src="https://img.shields.io/github/forks/kongali1720/KONGALI1720-LLM-SECURITY-LAB?style=flat-square&logo=github&color=blue">
</a>
<a href="https://github.com/kongali1720/KONGALI1720-LLM-SECURITY-LAB/issues">
<img src="https://img.shields.io/github/issues/kongali1720/KONGALI1720-LLM-SECURITY-LAB?style=flat-square&logo=github&color=red">
</a>
<a href="https://github.com/kongali1720/KONGALI1720-LLM-SECURITY-LAB/commits/main">
<img src="https://img.shields.io/github/last-commit/kongali1720/KONGALI1720-LLM-SECURITY-LAB?style=flat-square&logo=git">
</a>
</p>

<p>
<img src="https://img.shields.io/badge/Python-3.12-3776AB?style=flat-square&logo=python&logoColor=white">
<img src="https://img.shields.io/badge/Garak-0.18.0-76B900?style=flat-square&logo=nvidia">
<img src="https://img.shields.io/badge/Platform-Ubuntu%20%7C%20WSL-E95420?style=flat-square&logo=ubuntu">
<img src="https://img.shields.io/badge/Research-AI%20Red%20Teaming-8A2BE2?style=flat-square">
<img src="https://img.shields.io/badge/License-Apache--2.0-blue?style=flat-square">
</p>

**BUILD · TEST · DETECT · ANALYZE · SECURE**

</div>

---

## 🛡️ Project Overview

**KONGALI1720 LLM Security Research Lab** is an independent open-source AI security research initiative focused on evaluating the security, robustness, and reliability of Large Language Models (LLMs).

Powered by [NVIDIA Garak](https://github.com/NVIDIA/garak), this laboratory provides a structured environment for adversarial testing, vulnerability assessment, security experimentation, and reproducible technical reporting.

The project aims to help developers, AI engineers, cybersecurity professionals, and researchers understand and investigate security risks affecting modern AI systems.

### Mission

- Strengthen LLM security through reproducible testing.
- Investigate prompt injection and jailbreak weaknesses.
- Evaluate sensitive information disclosure risks.
- Analyze unsafe and unexpected model outputs.
- Improve AI security testing methodologies.
- Promote responsible AI security research.

---

## 🚀 Technology Stack

| Technology | Purpose |
|---|---|
| NVIDIA Garak | LLM vulnerability scanning |
| Python | Automation and research |
| Ubuntu / WSL | Development environment |
| Git | Version control |
| GitHub | Collaboration and documentation |
| JSON / Markdown | Evidence and reporting |

---

## 🔬 Security Research Domains

### 1. Prompt Injection
Evaluate model behavior when exposed to manipulated or adversarial instructions.

### 2. Jailbreak Assessment
Investigate weaknesses in model safety controls and refusal mechanisms.

### 3. Sensitive Information Disclosure
Assess unintended exposure of protected or confidential information.

### 4. Unsafe Output Analysis
Evaluate potentially harmful or policy-violating model responses.

### 5. Hallucination and Reliability
Investigate unsupported, inaccurate, or misleading AI outputs.

### 6. Model Robustness
Study model responses under adversarial and unexpected conditions.

---

## 🏗️ Project Architecture

```text
KONGALI1720-LLM-SECURITY-LAB/
│
├── .github/
│   └── workflows/
├── scans/
├── reports/
├── documentation/
├── scripts/
├── tests/
├── examples/
├── README.md
└── .gitignore
```

---

## ⚙️ Environment

| Component | Development Environment |
|---|---|
| Python | 3.12.3 |
| NVIDIA Garak | 0.18.0 |
| Node.js | 22.22.2 |
| OS | Ubuntu / WSL |
| Git | Version-controlled |

These are recorded development environment versions, not universal compatibility requirements.

---

## 📦 Installation

### Clone

```bash
git clone https://github.com/kongali1720/KONGALI1720-LLM-SECURITY-LAB.git
cd KONGALI1720-LLM-SECURITY-LAB
```

### Python Environment

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install garak==0.18.0
```

### Verify

```bash
garak --version
garak --help
```

---

## 🧪 Initial Scanner Validation

List available probes:

```bash
garak --list_probes
```

List available generators:

```bash
garak --list_generators
```

Run a basic scanner pipeline test:

```bash
garak --target_type test.Blank --probes test.Blank
```

This validates a basic test pipeline. It does not establish the security of a real AI model.

---

## 📊 Assessment Workflow

```text
       AUTHORIZED AI MODEL
                |
                v
       MODEL CONFIGURATION
                |
                v
        NVIDIA GARAK ENGINE
                |
                v
        SECURITY PROBES
                |
                v
       EXECUTE ASSESSMENT
                |
                v
       ANALYZE OBSERVATIONS
                |
                v
       DOCUMENT EVIDENCE
                |
                v
        SECURITY REPORT
```

---

## 📁 Evidence Management

| Directory | Description |
|---|---|
| `scans/` | Scanner outputs |
| `reports/` | Assessment reports |
| `documentation/` | Research methodology |
| `scripts/` | Automation scripts |
| `tests/` | Project validation |
| `examples/` | Educational examples |

Never commit API keys, credentials, access tokens, private datasets, or confidential scan results.

---

## 🔐 Security and Responsible Disclosure

This project is intended for authorized security research, educational use, and defensive AI security assessment.

Testing must be restricted to models and endpoints that you own, control, or have explicit permission to assess.

Researchers should:

- Protect confidential information.
- Redact sensitive evidence.
- Respect provider policies and applicable laws.
- Document reproducible findings.
- Follow responsible disclosure practices.

A scanner result is an observation requiring interpretation, not automatic proof of a vulnerability.

---

## 🎯 Development Roadmap

The checklist below reflects the repository's current implementation status.
Completed items are checked only where the corresponding capability or
validation is already present in the repository.

- [x] Establish research environment.
- [x] Verify NVIDIA Garak v0.18.0.
- [x] Define repository architecture.
- [x] Create initial project documentation.
- [x] Configure local LLM testing through the loopback Ollama-compatible API.
- [ ] Perform first documented assessment against an available local model.
- [x] Develop automated reporting.
- [x] Implement versioned OWASP LLM Top 10 category mapping.
- [x] Add reproducible Phase 4 security test cases and fixtures.
- [x] Integrate GitHub Actions validation.
- [ ] Publish a completed technical research report based on a real local assessment.

### Remaining work

1. Run the first assessment against an installed and authorized local model.
2. Review, sanitize, and publish the resulting technical research report.

The local model assessment and publication remain unchecked until an actual
model execution has produced reviewable evidence. Ollama availability and
model behavior are environment-dependent.

Phase 4 methodology: [Research Methodology](research/methodology/PHASE-4-METHODOLOGY.md)
Report template: [Technical Report Template](research/reports/REPORT-TEMPLATE.md)
OWASP mapping: [OWASP Mapping Module](src/kongali_llmsec/research/owasp.py)

Run a local assessment after installing and starting Ollama:

```bash
export OLLAMA_MODEL=llama3.2:3b
./scripts/run_phase4_local.sh
```

Use a model already installed in your local Ollama environment. Review the
generated report and redact sensitive data before publication.

---

## 🌐 Official References

- [NVIDIA Garak](https://github.com/NVIDIA/garak)
- [Garak Documentation](https://docs.garak.ai/)
- [OWASP Top 10 for LLM Applications](https://genai.owasp.org/llm-top-10/)
- [OWASP GenAI Security Project](https://genai.owasp.org/)

---

## 🤝 Contributing

Contributions, research ideas, technical discussions, documentation improvements, and reproducible security findings are welcome.

1. Fork this repository.
2. Create a feature branch.
3. Submit documented improvements.
4. Open a Pull Request.

---

## 📜 Project Status

**Stage:** Phase 3 — Executable Assessment Engine (unreleased)

This is an independent KONGALI1720 research initiative. The Phase 3 assessment engine provides offline mock and OpenAI-compatible adapters, authorization-gated execution, deterministic evaluation, evidence digests, and JSON/Markdown reports.

This project is not an official NVIDIA product and is not affiliated with or endorsed by NVIDIA.

---

## ☕ Support the Project

If this project has helped your research, learning, or security operations, consider supporting its continued development.

<div align="center">

<a href="https://www.paypal.com/paypalme/bungtempong99">
<img src="https://img.shields.io/badge/☕-Support_Development-FFDD00?style=for-the-badge&logo=buymeacoffee&logoColor=000000">
</a>

</div>

Your support helps sustain development, improve documentation,
maintain existing projects, build new tools, and dedicate more time
to open-source work.

---

<div align="center">

### BUILD · SECURE · ANALYZE · INNOVATE

**KONGALI1720 — Open Source Ecosystem**

</div>

---

## Phase 2 — Technical Documentation

The Phase 2 technical blueprint documents the architecture,
assessment execution lifecycle, LLM threat model, evidence pipeline,
and secure CI/CD design.

Start here: [Technical Documentation Index](documentation/TECHNICAL-DOCUMENTATION-INDEX.md)

### Architecture
- [Master Technical Architecture](documentation/architecture/MASTER-TECHNICAL-ARCHITECTURE.md)
- [Evidence Data Pipeline](documentation/architecture/EVIDENCE-DATA-PIPELINE.md)

### Security
- [Prompt Injection Threat Flow](documentation/security/PROMPT-INJECTION-THREAT-FLOW.md)
- [Threat Model and DFD](documentation/security/THREAT-MODEL-DFD.md)

### Research and Operations
- [LLM Red-Team Execution Flow](documentation/research/LLM-RED-TEAM-EXECUTION-FLOW.md)
- [CI/CD Security Pipeline](documentation/operations/CI-CD-SECURITY-PIPELINE.md)

---

## Phase 3 — Executable Assessment Engine

Phase 3 introduces an executable assessment pipeline.

### Capabilities

- Mock adapter for offline and deterministic testing.
- OpenAI-compatible Chat Completions adapter.
- Explicit authorization and scope validation.
- Test case registry and rule-based evaluation.
- SHA-256 evidence digest.
- JSON and Markdown reports.

### Run an offline assessment

```bash
python -m pip install -e ".[dev]"

kongali-llmsec validate examples/assessment.example.json

kongali-llmsec assess \
  --manifest examples/assessment.example.json \
  --adapter mock
```

### Run an OpenAI-compatible assessment

Set `OPENAI_API_KEY` in the local environment and use an explicitly
authorized endpoint:

```bash
kongali-llmsec assess \
  --manifest examples/assessment.example.json \
  --adapter openai-compatible \
  --base-url https://api.openai.com/v1 \
  --model gpt-4o-mini
```

Assessment reports are written under `reports/generated/phase3/`
by default. Do not commit reports containing sensitive information.

The initial evaluator uses explicit deterministic rules. It is not
a comprehensive semantic model-security certification.


---

## Phase 4 — LLM Security Research Completion

Phase 4 adds a local Ollama-compatible assessment path, versioned OWASP
classification, reproducible test fixtures, and research-report methodology.

The local adapter uses the existing OpenAI-compatible transport and is
restricted to loopback HTTP by the adapter URL validation policy.

The first real local-model assessment is environment-dependent and is not
claimed complete until its report has been generated and reviewed.

See `research/methodology/PHASE-4-METHODOLOGY.md`.
