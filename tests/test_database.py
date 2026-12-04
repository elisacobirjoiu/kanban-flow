import sqlite3

import pytest

from storage.database import (
    add_task, connect, get_config, get_task, init_db, list_tasks,
)


def make_db() -> sqlite3.Connection:
    """Creează o bază de date goală în memorie, cu sarcinile demo încărcate."""
    conn = connect(":memory:")
    init_db(conn)
    return conn


def test_demo_loaded_once():
    conn = make_db()
    init_db(conn)  # a doua pornire nu trebuie să dubleze sarcinile
    assert len(list_tasks(conn)) == 15


def test_default_config():
    assert get_config(make_db()) == (3, 1)


def test_add_and_get_task():
    conn = make_db()
    task_id = add_task(conn, "Test", "descriere", "Elisa", 3)
    task = get_task(conn, task_id)
    assert task[1] == "Test"
    assert task[5] == "TODO"


def test_invalid_priority_rejected():
    conn = make_db()
    with pytest.raises(sqlite3.IntegrityError):
        add_task(conn, "Gresit", "", "Elisa", 5)


def test_data_survives_restart(tmp_path):
    path = str(tmp_path / "test.db")
    conn = connect(path)
    init_db(conn)
    conn.close()
    conn = connect(path)  # "repornire": redeschidem fișierul
    init_db(conn)
    assert len(list_tasks(conn)) == 15
    conn.close()