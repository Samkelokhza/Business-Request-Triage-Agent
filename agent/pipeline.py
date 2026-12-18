# agent/pipeline.py
import json
from agent.llm import call_json
from agent.prompts import CLASSIFY_SYSTEM, EXTRACT_SYSTEM, DECIDE_SYSTEM
from agent.schemas import Classification, Entities
from agent.rules import score_priority, should_escalate

def triage(text: str) -> dict:
    cls_raw = call_json(CLASSIFY_SYSTEM, text)
    cls = Classification(**cls_raw)

    ent_raw = call_json(EXTRACT_SYSTEM, text)
    ent = Entities(**ent_raw)

    priority = score_priority(text, cls, ent)
    escalate, reason = should_escalate(cls, ent)

    dec_raw = call_json(
        DECIDE_SYSTEM,
        json.dumps({
            "text": text,
            "classification": cls.model_dump(),
            "entities": ent.model_dump(),
            "priority": priority,
            "escalate": escalate,
        }),
    )

    return {
        "classification": cls.model_dump(),
        "entities": ent.model_dump(),
        "priority": priority,
        "escalate_to_human": escalate,
        "escalation_reason": reason,
        "next_action": dec_raw["next_action"],
        "draft_response": dec_raw["draft_response"],
    }
