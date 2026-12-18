# agent/rules.py
from agent.schemas import Classification, Entities, Decision

CONFIDENCE_FLOOR = 0.70
AMOUNT_CEILING   = 50_000.0

UNIT_TO_PRIORITY = {
    "Claims":       "P1",   # money already at risk
    "Finance":      "P2",
    "Underwriting": "P2",
    "Operations":   "P3",
}

KEYWORDS_BUMP = {
    "rejected": "P1", "declined": "P1", "fraud": "P1",
    "overdue": "P2", "unpaid": "P2", "cancel": "P2",
}

def score_priority(text: str, cls: Classification, ent: Entities) -> Priority:
    base = UNIT_TO_PRIORITY[cls.business_unit]
    lowered = text.lower()
    bumps = [p for kw, p in KEYWORDS_BUMP.items() if kw in lowered]
    if bumps:
        return min(bumps + [base])          # P1 < P2 in lexicographic order
    return base

def should_escalate(cls: Classification, ent: Entities) -> tuple[bool, str | None]:
    if cls.confidence < CONFIDENCE_FLOOR:
        return True, f"low confidence ({cls.confidence:.2f} < {CONFIDENCE_FLOOR})"
    if ent.amount and ent.amount > AMOUNT_CEILING:
        return True, f"amount R{ent.amount:,.0f} exceeds R{AMOUNT_CEILING:,.0f} ceiling"
    return False, None
