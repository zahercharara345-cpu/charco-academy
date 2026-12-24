import sqlite3
from pathlib import Path

import pytest

import migrate


def write(folder, name, text):
    (folder / name).write_text(text)


def test_list_migrations_real_folder():
    names = [f for _, f, _ in migrate.list_migrations()]
    assert names == ["001_init.sql", "002_supplier_contact.sql"]


def test_list_migrations_rules(tmp_path):
    write(tmp_path, "001_a.sql", "SELECT 1;")
    write(tmp_path, "notes.txt", "ignore me")
    write(tmp_path, "README.sql", "ignore me too")
    assert [n for n, _, _ in migrate.list_migrations(tmp_path)] == [1]
    write(tmp_path, "003_c.sql", "SELECT 1;")
    with pytest.raises(ValueError):
        migrate.list_migrations(tmp_path)
    write(tmp_path, "002_b.sql", "SELECT 1;")
    write(tmp_path, "002_bb.sql", "SELECT 1;")
    with pytest.raises(ValueError):
        migrate.list_migrations(tmp_path)


def test_migrate_runs_once():
    con = migrate.connect()
    assert migrate.migrate(con) == ["001_init.sql", "002_supplier_contact.sql"]
    assert migrate.migrate(con) == []


def test_your_002_migration_works():
    con = migrate.connect()
    migrate.migrate(con)
    con.execute("INSERT INTO suppliers (code, name, email) VALUES ('S1', 'Main Foods', 'orders@example.com')")
    con.execute("INSERT INTO suppliers (code, name) VALUES ('S2', 'Fresh Farm')")
    con.execute("INSERT INTO invoices (invoice_no, supplier_code, total_usd) VALUES ('I-1', 'S1', 10)")
    assert con.execute("SELECT status FROM invoices").fetchone() == ("draft",)
    with pytest.raises(sqlite3.IntegrityError):
        con.execute("INSERT INTO invoices (invoice_no, supplier_code, total_usd, status) VALUES ('I-2', 'S1', 5, 'paid')")


def test_edited_migration_is_refused(tmp_path):
    write(tmp_path, "001_a.sql", "CREATE TABLE t (x INTEGER);")
    con = migrate.connect()
    migrate.migrate(con, tmp_path)
    write(tmp_path, "001_a.sql", "CREATE TABLE t (x INTEGER, y INTEGER);")
    with pytest.raises(ValueError, match="edited after apply"):
        migrate.migrate(con, tmp_path)


def test_failed_migration_leaves_nothing(tmp_path):
    write(tmp_path, "001_a.sql", "CREATE TABLE t (x INTEGER);")
    write(tmp_path, "002_b.sql", "CREATE TABLE u (x INTEGER); INSERT INTO nope VALUES (1);")
    con = migrate.connect()
    with pytest.raises(sqlite3.OperationalError):
        migrate.migrate(con, tmp_path)
    tables = {r[0] for r in con.execute("SELECT name FROM sqlite_master WHERE type='table'")}
    assert "t" in tables and "u" not in tables
    assert migrate.applied(con).keys() == {1}


def test_ci_workflow():
    lines = (Path(migrate.HERE) / "ci.yml").read_text().splitlines()
    text = "\n".join(line for line in lines if not line.strip().startswith("#"))  # comments do not count
    for needed in ["actions/checkout", "actions/setup-python", "actions/setup-node",
                   "pytest", "npm test", "module-06-typescript-receiving"]:
        assert needed in text, f"ci.yml is missing {needed}"
