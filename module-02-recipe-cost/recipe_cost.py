"""Module 2 lab: recipe cost calculator.

Fill in every function marked TODO. Run `pytest -q` after each one.
The tests in test_recipe_cost.py tell you when a step works.

When all tests pass, run `python recipe_cost.py` to print the menu report.
"""

import csv
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parent.parent / "data"

VAT_RATE = 0.11              # 11% VAT, included in menu prices
TARGET_FOOD_COST_PCT = 30.0  # target food cost % of the price without VAT
AMBER_BAND = 5.0             # up to 5 points over target is AMBER, more is RED


def round_money(amount, places=4):
    """Round money to a fixed number of places. Floats are not exact, so always round."""
    return round(amount + 0.0, places)


# Step 1: money basics -------------------------------------------------------

def lbp_to_usd(amount_lbp, fx_rate):
    """Convert Lebanese pounds to US dollars. Raise ValueError if fx_rate is not positive."""
    # TODO
    raise NotImplementedError


def unit_cost(pack_price, pack_size):
    """Cost of one base unit (g, ml or pcs) when a pack of pack_size costs pack_price.

    Round to 6 places. Raise ValueError if pack_size is not positive.
    """
    # TODO
    raise NotImplementedError


# Step 2: yield ----------------------------------------------------------------

def usable_unit_cost(cost_per_unit, yield_pct):
    """Cost of one USABLE unit after trimming or cooking loss.

    If only 85% of the chicken is usable, every usable gram costs more than a bought gram.
    Round to 6 places. Raise ValueError unless 0 < yield_pct <= 100.
    """
    # TODO
    raise NotImplementedError


def line_cost(qty, cost_per_unit, yield_pct):
    """Cost of one recipe line: qty usable units at cost_per_unit with yield_pct."""
    # TODO
    raise NotImplementedError


# Step 3: price and food cost % ----------------------------------------------

def price_ex_vat(price_incl_vat, vat_rate=VAT_RATE):
    """Menu prices include VAT. Food cost % is always measured on the price WITHOUT VAT."""
    # TODO
    raise NotImplementedError


def food_cost_pct(cost, price_excl_vat):
    """Food cost as a percent of the price without VAT, rounded to 1 decimal."""
    # TODO
    raise NotImplementedError


def cost_status(pct, target=TARGET_FOOD_COST_PCT, amber_band=AMBER_BAND):
    """Return "GREEN" at or under target, "AMBER" up to target + amber_band, else "RED"."""
    # TODO
    raise NotImplementedError


def suggested_price(cost, target=TARGET_FOOD_COST_PCT, vat_rate=VAT_RATE, step=0.25):
    """Menu price incl. VAT that brings food cost to target, rounded UP to the next step."""
    # TODO
    raise NotImplementedError


# Step 4: reading the sample data ----------------------------------------------

def load_ingredients(path=DATA_DIR / "ingredients.csv"):
    """Return a dict keyed by ingredient code:
    {"ING-003": {"name": ..., "base_unit": ..., "cost_per_unit": ..., "yield_pct": ...}, ...}
    Hint: csv.DictReader, and remember CSV values are text.
    """
    # TODO
    raise NotImplementedError


def load_recipes(path=DATA_DIR / "recipe_lines.csv"):
    """Return a dict keyed by menu code: {"MNU-01": [("ING-002", 1.0), ...], ...}"""
    # TODO
    raise NotImplementedError


def load_menu(path=DATA_DIR / "menu_items.csv"):
    """Given: returns a list of menu items with their price including VAT."""
    with open(path, newline="", encoding="utf-8") as f:
        return [
            {"code": r["code"], "name": r["name"], "category": r["category"],
             "price_incl_vat": float(r["price_incl_vat_usd"])}
            for r in csv.DictReader(f)
        ]


# Step 5: recipe cost --------------------------------------------------------

def recipe_cost(lines, ingredients):
    """Total cost of a recipe. Raise KeyError for an ingredient code that is not in the list."""
    # TODO
    raise NotImplementedError


# Step 6: the menu report ------------------------------------------------------

def menu_report(menu, recipes, ingredients, target=TARGET_FOOD_COST_PCT, vat_rate=VAT_RATE):
    """One dict per menu item with keys: code, name, cost, price_ex_vat, food_cost_pct,
    status, suggested_price. Sort worst food cost % first.
    """
    # TODO
    raise NotImplementedError


if __name__ == "__main__":
    report = menu_report(load_menu(), load_recipes(), load_ingredients())
    print(f"{'Item':<22}{'Cost':>7}{'Price':>8}{'FC %':>7}  Status  Suggest")
    for r in report:
        print(f"{r['name']:<22}{r['cost']:>7.2f}{r['price_ex_vat']:>8.2f}"
              f"{r['food_cost_pct']:>7.1f}  {r['status']:<6}  {r['suggested_price']:.2f}")
