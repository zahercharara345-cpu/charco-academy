"""Module 1 lab: how computers and the web work.

Fill in every function marked TODO, then run `pytest -q`.
These are the building blocks of how a sale travels from the POS to head office.
"""

import json
from urllib.parse import parse_qs, urlparse

VAT_RATE = 0.11


# Step 1: bits and bytes -------------------------------------------------------

def to_binary(n):
    """Return the binary digits of a whole number n >= 0 as text, e.g. 5 -> "101".

    Do it with a loop (divide by 2, keep the remainder), not with bin().
    """
    # TODO: your code here
    raise NotImplementedError


def bytes_to_human(n):
    """Format a size in bytes using 1024 steps: 512 -> "512 B", 1536 -> "1.5 KB",
    5_242_880 -> "5.0 MB", up to GB. One decimal for KB, MB and GB."""
    # TODO: your code here
    raise NotImplementedError


def storage_needed_mb(receipts_per_day, bytes_per_receipt, days, branches=1):
    """How many megabytes (1 MB = 1024 * 1024 bytes) of receipts we store. Round to 2 places."""
    # TODO: your code here
    raise NotImplementedError


# Step 2: addresses ------------------------------------------------------------

def parse_url(url):
    """Split a URL into a dict with keys scheme, host, path and query.

    query is a dict of single values: "?branch=BR-MAL&day=2026-03-01" ->
    {"branch": "BR-MAL", "day": "2026-03-01"}. You may use urllib.parse.
    """
    # TODO: your code here
    raise NotImplementedError


# Step 3: messages -------------------------------------------------------------

def build_sale_payload(branch, receipt_no, lines):
    """Build the JSON text a POS sends for one sale.

    lines is a list of (menu_code, qty, unit_price_incl_vat). Return a JSON string with keys:
    branch, receipt_no, lines (list of {"code", "qty", "price"}), total_incl_vat,
    total_ex_vat (both rounded to 2 places). Raise ValueError if lines is empty
    or any qty is not a positive whole number.
    """
    # TODO: your code here
    raise NotImplementedError


def parse_http_response(raw):
    """Parse raw HTTP response text into (status_code, headers, body).

    Lines are separated by "\\r\\n". The first line looks like "HTTP/1.1 200 OK".
    Header names are lower-cased in the dict. The body is everything after the first empty line.
    """
    # TODO: your code here
    raise NotImplementedError


# Step 4: what to do with an answer --------------------------------------------

def status_meaning(code):
    """Return "success" (200-299), "redirect" (300-399), "client error" (400-499),
    "server error" (500-599), else "unknown"."""
    # TODO: your code here
    raise NotImplementedError


def should_retry(code):
    """Should the branch tablet try sending this sale again later?

    Retry on server errors, 408 (timeout) and 429 (too many requests).
    Never retry other client errors (the data is wrong; retrying will not fix it)
    or successes. code None means the network was down: retry.
    """
    # TODO: your code here
    raise NotImplementedError
