"""Generate the made-up sample data for the fictional chain "Submarino Foods".

Every number here is invented for teaching. None of it is real business data.

Run:  python scripts/generate_sample_data.py
Writes CSV files into the data/ folder.
"""

import csv
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parent.parent / "data"

# code, name, purchase unit, pack size in base units, base unit, pack price USD, yield %
INGREDIENTS = [
    ("ING-001", "Sub bun 20cm", "bag of 12", 12, "pcs", 4.20, 100),
    ("ING-002", "Burger bun", "bag of 8", 8, "pcs", 2.80, 100),
    ("ING-003", "Beef patty 150g", "box of 40", 40, "pcs", 52.00, 100),
    ("ING-004", "Chicken breast", "5 kg box", 5000, "g", 27.50, 85),
    ("ING-005", "Turkey slices", "1 kg pack", 1000, "g", 11.40, 100),
    ("ING-006", "Cheddar slices", "pack of 84", 84, "pcs", 9.66, 100),
    ("ING-007", "Mozzarella grated", "2 kg bag", 2000, "g", 15.80, 100),
    ("ING-008", "Iceberg lettuce", "1 head", 600, "g", 1.10, 70),
    ("ING-009", "Tomato", "5 kg crate", 5000, "g", 6.00, 90),
    ("ING-010", "Onion", "10 kg sack", 10000, "g", 7.00, 88),
    ("ING-011", "Pickles", "3 kg jar", 3000, "g", 8.10, 100),
    ("ING-012", "Mayonnaise", "4 L tub", 4000, "ml", 9.20, 100),
    ("ING-013", "Garlic sauce", "2 kg tub", 2000, "g", 6.40, 100),
    ("ING-014", "BBQ sauce", "2 L bottle", 2000, "ml", 7.00, 100),
    ("ING-015", "Frozen fries", "2.5 kg bag", 2500, "g", 6.25, 95),
    ("ING-016", "Frying oil", "18 L tin", 18000, "ml", 34.20, 100),
    ("ING-017", "Halloumi", "1 kg block", 1000, "g", 16.00, 95),
    ("ING-018", "Mushroom", "2 kg box", 2000, "g", 6.80, 92),
    ("ING-019", "Bell pepper", "5 kg box", 5000, "g", 9.50, 80),
    ("ING-020", "Soft drink can", "tray of 24", 24, "pcs", 7.20, 100),
    ("ING-021", "Wrapping paper", "pack of 500", 500, "pcs", 6.00, 100),
    ("ING-022", "Takeaway box", "pack of 200", 200, "pcs", 16.00, 100),
]

# menu code, menu name, category, selling price incl. VAT USD
MENU = [
    ("MNU-01", "Classic Beef Burger", "Burgers", 7.50),
    ("MNU-02", "Cheese Burger", "Burgers", 8.00),
    ("MNU-03", "Chicken Sub", "Subs", 7.00),
    ("MNU-04", "Turkey Sub", "Subs", 6.50),
    ("MNU-05", "Halloumi Sub", "Subs", 6.00),
    ("MNU-06", "Chicken Fajita Sub", "Subs", 7.50),
    ("MNU-07", "Fries Regular", "Sides", 2.50),
    ("MNU-08", "Soft Drink", "Drinks", 1.50),
]

# menu code, ingredient code, quantity in base units
RECIPE_LINES = [
    ("MNU-01", "ING-002", 1), ("MNU-01", "ING-003", 1), ("MNU-01", "ING-008", 20),
    ("MNU-01", "ING-009", 30), ("MNU-01", "ING-011", 15), ("MNU-01", "ING-012", 20),
    ("MNU-01", "ING-021", 1),
    ("MNU-02", "ING-002", 1), ("MNU-02", "ING-003", 1), ("MNU-02", "ING-006", 2),
    ("MNU-02", "ING-008", 20), ("MNU-02", "ING-009", 30), ("MNU-02", "ING-012", 20),
    ("MNU-02", "ING-021", 1),
    ("MNU-03", "ING-001", 1), ("MNU-03", "ING-004", 120), ("MNU-03", "ING-008", 25),
    ("MNU-03", "ING-009", 30), ("MNU-03", "ING-013", 30), ("MNU-03", "ING-011", 15),
    ("MNU-03", "ING-021", 1),
    ("MNU-04", "ING-001", 1), ("MNU-04", "ING-005", 100), ("MNU-04", "ING-006", 2),
    ("MNU-04", "ING-008", 25), ("MNU-04", "ING-009", 30), ("MNU-04", "ING-012", 20),
    ("MNU-04", "ING-021", 1),
    ("MNU-05", "ING-001", 1), ("MNU-05", "ING-017", 110), ("MNU-05", "ING-009", 40),
    ("MNU-05", "ING-008", 20), ("MNU-05", "ING-021", 1),
    ("MNU-06", "ING-001", 1), ("MNU-06", "ING-004", 130), ("MNU-06", "ING-019", 50),
    ("MNU-06", "ING-010", 40), ("MNU-06", "ING-018", 40), ("MNU-06", "ING-007", 40),
    ("MNU-06", "ING-014", 25), ("MNU-06", "ING-021", 1),
    ("MNU-07", "ING-015", 180), ("MNU-07", "ING-016", 25), ("MNU-07", "ING-022", 1),
    ("MNU-08", "ING-020", 1),
]


def write_csv(name, header, rows):
    path = DATA_DIR / name
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(header)
        writer.writerows(rows)
    print(f"wrote {path.relative_to(DATA_DIR.parent)} ({len(rows)} rows)")


def main():
    DATA_DIR.mkdir(exist_ok=True)
    write_csv(
        "ingredients.csv",
        ["code", "name", "purchase_unit", "pack_size", "base_unit", "pack_price_usd", "yield_pct"],
        INGREDIENTS,
    )
    write_csv("menu_items.csv", ["code", "name", "category", "price_incl_vat_usd"], MENU)
    write_csv("recipe_lines.csv", ["menu_code", "ingredient_code", "qty_base_units"], RECIPE_LINES)


if __name__ == "__main__":
    main()
