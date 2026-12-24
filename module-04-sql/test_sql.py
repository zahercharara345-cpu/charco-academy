"""Checks for Module 4. Expected answers are worked out in Python from the same CSV files."""

import csv
import sqlite3
from collections import defaultdict
from datetime import date

import pytest

import db


def rows(name):
    with open(db.DATA_DIR / name, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


@pytest.fixture(scope="module")
def con():
    c = db.connect()
    db.apply_schema(c)
    return c


@pytest.fixture(scope="module")
def q():
    return db.load_queries()


def run(con, sql):
    cur = con.execute(sql)
    cols = [d[0] for d in cur.description]
    return cols, cur.fetchall()


# Part A: schema -----------------------------------------------------------------

def add_invoice(con, invoice_no="INV-1", supplier="SUP-MAIN", branch="BR-HAR"):
    cur = con.execute("INSERT INTO invoices (invoice_no, supplier_code, branch, invoice_date) "
                      "VALUES (?, ?, ?, '2026-03-01')", (invoice_no, supplier, branch))
    return cur.lastrowid


def test_schema_accepts_good_data(con):
    con.execute("INSERT OR IGNORE INTO suppliers (code, name) VALUES ('SUP-MAIN', 'Main Foods')")
    inv = add_invoice(con, "INV-GOOD")
    con.execute("INSERT INTO invoice_lines (invoice_id, ingredient_code, packs, pack_price_usd) "
                "VALUES (?, 'ING-003', 2, 52.0)", (inv,))


@pytest.mark.parametrize("sql", [
    "INSERT INTO suppliers (code, name) VALUES ('SUP-X', NULL)",
    "INSERT INTO invoices (invoice_no, supplier_code, branch, invoice_date) VALUES ('I', 'NOPE', 'BR-HAR', '2026-01-01')",
    "INSERT INTO invoices (invoice_no, supplier_code, branch, invoice_date) VALUES ('I', 'SUP-MAIN', 'BR-XXX', '2026-01-01')",
    "INSERT INTO invoice_lines (invoice_id, ingredient_code, packs, pack_price_usd) VALUES (999999, 'ING-003', 1, 1)",
])
def test_schema_rejects_bad_rows(con, sql):
    con.execute("INSERT OR IGNORE INTO suppliers (code, name) VALUES ('SUP-MAIN', 'Main Foods')")
    with pytest.raises(sqlite3.IntegrityError):
        con.execute(sql)


@pytest.mark.parametrize("packs, price", [(0, 5.0), (-1, 5.0), (1, -0.5)])
def test_schema_checks_numbers(con, packs, price):
    con.execute("INSERT OR IGNORE INTO suppliers (code, name) VALUES ('SUP-MAIN', 'Main Foods')")
    inv = add_invoice(con, f"INV-N{packs}{price}")
    with pytest.raises(sqlite3.IntegrityError):
        con.execute("INSERT INTO invoice_lines (invoice_id, ingredient_code, packs, pack_price_usd) "
                    "VALUES (?, 'ING-003', ?, ?)", (inv, packs, price))


def test_schema_blocks_duplicate_invoice(con):
    con.execute("INSERT OR IGNORE INTO suppliers (code, name) VALUES ('SUP-MAIN', 'Main Foods')")
    add_invoice(con, "INV-DUP")
    with pytest.raises(sqlite3.IntegrityError):
        add_invoice(con, "INV-DUP")


# Part B: queries ----------------------------------------------------------------

def test_items_per_category(con, q):
    cols, got = run(con, q["items_per_category"])
    counts = defaultdict(int)
    for r in rows("menu_items.csv"):
        counts[r["category"]] += 1
    assert cols == ["category", "items"]
    assert got == sorted(counts.items())


def test_units_per_branch(con, q):
    names = {r["code"]: r["name"] for r in rows("branches.csv")}
    units = defaultdict(int)
    for r in rows("sales_daily.csv"):
        units[names[r["branch"]]] += int(r["qty"])
    cols, got = run(con, q["units_per_branch"])
    assert cols == ["branch_name", "units"]
    assert got == sorted(units.items(), key=lambda kv: -kv[1])


def test_top5_mall(con, q):
    names = {r["code"]: r["name"] for r in rows("menu_items.csv")}
    units = defaultdict(int)
    for r in rows("sales_daily.csv"):
        if r["branch"] == "BR-MAL":
            units[names[r["menu_code"]]] += int(r["qty"])
    cols, got = run(con, q["top5_mall"])
    assert cols == ["name", "units"]
    assert got == sorted(units.items(), key=lambda kv: -kv[1])[:5]


def test_spend_per_supplier(con, q):
    spend = defaultdict(float)
    for r in rows("purchases.csv"):
        spend[r["supplier"]] += int(r["packs"]) * float(r["pack_price_usd"])
    cols, got = run(con, q["spend_per_supplier"])
    assert cols == ["supplier", "spend_usd"]
    assert [s for s, _ in got] == [s for s, _ in sorted(spend.items(), key=lambda kv: -kv[1])]
    for s, v in got:
        assert v == pytest.approx(spend[s], abs=0.01)


def test_halloumi_price_by_month(con, q):
    cols, got = run(con, q["halloumi_price_by_month"])
    assert cols == ["month", "avg_price"]
    assert len(got) == 12 and got[0][0] == "2026-01"
    by_month = dict(got)
    assert by_month["2026-07"] > by_month["2026-06"] * 1.25  # the price jump


def test_recipe_cost(con, q):
    cols, got = run(con, q["recipe_cost"])
    assert cols == ["code", "name", "cost_usd"]
    costs = {c: v for c, _, v in got}
    assert costs["MNU-05"] == pytest.approx(2.32, abs=0.01)
    assert costs["MNU-01"] == pytest.approx(1.84, abs=0.01)
    assert [v for *_, v in got] == sorted(costs.values(), reverse=True)


def test_unused_ingredients(con, q):
    cols, got = run(con, q["unused_ingredients"])
    assert cols == ["code", "name"]
    assert got == [("ING-023", "Jalapeno slices")]


def test_weekend_share(con, q):
    tot, wk = defaultdict(int), defaultdict(int)
    for r in rows("sales_daily.csv"):
        n = int(r["qty"])
        tot[r["branch"]] += n
        if date.fromisoformat(r["date"]).weekday() >= 5:
            wk[r["branch"]] += n
    cols, got = run(con, q["weekend_share"])
    assert cols == ["branch", "weekend_pct"]
    assert got[0][0] == "BR-MAL"
    for b, pct in got:
        assert pct == pytest.approx(100 * wk[b] / tot[b], abs=0.05)
