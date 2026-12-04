# Kanban Flow – Limite de lucru și coadă de preluare

Echipa: Cobîrjoiu Elisa-Gabriela, Popa Daniela-Iuliana



## Structura proiectului
- main.py – pornește aplicația
- models/task.py – clasa Task și stările
- storage/database.py – SQLite și crearea tabelelor
- storage/demo_data.py – cele 15 sarcini demo
- services/wip_rules.py – limitele de lucru
- services/queue.py – recomandarea sarcinii
- services/export_csv.py – export CSV
- ui/app.py – interfața Tkinter
- tests/ – teste pytest
- docs/schema.md – schema bazei de date

## Cum rulezi
1. Instalează Python 3.10 sau mai nou (testat cu Python 3.12).
2. Instalează dependențele de test: `py -m pip install -r requirements.txt`
3. Pornește aplicația din folderul proiectului: `py main.py`
4. La prima rulare se creează `kanban.db` cu 15 sarcini demo.
5. Rulează testele din folderul proiectului: `py -m pytest -q`
6. Pentru a reveni la datele demo inițiale, șterge fișierul `kanban.db` și pornește din nou aplicația.

