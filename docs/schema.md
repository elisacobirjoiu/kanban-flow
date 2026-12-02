# Schema bazei de date (kanban.db)

## Tabelul tasks
| Coloană | Tip | Reguli |
|---|---|---|
| id | INTEGER | cheie primară, crește singur |
| title | TEXT | obligatoriu |
| description | TEXT | poate fi gol |
| assignee | TEXT | obligatoriu (numele responsabilului) |
| priority | INTEGER | doar 1 (Low), 2 (Medium), 3 (High) |
| status | TEXT | doar TODO, IN_PROGRESS sau DONE |
| created_at | TEXT | data creării, format ISO, ex. 2026-01-05T09:00:00 |

## Tabelul config
| Coloană | Tip | Valori inițiale |
|---|---|---|
| key | TEXT | wip_column = 3, wip_person = 1 |
| value | INTEGER | |

## Tabelul audit_log
| Coloană | Tip | Reguli |
|---|---|---|
| id | INTEGER | cheie primară |
| task_id | INTEGER | sarcina vizată |
| action | TEXT | MOVE_OK sau MOVE_REJECTED |
| details | TEXT | mesajul mutării |
| timestamp | TEXT | când s-a întâmplat |
