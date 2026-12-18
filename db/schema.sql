-- db/schema.sql
CREATE TABLE IF NOT EXISTS decisions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    created_at TEXT DEFAULT CURRENT_TIMESTAMP,
    input_text TEXT NOT NULL,
    business_unit TEXT,
    confidence REAL,
    policy_number TEXT,
    invoice_number TEXT,
    amount REAL,
    priority TEXT,
    escalate_to_human INTEGER,
    escalation_reason TEXT,
    next_action TEXT,
    draft_response TEXT,
    raw_json TEXT
);
CREATE INDEX IF NOT EXISTS idx_unit ON decisions(business_unit);
CREATE INDEX IF NOT EXISTS idx_created ON decisions(created_at);
