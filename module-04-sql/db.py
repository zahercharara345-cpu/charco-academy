"""Given helper for Module 4: loads the sample CSV files into an SQLite database.

You do not need to change this file. SQLite is a full SQL database in a single file,
and the same SQL works in PostgreSQL (which the real ERP uses) with small differences.
"""

import csv
import re
import sqlite3
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA_DIR = HERE.parent / "data"

TABLES = {
    "branches": ("CREATE TABLE branches (code TEXT PRIMARY KEY, name TEXT NOT NULL, size_factor REAL)",
                 "branches.csv"),
    "ingredients": ("""CREATE TABLE ingredients (code TEXT PRIMARY KEY, name TEXT NOT NULL,
                       purchase_unit TEXT, pack_size REAL NOT NULL, base_unit TEXT,
                       pack_price_usd REAL NOT NULL, yield_pct REAL NOT NULL)""", "ingredients.csv"),
    "menu_items": ("""CREATE TABLE menu_items (code TEXT PRIMARY KEY, name TEXT NOT NULL,
                      category TEXT, price_incl_vat_usd REAL NOT NULL)""", "menu_items.csv"),
    "recipe_lines": ("""CREATE TABLE recipe_lines (menu_code TEXT REFERENCES menu_items(code),
                        ingredient_code TEXT REFERENCES ingredients(code), qty_base_units REAL)""",
                     "recipe_lines.csv"),
    "sales_daily": ("""CREATE TABLE sales_daily (date TEXT, branch TEXT REFERENCES branches(code),
                       menu_code TEXT REFERENCES menu_items(code), qty INTEGER)""", "sales_daily.csv"),
    "purchases": ("""CREATE TABLE purchases (po_number TEXT, date TEXT, branch TEXT, supplier TEXT,
                     ingredient_code TEXT REFERENCES ingredients(code), packs INTEGER,
                     pack_price_usd REAL)""", "purchases.csv"),
}


def connect(path=":memory:"):
    con = sqlite3.connect(path)
    con.execute("PRAGMA foreign_keys = ON")
    for name, (ddl, csv_name) in TABLES.items():
        con.execute(ddl)
        with open(DATA_DIR / csv_name, newline="", encoding="utf-8") as f:
            reader = csv.reader(f)
            header = next(reader)
            marks = ",".join("?" * len(header))
            con.executemany(f"INSERT INTO {name} VALUES ({marks})", reader)
    con.commit()
    return con


def apply_schema(con, path=HERE / "schema.sql"):
    con.executescript(path.read_text())


def load_queries(path=HERE / "queries.sql"):
    """Read queries.sql into {name: sql}. Each query starts with a line '-- name: <name>'."""
    text = path.read_text()
    parts = re.split(r"^-- name: *(\w+) *$", text, flags=re.M)
    return {parts[i]: parts[i + 1].strip() for i in range(1, len(parts), 2)}


if __name__ == "__main__":
    con = connect("submarino.db")
    print("wrote submarino.db; open it with DB Browser for SQLite or: sqlite3 submarino.db")
