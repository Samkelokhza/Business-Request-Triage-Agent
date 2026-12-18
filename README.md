# Business Request Triage Agent

An AI-assisted request triage system that classifies incoming business requests, extracts relevant information, applies deterministic priority and escalation rules, drafts responses, and records decisions in SQLite for review.

The project simulates a shared triage agent serving four business units: **Operations, Finance, Claims, and Underwriting**. It uses a hybrid architecture: a large language model (LLM) handles language understanding and drafting, while Python rules determine priority and human escalation.

## Project Overview

Businesses receive requests through emails and forms that may be ambiguous, urgent, or contain important identifiers. This command-line application demonstrates a structured workflow for turning unstructured request text into an auditable routing decision.

The agent is designed to:

1. Classify the request into a business department and return a confidence score.
2. Extract relevant identifiers, dates, customer information, and amounts.
3. Apply fixed rules to assign priority (`P1`–`P4`) and identify cases requiring human review.
4. Recommend a next action and draft a response.
5. Store the resulting decision in a local SQLite database.

> **Scope:** This is a prototype for demonstrating AI-assisted routing and auditability, not a production customer-service system. Replies are drafts, not automatically sent messages. Human escalation means the decision is flagged for review; it does not imply integration with a live case-management system.

## Supported Business Units

| Department | Example requests |
| --- | --- |
| **Operations** | Policy administration, beneficiary updates, address changes |
| **Finance** | Invoices, payments, refunds, billing disputes |
| **Claims** | Claim submissions, rejected claims, status reviews |
| **Underwriting** | New applications, risk assessments, policy terms |

## Key Features

- **AI classification:** Routes requests to one of four business units with a confidence score and explanation.
- **Information extraction:** Identifies policy, invoice, and claim numbers; customer names; dates; and amounts in South African rand (ZAR).
- **Rule-based prioritization:** Assigns priority levels `P1`–`P4` using Python logic rather than an LLM-generated priority.
- **Human review flags:** Marks a case for escalation when classification confidence is below `0.70` **or** the extracted amount exceeds `R50,000`.
- **Drafted responses:** Generates a proposed reply and recommended next action for review.
- **SQLite audit trail:** Persists decisions for inspection, reporting, and review.
- **Evaluation workflow:** Includes an evaluation harness for 20 hand-labelled sample requests.
- **Offline guardrail testing:** Tests deterministic business rules without LLM API calls.

These thresholds are demonstration rules, not evidence that the system meets any particular regulatory or operational standard.

## System Architecture

```text
Incoming Request (Email or Form Text)
                 |
                 v
       [1] Classify with LLM
       Department + Confidence + Reason
                 |
                 v
       [2] Extract with LLM
       Identifiers + Dates + Amount + Customer
                 |
                 v
       [3] Python Rules Engine
       Priority (P1-P4) + Human Review Flag
                 |
                 v
       [4] Decide and Draft with LLM
       Recommended Action + Draft Reply
                 |
                 v
       [5] Persist to SQLite
       Auditable Triage Record
                 |
                 v
       Routing Decision + Draft Response
```

### Why a hybrid architecture?

An LLM is useful for interpreting varied natural-language requests and composing readable responses, but business-critical routing constraints should be explicit and testable. This design separates language processing from deterministic priority and escalation decisions, making those rules easier to audit and change.

## Technology Stack

| Component | Technology | Purpose |
| --- | --- | --- |
| Programming language | Python 3.10+ | Main application logic and orchestration |
| LLM integration | OpenAI Python SDK | Model requests and response handling |
| Language model | `gpt-4o-mini` | Classification, extraction, and drafting |
| Structured output | JSON output and schema validation | Machine-readable, validated model responses |
| Prompting | Stage-by-stage prompts | Separates classification, extraction, and drafting |
| Rules engine | Python (`agent/rules.py`) | Deterministic priority and escalation checks |
| Storage | SQLite (`sqlite3`) | Local decision history and audit records |
| Testing | `unittest` | Offline tests of deterministic logic |
| Evaluation | `eval/run_eval.py` | Checks predictions against labelled requests |
| Interface | Command-line interface | Lightweight local operation |

