# app.py
import sqlite3, sys, json
from agent.pipeline import triage
from db.logger import log_decision

def main():
    conn = sqlite3.connect("triage.db")
    conn.executescript(open("db/schema.sql").read())

    text = " ".join(sys.argv[1:]) or sys.stdin.read()
    result = triage(text)
    log_decision(conn, text, result)

    print(json.dumps({
        "unit": result["classification"]["business_unit"],
        "confidence": round(result["classification"]["confidence"], 2),
        "priority": result["priority"],
        "escalate": result["escalate_to_human"],
        "reason": result["escalation_reason"],
        "next_action": result["next_action"],
        "draft": result["draft_response"],
    }, indent=2))

if __name__ == "__main__":
    main()
