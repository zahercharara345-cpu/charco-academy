"""Module 3 lab: data structures and algorithms through BOM explosion.

A menu item is made of ingredients and sub-recipes, and sub-recipes can contain other
sub-recipes. "Exploding" a BOM means turning an order into raw ingredient quantities.
"""

import csv
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parent.parent / "data"


def load_bom_tree(path=DATA_DIR / "bom_tree.csv"):
    """Given: returns {"MNU-09": [("ING-001", 1.0), ("SR-FAJ", 220.0), ...], ...}"""
    tree = {}
    with open(path, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            tree.setdefault(row["parent_code"], []).append((row["child_code"], float(row["qty_per_unit"])))
    return tree


# Step 1: recursion ------------------------------------------------------------

def explode(code, qty, tree, _path=()):
    """Return {raw_code: total_qty} for qty units of code.

    A code that is not a key in tree is raw: return {code: qty}.
    Otherwise explode each child (child_qty * qty) and add the results together.
    Round every quantity to 4 places. If a code appears inside its own path, raise
    ValueError("cycle: ...") because the recipe would never end.
    """
    # TODO: your code here
    raise NotImplementedError


# Step 2: combining dictionaries -------------------------------------------------

def requirements_for_orders(orders, tree):
    """orders is {code: qty}. Return the combined raw needs for all of them."""
    # TODO: your code here
    raise NotImplementedError


def depth(code, tree):
    """How many levels deep is a recipe? A raw code has depth 0; MNU-09 has depth 3."""
    # TODO: your code here
    raise NotImplementedError


# Step 3: sorting and searching -------------------------------------------------

def pick_list(needs):
    """Turn {code: qty} into a list of (code, qty), biggest qty first, then code A-Z."""
    # TODO: your code here
    raise NotImplementedError


def binary_search(sorted_codes, target):
    """Return the index of target in an A-Z sorted list, or -1. Do not use .index() or `in`.

    Each step halves the search area, so 1,000,000 codes need about 20 steps.
    """
    # TODO: your code here
    raise NotImplementedError


def where_used(raw_code, tree):
    """Every code (menu item or sub-recipe) that uses raw_code directly or indirectly, A-Z.

    Useful when a supplier runs out: which dishes are affected?
    """
    # TODO: your code here
    raise NotImplementedError
