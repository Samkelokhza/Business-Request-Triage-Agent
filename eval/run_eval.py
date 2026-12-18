# eval/run_eval.py
import json
from agent.pipeline import triage

LABELS = [json.loads(l) for l in open("eval/samples.jsonl")]

def evaluate():
    unit_ok = prio_ok = esc_ok = 0
    for row in LABELS:
        out = triage(row["text"])
        unit_ok += out["classification"]["business_unit"] == row["expected_unit"]
        prio_ok += out["priority"] == row["expected_priority"]
        esc_ok  += out["escalate_to_human"] == row["expected_escalate"]
    n = len(LABELS)
    print(f"Unit accuracy:       {unit_ok}/{n} ({unit_ok/n:.0%})")
    print(f"Priority accuracy:   {prio_ok}/{n} ({prio_ok/n:.0%})")
    print(f"Escalation accuracy: {esc_ok}/{n} ({esc_ok/n:.0%})")

if __name__ == "__main__":
    evaluate()
