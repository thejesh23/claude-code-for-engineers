-- Applied to production on 2026-03-02. Applied migrations are never edited:
-- add a new numbered file instead.
CREATE TABLE expenses (
    id INTEGER PRIMARY KEY,
    payer TEXT NOT NULL,
    amount_minor INTEGER NOT NULL,
    note TEXT NOT NULL DEFAULT ''
);
