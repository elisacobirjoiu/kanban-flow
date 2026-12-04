"""Conexiunea SQLite și crearea tabelelor."""
import sqlite3

from datetime import datetime

from storage.demo_data import load_demo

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


def init_db(conn: sqlite3.Connection) -> None:
    """Creează tabelele, setează limitele implicite și încarcă sarcinile demo."""
    conn.executescript(SCHEMA)
    conn.execute("INSERT OR IGNORE INTO config (key, value) VALUES ('wip_column', 3)")
    conn.execute("INSERT OR IGNORE INTO config (key, value) VALUES ('wip_person', 1)")
    conn.commit()
    load_demo(conn)    



def add_task(conn: sqlite3.Connection, title: str, description: str,
             assignee: str, priority: int, status: str = "TODO") -> int:
    """Adaugă o sarcină și returnează ID-ul ei."""
    cur = conn.execute(
        "INSERT INTO tasks (title, description, assignee, priority, status, created_at) "
        "VALUES (?, ?, ?, ?, ?, ?)",
        (title, description, assignee, priority, status, datetime.now().isoformat()),
    )
    conn.commit()
    return cur.lastrowid


def get_task(conn: sqlite3.Connection, task_id: int) -> tuple | None:
    """Returnează o sarcină după ID (sau None dacă nu există)."""
    return conn.execute(
        "SELECT id, title, description, assignee, priority, status, created_at "
        "FROM tasks WHERE id = ?",
        (task_id,),
    ).fetchone()


def list_tasks(conn: sqlite3.Connection, status: str | None = None) -> list[tuple]:
    """Returnează sarcinile (opțional doar cu o anumită stare),
    sortate după prioritate (mare întâi), dată, ID."""
    sql = ("SELECT id, title, description, assignee, priority, status, created_at "
           "FROM tasks")
    params: tuple = ()
    if status:
        sql += " WHERE status = ?"
        params = (status,)
    sql += " ORDER BY priority DESC, created_at ASC, id ASC"
    return conn.execute(sql, params).fetchall()


def get_config(conn: sqlite3.Connection) -> tuple[int, int]:
    """Returnează (limita pe coloană, limita pe persoană)."""
    rows = dict(conn.execute("SELECT key, value FROM config").fetchall())
    return rows["wip_column"], rows["wip_person"]


def log_event(conn: sqlite3.Connection, task_id: int, action: str, details: str) -> None:
    """Notează în jurnal o mutare reușită sau respinsă."""
    conn.execute(
        "INSERT INTO audit_log (task_id, action, details, timestamp) "
        "VALUES (?, ?, ?, ?)",
        (task_id, action, details, datetime.now().isoformat()),
    )
    conn.commit()