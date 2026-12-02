"""Conexiunea SQLite și crearea tabelelor."""
import sqlite3

DB_FILE = "kanban.db"

SCHEMA = """
CREATE TABLE IF NOT EXISTS tasks (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    title       TEXT NOT NULL,
    description TEXT DEFAULT '',
    assignee    TEXT NOT NULL,
    priority    INTEGER NOT NULL CHECK (priority IN (1, 2, 3)),
    status      TEXT NOT NULL CHECK (status IN ('TODO', 'IN_PROGRESS', 'DONE')),
    created_at  TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS config (
    key   TEXT PRIMARY KEY,
    value INTEGER NOT NULL
);

CREATE TABLE IF NOT EXISTS audit_log (
    id        INTEGER PRIMARY KEY AUTOINCREMENT,
    task_id   INTEGER,
    action    TEXT NOT NULL,
    details   TEXT,
    timestamp TEXT NOT NULL
);
"""
