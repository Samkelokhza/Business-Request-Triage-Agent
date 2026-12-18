# Business Request Triage Agent

## Project Overview

The **Business Request Triage Agent** is a small-scale, production-minded AI agent designed to automate the intake, classification, entity extraction, prioritization, and response drafting for incoming business requests (emails or form submissions). 

Built for insurance and financial services workflows, the agent simulates a single intelligent routing layer that rotates across four core business units:

- **Operations** (policy administration, beneficiary updates, address changes)
- **Finance** (invoices, payments, refunds, billing disputes)
- **Claims** (claim submissions, rejections, status reviews)
- **Underwriting** (new applications, risk assessment, policy terms)

Rather than relying on black-box autonomous loops, this project implements a transparent **hybrid LLM + deterministic rules architecture**. The LLM handles natural language understanding, structured extraction, and response drafting, while a pure-Python rules engine enforces hard guardrails, priority matrices, and human-in-the-loop escalation boundaries (`confidence < 0.70` or `amount > R50,000`). Every decision is persisted to a local SQLite database for auditability and accuracy evaluation.

---

## Key Features

- **Multi-Unit Classification**: Routes requests accurately across Operations, Finance, Claims, and Underwriting with confidence scoring and rationale.
- **Structured Entity Extraction**: Extracts policy numbers, invoice numbers, claim numbers, dates, customer names, and ZAR monetary amounts into validated schemas.
- **Deterministic Priority Matrix**: Computes P1–P4 priority using business-unit base rules plus keyword-driven urgency bumps (e.g., `rejected`, `fraud`, `overdue`).
- **Human-in-the-Loop Escalation**: Automatically flags requests for human review when LLM confidence drops below `0.70` or extracted amounts exceed `R50,000`.
- **Automated Response Drafting**: Generates a recommended next action and a professional South African English draft response for each request.
- **Full Audit Logging**: Persists every input, classification, extracted entity, priority, escalation flag, and raw JSON payload to SQLite.
- **Evaluation Harness**: Measures classification, priority, and escalation accuracy against 20 hand-labelled adversarial test cases.
- **Guardrail Unit Tests**: Runs pure-Python boundary tests with zero LLM calls and zero API cost.

---

## Technology Stack & Frameworks

This project intentionally avoids heavy agent frameworks (such as LangChain, CrewAI, or AutoGen) so that every stage of the agent's control flow is explicit, inspectable, and testable.

### Core Language & Runtime
- **Python 3.10+** — Core programming language and runtime.
- **PowerShell / CLI** — Execution environment and command-line interface.

### AI & LLM Layer
- **OpenAI API (`openai` Python SDK)** — Powers the classification, entity extraction, and decision/drafting prompts.
- **`gpt-4o-mini` (configurable via `TRIAGE_MODEL`)** — Cost-efficient model used with `temperature=0` for deterministic triage.
- **Structured Output (`response_format={"type": "json_object"}`)** — Enforces syntactically valid JSON responses from the LLM.
- **Two-Stage / Multi-Step Prompting** — Separates classification, entity extraction, and response generation to allow per-stage inspection and failure attribution.

### Rules & Validation Layer
- **Pure Python Rule Engine (`agent/rules.py`)** — Implements the priority matrix (`P1–P4`) and escalation thresholds in deterministic code.
- **Pydantic / Dataclass Schema Validation (`agent/schemas.py`)** — Validates LLM JSON output against strict fields (`Classification`, `Entities`, `Decision`) before logging or acting.

### Data & Persistence Layer
- **SQLite (`sqlite3` standard library)** — Embedded relational database logging every triage decision, entity, priority, escalation reason, and raw JSON payload.
- **SQL Schema (`db/schema.sql`)** — Defines the `decisions` table and indexes for fast unit/date querying.

### Evaluation & Testing
- **`unittest` (Python standard library)** — Unit tests for the deterministic guardrails (`0.69` vs `0.70` confidence boundary, `R49,999` vs `R50,001` amount ceiling).
- **Custom Evaluation Harness (`eval/run_eval.py`)** — Evaluates the agent against 20 hand-labelled JSONL samples across three metrics (unit accuracy, priority accuracy, escalation accuracy).

### Development & Environment Tools
- **Environment Variables (`OPENAI_API_KEY`, `TRIAGE_MODEL`)** — Secure credential management; keys are never hardcoded.
- **Git / `.gitignore`** — Version control hygiene excluding `.env`, `triage.db`, and `__pycache__/`.
- **Standard Library HTTP & JSON (`json`, `urllib.request` / `openai` SDK, `time`)** — Retry logic, timeout handling, and JSON parsing.
