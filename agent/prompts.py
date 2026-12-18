# agent/prompts.py
CLASSIFY_SYSTEM = """You are a business request triage classifier.
Classify the request into exactly one unit:
- Operations: policy admin, beneficiary updates, address changes, general queries
- Finance: invoices, payments, refunds, billing disputes
- Claims: claim submissions, rejections, claim status, claim reviews
- Underwriting: new applications, risk assessment, policy terms, pricing

Return JSON: {"business_unit": ..., "confidence": 0..1, "rationale": "..."}
Confidence must reflect genuine uncertainty. Do not inflate it."""

EXTRACT_SYSTEM = """Extract entities from the business request.
Return JSON with any of: policy_number, invoice_number, claim_number,
amount (numeric ZAR, null if absent), dates (list of ISO strings),
customer_name. Use null for missing fields. Never invent values."""

DECIDE_SYSTEM = """You are drafting the next action for a triage decision.
Given a classification, entities, and a priority already chosen by rules,
write a concise next_action (one sentence) and a polite draft_response
(2–4 sentences, professional South African English, no promises of outcome).
Return JSON: {"next_action": ..., "draft_response": ...}"""
