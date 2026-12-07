"""Regulile de lucru în derulare: limita pe coloană și limita per responsabil."""
import sqlite3

from storage.database import get_config

IN_PROGRESS = "IN_PROGRESS"


def count_in_progress(conn: sqlite3.Connection, assignee: str | None = None) -> int:
    """Numără sarcinile din În lucru (opțional doar ale unui responsabil)."""
    sql = "SELECT COUNT(*) FROM tasks WHERE status = ?"
    params: tuple = (IN_PROGRESS,)
    if assignee is not None:
        sql += " AND assignee = ?"
        params = (IN_PROGRESS, assignee)
    return conn.execute(sql, params).fetchone()[0]


def check_column_limit(conn: sqlite3.Connection) -> tuple[bool, str]:
    """Verifică dacă mai e loc în coloana În lucru."""
    max_column, _ = get_config(conn)
    current = count_in_progress(conn)
    if current >= max_column:
        return False, f"Capacitate atinsă pe coloana În lucru ({current}/{max_column})"
    return True, "OK"