Validation should reject missing, malformed, or out-of-range values, including confidence scores outside `0`–`1`. A machine-readable response alone does not guarantee semantic correctness.

## Priority and Escalation Rules

The Python rules engine assigns a priority from **P1** to **P4** according to the project's rulebook. The specific conditions for each priority level are defined in the implementation rather than inferred by the LLM.

A request is **flagged for human review** when at least one of these conditions is met:

- Classification confidence is **less than `0.70`**.
- The extracted amount is **greater than `R50,000`**.

Boundary cases matter: a confidence of exactly `0.70` or an amount of exactly `R50,000` does not trigger these specific comparisons on its own. Other priority or review rules may still apply.

## Audit Trail

A local SQLite database (`triage.db`) stores triage decisions so they can be inspected after processing. The workflow is intended to retain relevant classification, extraction, prioritization, escalation, and response information.

For real customer data, additional safeguards would be needed for retention, access control, privacy, and the handling of personally identifiable information. Use synthetic requests when demonstrating the project publicly.

## Evaluation and Testing

### Evaluation dataset

The evaluation harness (`eval/run_eval.py`) runs the triage workflow against **20 hand-labelled examples** and supports reporting classification accuracy. Because the sample is small, any reported result should be treated as an initial project evaluation rather than proof of reliability in production.

**Results:** Add actual measured metrics here after running the evaluation. Avoid substituting the number of evaluation examples for model accuracy.

Suggested results to document:

- Number of evaluated requests
- Correct department classifications and accuracy
- Escalation decisions that matched expected labels
- Common failure cases or ambiguous requests

### Offline guardrail tests

The `unittest` suite checks decision rules without calling the model API. Useful scenarios include:

- Confidence just below, at, and above `0.70`
- Amount just below, at, and above `R50,000`
- Requests satisfying both escalation conditions
- Missing, invalid, or incomplete extracted fields

Offline rule tests can run with **zero LLM API calls**, but they do not measure model classification or extraction quality.

## Local Setup

### Prerequisites

- Python 3.10 or newer
- An OpenAI API key for the LLM-backed workflow
- Project dependencies installed for the version in this repository

### Configure credentials

Store the API key in a local environment variable rather than in source code.

**PowerShell:**

```powershell
$env:OPENAI_API_KEY = "your_api_key_here"
```

**macOS/Linux (bash):**

```bash
export OPENAI_API_KEY="your_api_key_here"
```

Treat the placeholder as an example. Do not commit credentials to Git.

### Install and run

Use the dependency and CLI entry-point instructions supplied by the actual repository. The project description does not specify a dependency file or main execution command, so neither is assumed here.

The deterministic tests and evaluation script are separate from model-backed requests. The latter may incur API usage charges.

## Security and Limitations

- **Human oversight:** Escalated cases should be reviewed rather than automatically finalized.
- **Sensitive data:** Do not publish real customer identifiers, request text, or the local database.
- **Model uncertainty:** Confidence scores should not be treated as calibrated probabilities without evaluation.
- **Structured outputs:** Validate schema values and handle incomplete or unexpected responses.
- **Operational safety:** The prototype drafts responses; integrating automated sending or business-system actions requires additional authorization and safeguards.
- **Secrets:** Exclude API keys, environment files containing secrets, and local databases from version control using `.gitignore`.

## Design Decisions

This project intentionally avoids **LangChain, CrewAI, AutoGen, FastAPI, and Django**. The workflow is implemented in plain Python to keep its AI calls, control flow, rules, and audit trail understandable without additional orchestration or web-framework layers.

## Project Summary

The Business Request Triage Agent demonstrates **LLM integration, structured information extraction, prompt design, rule-based decisions, schema validation, SQLite persistence, automated testing, and evaluation** in a single applied AI engineering project.
