# db/logger.py
import sqlite3, json
from datetime import datetime

def log_decision(conn, text, result):
    conn.execute(
        """INSERT INTO decisions
           (input_text, business_unit, confidence, policy_number, invoice_number,
            amount, priority, escalate_to_human, escalation_reason,
            next_action, draft_response, raw_json)
           VALUES (?,?,?,?,?,?,?,?,?,?,?,?)""",
        (
            text,
            result["classification"]["business_unit"],
            result["classification"]["confidence"],
            result["entities"]["policy_number"],
            result["entities"]["invoice_number"],
            result["entities"]["amount"],
            result["priority"],
            int(result["escalate_to_human"]),
            result["escalation_reason"],
            result["next_action"],
            result["draft_response"],
            json.dumps(result),
        ),
    )
    conn.commit()
