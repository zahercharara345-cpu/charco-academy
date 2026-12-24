"""Module 8 lab: a small database migration runner.

The real ERP changes its database only through numbered SQL files (001_..., 002_..., ...)
applied in order, once each. This runner does the same with SQLite, and refuses to run if
someone edited a migration that was already applied (that would make two databases differ).
"""

import hashlib
import re
import sqlite3
from pathlib import Path

HERE = Path(__file__).resolve().parent
MIGRATIONS_DIR = HERE / "migrations"
NAME = re.compile(r"^(\d{3})_[a-z0-9_]+\.sql$")


def checksum(text):
    """Given: a short fingerprint of a file's text."""
    return hashlib.sha256(text.encode("utf-8")).hexdigest()[:16]


# Step 1 -------------------------------------------------------------------------

def list_migrations(folder=MIGRATIONS_DIR):
    """Return [(number, filename, text)] for files named like 001_init.sql, sorted by number.

    Ignore files that do not match the pattern. Raise ValueError if two files share a number
    or if numbers skip (001, 002, 004).
    """
    # TODO: your code here
    raise NotImplementedError


# Step 2 -------------------------------------------------------------------------

def applied(con):
    """Given: {number: checksum} already applied to this database."""
    con.execute("CREATE TABLE IF NOT EXISTS schema_migrations "
                "(number INTEGER PRIMARY KEY, filename TEXT, checksum TEXT)")
    return dict(con.execute("SELECT number, checksum FROM schema_migrations"))


def pending(con, migrations):
    """Return the migrations not yet applied, in order.

    Raise ValueError("edited after apply: <filename>") if an applied migration's text changed.
    """
    # TODO: your code here
    raise NotImplementedError


def migrate(con, folder=MIGRATIONS_DIR):
    """Apply every pending migration in order, each inside its own transaction, and record it
    in schema_migrations. If one fails, nothing from that migration stays. Return the filenames
    applied."""
    # TODO: your code here
    raise NotImplementedError


def connect(path=":memory:"):
    """Given: a connection where we control transactions ourselves."""
    con = sqlite3.connect(path, isolation_level=None)
    con.execute("PRAGMA foreign_keys = ON")
    return con
