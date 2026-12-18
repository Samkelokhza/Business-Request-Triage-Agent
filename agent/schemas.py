# agent/schemas.py
from pydantic import BaseModel, Field
from typing import Literal, Optional
from datetime import date

BusinessUnit = Literal["Operations", "Finance", "Claims", "Underwriting"]
Priority     = Literal["P1", "P2", "P3", "P4"]

class Classification(BaseModel):
    business_unit: BusinessUnit
    confidence: float = Field(ge=0.0, le=1.0)
    rationale: str

class Entities(BaseModel):
    policy_number: Optional[str] = None
    invoice_number: Optional[str] = None
    claim_number: Optional[str] = None
    amount: Optional[float] = None          # ZAR
    dates: list[str] = []
    customer_name: Optional[str] = None

class Decision(BaseModel):
    priority: Priority
    next_action: str
    draft_response: str
    escalate_to_human: bool
    escalation_reason: Optional[str] = None
