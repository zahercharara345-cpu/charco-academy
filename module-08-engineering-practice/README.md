# Module 8 lab: engineering practice

Work like a professional team: change a database only through numbered migrations, run tests automatically on every push, and ship through a pull request.

## How to work

Open migrate.py, migrations/002_supplier_contact.sql and ci.yml and fill in every part marked `TODO`, top to bottom. After each step run:

```
cd module-08-engineering-practice
pytest -q
```

| Step | What you write | What you practise |
| --- | --- | --- |
| 1 | `list_migrations` | Files, naming rules, sorting |
| 2 | `pending`, `migrate`, your `002` migration | Checksums, transactions, rollbacks |
| 3 | `ci.yml` | Continuous integration with GitHub Actions |

## Hand in

1. All tests pass.
2. A `NOTES.md` file in this folder. Also: fork this repo, work on a branch, copy ci.yml to .github/workflows/, open a pull request to your own fork, and review one classmate's PR. Paste both links in NOTES.md.
3. One bug you hit and how you found it.
