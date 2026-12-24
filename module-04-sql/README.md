# Module 4 lab: databases and SQL

Design the purchasing tables with keys and checks, then answer eight business questions with SQL on a year of sales and purchases. `db.py` loads the CSV files into SQLite for you; run `python db.py` to get a `submarino.db` file you can explore.

## How to work

Open schema.sql and queries.sql and fill in every part marked `TODO`, top to bottom. After each step run:

```
cd module-04-sql
pytest -q
```

| Step | What you write | What you practise |
| --- | --- | --- |
| A | `schema.sql` | Primary keys, foreign keys, NOT NULL, CHECK, UNIQUE |
| B | `queries.sql` (8 queries) | SELECT, JOIN, GROUP BY, LEFT JOIN, CASE, dates |

## Hand in

1. All tests pass.
2. A `NOTES.md` file in this folder. In NOTES.md, say in which month the halloumi price jumped and by how much, and which ingredient is never used.
3. One bug you hit and how you found it.
