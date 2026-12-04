"""Pornește aplicația Kanban Flow."""
from storage.database import connect, init_db


def main() -> None:
    """Pregătește baza de date; interfața se adaugă în săptămâna 3."""
    conn = connect()
    init_db(conn)
    count = conn.execute("SELECT COUNT(*) FROM tasks").fetchone()[0]
    print(f"Baza de date pregătită: {count} sarcini.")
    conn.close()


if __name__ == "__main__":
    main()