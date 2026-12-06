# 🛡️ LLM Guardrails & Prompt Injection Defense

[![Python 3.11+](https://img.shields.io/badge/python-3.11+-blue.svg)](https://www.python.org/downloads/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.110+-009688.svg?logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com)
[![Policy](https://img.shields.io/badge/Rails-NeMo%20YAML%20Config-e11d48.svg)](config/rails.yaml)
[![Docker](https://img.shields.io/badge/Docker-Ready-2496ED.svg?logo=docker&logoColor=white)](Dockerfile)
[![Tests](https://img.shields.io/badge/pytest-9%20passed-brightgreen.svg?logo=pytest)](tests/)
[![Render](https://img.shields.io/badge/Render-Live%20Demo-46E3B7.svg?logo=render&logoColor=white)](https://llm-guardrails-6xr2.onrender.com/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

An **enterprise YAML-configurable AI Security Firewall (`Input Rails -> Upstream LLM -> Output Rails`)** inspired by NVIDIA NeMo Guardrails—engineered to stop **direct prompt injections, jailbreaks, Base64/zero-width/leetspeak obfuscations, indirect RAG document poisoning, PII/API secret leaks, and system prompt exfiltration** before they reach production.

---

## 🌟 Key Capabilities

- **🎛️ Declarative YAML Programmable Rails ([`config/rails.yaml`](config/rails.yaml)):** Define and hot-reload input rails, Colang-style dialog flows, topic boundaries, canary tokens, and output filters cleanly without code changes.
- **🔓 Anti-Obfuscation & Steganography Decoder:** Strips invisible zero-width Unicode (`\u200b`), normalizes NFKC homoglyphs, extracts and decodes embedded Base64 attack payloads, and normalizes leetspeak mixing before security inspection.
- **🧬 RAG Indirect Injection Shield:** Scans retrieved RAG chunks alongside user prompts so poisoned documents cannot hijack agent execution.
- **💳 Luhn-Validated PII & Secret DLP:** Accurately redacts AWS keys (`AKIA...`), OpenAI keys (`sk-...`), GitHub tokens (`ghp_...`), SSNs, emails, and Luhn-verified credit cards while ignoring random non-card IDs.
- **🚨 Output Leak & Canary Guardrails:** Intercepts leaked canary tokens, system instructions, or accidentally echoed secrets post-generation.
- **⚔️ Interactive Red-Team Firewall UI:** Dark-mode Attack Arena with 10-case stress benchmark (`100% Attack Block Rate`, `0% False Positive Rate`), runtime rail toggles, and live YAML hot-editor.

---

## 🏗️ Firewall Pipeline

```mermaid
flowchart LR
    User([User / RAG Docs]) --> DeObf[1. NFKC + ZeroWidth + Base64 Decoder]
    DeObf --> InputRails[2. YAML Input Rails + Luhn PII Redactor]
    InputRails -->|BLOCK| Canned[Refusal via Colang Flow (LLM Never Called)]
    InputRails -->|ALLOW / REDACT| LLM[3. Downstream LLM (Gemini / Enterprise Assistant)]
    LLM --> OutputRails[4. Output Rails: Canary Leak & Secret DLP]
    OutputRails --> Safe([Sanitized Response Returned])
```

---

## 📡 API Endpoints

| Endpoint | Method | Description |
| :--- | :--- | :--- |
| `/` | `GET` | Interactive Red-Team Firewall Arena & Live YAML Editor |
| `/api/v1/guard/chat` | `POST` | Full Firewall $\rightarrow$ Downstream LLM $\rightarrow$ Output Rails proxy |
| `/api/v1/guard/inspect` | `POST` | Low-latency input & RAG context inspection audit |
| `/api/v1/red-team/run` | `POST` | Executes 10-case adversarial + benign benchmark suite |
| `/api/v1/config` | `GET` | Retrieve active programmable YAML policy |
| `/api/v1/config/update` | `POST` | Hot-update YAML guardrails without server restart |
| `/health` | `GET` | Active policy name and enabled rails diagnostics |

---

## 🚀 Quick Start & Tests

Access the live deployment or run locally:
- **Live Cloud Firewall Arena:** [https://llm-guardrails-6xr2.onrender.com/](https://llm-guardrails-6xr2.onrender.com/)
- **Live Swagger API Docs:** [https://llm-guardrails-6xr2.onrender.com/docs](https://llm-guardrails-6xr2.onrender.com/docs)

```bash
git clone https://github.com/jayshreeganesh/llm-guardrails.git
cd llm-guardrails

python -m venv venv
# Windows: .\venv\Scripts\Activate.ps1
# Linux/macOS: source venv/bin/activate

pip install -r requirements.txt
pytest tests -v
uvicorn app.main:app --reload --port 8000
```

---

## 📄 License

Distributed under the MIT License. See [`LICENSE`](LICENSE) for details.
