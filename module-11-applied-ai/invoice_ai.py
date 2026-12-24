"""Module 11 lab: an AI invoice reader you can trust.

A language model reads a supplier invoice (a photo or text) and returns JSON. Models are
very good at this, and still sometimes wrong. The value is in the code AROUND the model:
remove private data before sending, ask for a strict format, check every number, match lines
to your own items, and send anything doubtful to a person.

All of this lab runs WITHOUT an API key: the folder model_outputs/ holds answers a model gave.
read_with_claude.py (optional) shows how to call a real model.
"""

import csv
import json
import re
from difflib import SequenceMatcher
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA_DIR = HERE.parent / "data"

INVOICE_SCHEMA = {
    "type": "object",
    "properties": {
        "supplier": {"type": "string"},
        "invoice_no": {"type": "string"},
        "date": {"type": "string", "description": "YYYY-MM-DD"},
        "currency": {"type": "string"},
        "lines": {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {
                    "description": {"type": "string"},
                    "qty": {"type": "number"},
                    "unit": {"type": "string"},
                    "unit_price": {"type": "number"},
                    "amount": {"type": "number"},
                },
                "required": ["description", "qty", "unit", "unit_price", "amount"],
                "additionalProperties": False,
            },
        },
        "total": {"type": "number"},
    },
    "required": ["supplier", "invoice_no", "date", "currency", "lines", "total"],
    "additionalProperties": False,
}


def load_catalog(path=DATA_DIR / "ingredients.csv"):
    """Given: {code: {"name": ..., "pack_price_usd": float}}"""
    with open(path, newline="", encoding="utf-8") as f:
        return {r["code"]: {"name": r["name"], "pack_price_usd": float(r["pack_price_usd"])}
                for r in csv.DictReader(f)}


# Step 1: privacy before prompting --------------------------------------------------

def redact(text):
    """Replace private data before it leaves the building:
    - IBANs (2 letters, 2 digits, then 10 to 30 more letters, digits or spaces) -> "[IBAN]"
    - e-mail addresses -> "[EMAIL]"
    - phone numbers: an optional +, then 7 or more digits that may be split by spaces -> "[PHONE]"
    Do IBANs first, so their digits are not taken for a phone number.
    """
    # TODO: your code here
    raise NotImplementedError


def build_prompt(invoice_text, catalog_names):
    """The instructions for the model, as one string. It must:
    - say the job: extract the invoice into JSON that matches the given schema
    - include the REDACTED invoice text between <invoice> and </invoice>
    - list our item names, one per line, between <our_items> and </our_items>, as context
    - say to copy numbers exactly as printed and never guess a missing value
    """
    # TODO: your code here
    raise NotImplementedError


# Step 2: never trust the output ------------------------------------------------------

def extract_json(raw):
    """Return the dict inside a model answer. Accept plain JSON or JSON inside a ```json
    fence with text around it. Raise ValueError if no valid JSON object is found."""
    # TODO: your code here
    raise NotImplementedError


def validate_invoice(data, tolerance=0.01):
    """Return a list of problems (empty list = looks right). Check, in this order:
    1. every required top-level key is present: "missing <key>"
    2. for line i (counting from 1): qty, unit_price and amount are numbers (int or float,
       not bool) and qty > 0: "line <i>: bad qty" / "bad unit_price" / "bad amount"
    3. for line i with good numbers: amount equals qty * unit_price within tolerance:
       "line <i>: amount does not match qty x price"
    4. the line amounts add up to total within tolerance: "lines do not add up to total"
    Stop after step 1 if any key is missing.
    """
    # TODO: your code here
    raise NotImplementedError


# Step 3: match to our items -------------------------------------------------------------

def words(text):
    """Given: lower-case words and numbers in a text: "Peppers (bell)" -> ["peppers", "bell"]"""
    return re.findall(r"[a-z0-9]+", text.lower())


def match_score(description, item_name):
    """How well does an invoice description match one of our item names, from 0 to 1?

    For each word of item_name, find its best SequenceMatcher ratio against the words of the
    description; the score is the average of those best ratios, rounded to 3 places.
    """
    # TODO: your code here
    raise NotImplementedError


def match_item(description, catalog, cutoff=0.75):
    """Return (code, score) of the best-matching catalog item, or (None, best_score) when the
    best score is below cutoff. Ties go to the lower code."""
    # TODO: your code here
    raise NotImplementedError


# Step 4: the full check ------------------------------------------------------------------

def price_change_pct(unit_price, code, catalog):
    """% change of the invoice unit price vs our pack price, 1 decimal."""
    # TODO: your code here
    raise NotImplementedError


def review(model_output, catalog, price_alert_pct=10.0):
    """Run every check on one model answer and decide what happens next.

    Return {"status": "auto_post" | "needs_review" | "rejected", "problems": [...],
            "lines": [{"description", "code", "score", "price_change_pct"}]}.
    - "rejected": extract_json failed (problems = [the error text]); lines = []
    - otherwise problems = validate_invoice(...), then for each line add
      "unmatched: <description>" when match_item returns None, and
      "price +X%: <description>" / "price -X%: <description>" when the change is beyond
      price_alert_pct (use the absolute value of X, 1 decimal). price_change_pct is None for
      unmatched lines or lines without a numeric unit_price.
    - "auto_post" only when there are no problems at all, else "needs_review".
    """
    # TODO: your code here
    raise NotImplementedError


def estimate_cost_usd(input_tokens, output_tokens, input_per_mtok=4.0, output_per_mtok=20.0):
    """Cost of one model call in USD, 4 decimals. Prices are per million tokens."""
    # TODO: your code here
    raise NotImplementedError


if __name__ == "__main__":
    cat = load_catalog()
    for f in sorted((HERE / "model_outputs").glob("*.json")):
        result = review(f.read_text(), cat)
        print(f.name, result["status"], result["problems"])
