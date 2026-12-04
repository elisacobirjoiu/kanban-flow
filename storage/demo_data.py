"""Cele 15 sarcini demo încărcate la prima rulare."""
import sqlite3
from datetime import datetime, timedelta
# (titlu, descriere, responsabil, prioritate, stare)
# prioritate: 1 = Low, 2 = Medium, 3 = High
# stare: TODO, IN_PROGRESS sau DONE
DEMO_TASKS = [
    ("Inițializare repo GitHub", "Creare repo și structură module", "Elisa", 3, "DONE"),
    ("Schema SQLite", "Tabelele tasks, config, audit_log", "Elisa", 3, "DONE"),
    ("Clasa Task", "Model de date și stări", "Daniela", 2, "DONE"),
    ("Validare WIP coloană", "Limita de 3 în În lucru", "Elisa", 3, "IN_PROGRESS"),
    ("Coadă de preluare", "Sortare prioritate, dată, ID", "Daniela", 3, "IN_PROGRESS"),
    ("Validare WIP per responsabil", "Limita de 1 pe persoană", "Elisa", 3, "TODO"),
    ("Eliberare capacitate", "Revalidare recomandare", "Elisa", 2, "TODO"),
    ("Tablă Tkinter 3 coloane", "Layout principal", "Daniela", 3, "TODO"),
    ("Butoane de mutare", "Mutare între coloane", "Elisa", 2, "TODO"),
    ("Mesaje de respingere", "Afișare erori WIP", "Elisa", 2, "TODO"),
    ("Filtre responsabil/prioritate", "Combobox-uri în UI", "Daniela", 1, "TODO"),
    ("Teste pytest", "Normal, limită, eroare", "Elisa", 2, "TODO"),
    ("Export CSV", "Export toate sarcinile", "Daniela", 1, "TODO"),
    ("README.md", "Instalare și rulare", "Daniela", 1, "TODO"),
    ("Integrare finală", "Rulare demo", "Daniela", 2, "TODO"),
]


def load_demo(conn: sqlite3.Connection) -> None:
    """Inserează cele 15 sarcini demo, doar dacă tabelul tasks e gol."""
    count = conn.execute("SELECT COUNT(*) FROM tasks").fetchone()[0]
    if count > 0:
        return
    start = datetime(2026, 1, 5, 9, 0)
    for i, (title, description, assignee, priority, status) in enumerate(DEMO_TASKS):
        created_at = (start + timedelta(hours=i)).isoformat()
        conn.execute(
            "INSERT INTO tasks (title, description, assignee, priority, status, created_at) "
            "VALUES (?, ?, ?, ?, ?, ?)",
            (title, description, assignee, priority, status, created_at),
        )
    conn.commit()