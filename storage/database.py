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






def connect(path=DB_FILE):
    """Deschide conexiunea la baza de date."""
    return sqlite3.connect(path)


def init_db(conn):
    """Creează tabelele și setează limitele implicite (3 pe coloană, 1 pe persoană)."""
    conn.executescript(SCHEMA)
    conn.execute("INSERT OR IGNORE INTO config (key, value) VALUES ('wip_column', 3)")
    conn.execute("INSERT OR IGNORE INTO config (key, value) VALUES ('wip_person', 1)")
    conn.commit()
