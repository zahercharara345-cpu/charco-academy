"""Generate the made-up sample data for the fictional chain "Submarino Foods".

Every number here is invented for teaching. None of it is real business data.

Run:  python scripts/generate_sample_data.py
Writes CSV files into the data/ folder.
"""

import csv
import math
import random
from datetime import date, timedelta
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
    ("ING-023", "Jalapeno slices", "3 kg jar", 3000, "g", 12.60, 100),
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


BRANCHES = [
    ("BR-HAR", "Harbour", 1.00),
    ("BR-OLD", "Old Town", 0.80),
    ("BR-MAL", "Mall", 1.25),
]
START = date(2026, 1, 1)
DAYS = 365

# item popularity (average units per day at a 1.0 branch)
POPULARITY = {"MNU-01": 38, "MNU-02": 30, "MNU-03": 42, "MNU-04": 18,
              "MNU-05": 14, "MNU-06": 26, "MNU-07": 85, "MNU-08": 70}
WEEKDAY_FACTOR = [0.85, 0.85, 0.9, 0.95, 1.2, 1.35, 1.1]  # Mon..Sun

# module 3: parent, child, quantity of child per 1 unit of parent
BOM_TREE = [
    # a menu item can use sub-recipes, which can use other sub-recipes
    ("MNU-09", "ING-001", 1), ("MNU-09", "SR-FAJ", 220), ("MNU-09", "SR-GRL", 30),
    ("MNU-09", "ING-021", 1),
    ("SR-FAJ", "ING-004", 0.60), ("SR-FAJ", "ING-019", 0.20), ("SR-FAJ", "ING-010", 0.15),
    ("SR-FAJ", "SR-SPC", 0.05),
    ("SR-SPC", "ING-SPICE-PAPRIKA", 0.5), ("SR-SPC", "ING-SPICE-CUMIN", 0.3),
    ("SR-SPC", "ING-SPICE-SALT", 0.2),
    ("SR-GRL", "ING-GARLIC", 0.25), ("SR-GRL", "ING-OIL-SUNFLOWER", 0.6),
    ("SR-GRL", "ING-LEMON", 0.15),
]

ROLES = [("Cook", 4.0), ("Cashier", 3.2), ("Server", 3.0), ("Kitchen helper", 2.8),
         ("Shift supervisor", 5.0)]


def gen_sales(rng):
    rows = []
    for d in range(DAYS):
        day = START + timedelta(days=d)
        season = 1 + 0.15 * math.sin(2 * math.pi * (d - 120) / 365)  # summer peak
        trend = 1 + 0.10 * d / DAYS
        for code, _name, size in BRANCHES:
            wk = WEEKDAY_FACTOR[day.weekday()]
            if code == "BR-MAL" and day.weekday() >= 5:
                wk *= 1.25  # planted: mall weekends are much busier
            for item, base in POPULARITY.items():
                mean = base * size * wk * season * trend
                qty = max(0, int(rng.gauss(mean, mean * 0.12)))
                rows.append((day.isoformat(), code, item, qty))
    return rows


def gen_purchases(rng):
    prices = {r[0]: r[5] for r in INGREDIENTS}
    rows = []
    n = 0
    for d in range(0, DAYS, 7):  # weekly deliveries
        day = START + timedelta(days=d)
        for code, _name, size in BRANCHES:
            for ing, _n, _u, _ps, _bu, _p, _y in INGREDIENTS:
                price = prices[ing] * (1 + rng.uniform(-0.03, 0.03))
                supplier = "SUP-FRESH" if ing in ("ING-008", "ING-009", "ING-010", "ING-018",
                                                  "ING-019") else "SUP-MAIN"
                if ing == "ING-017" and day >= date(2026, 7, 1):
                    price *= 1.35  # planted: halloumi price jump from July
                    supplier = "SUP-DAIRY"
                elif ing == "ING-017":
                    supplier = "SUP-DAIRY"
                packs = max(1, int(rng.gauss(4 * size, 1)))
                n += 1
                rows.append((f"PO-{n:05d}", day.isoformat(), code, supplier, ing, packs,
                             round(price, 2)))
    return rows


def gen_staff_and_shifts(rng):
    staff, shifts = [], []
    eid = 0
    for code, _name, size in BRANCHES:
        headcount = int(10 * size) + 2 + (3 if code == "BR-OLD" else 0)  # planted: overstaffed
        for i in range(headcount):
            eid += 1
            role, rate = ROLES[i % len(ROLES)]
            hire = START - timedelta(days=rng.randint(30, 1500))
            commute_km = round(rng.uniform(1, 25), 1)
            training_hours = rng.choice([0, 4, 8, 16, 24])
            # attrition risk drivers (made up): long commute, low training, Old Town overtime
            risk = 0.15 + 0.012 * commute_km - 0.006 * training_hours
            if code == "BR-OLD":
                risk += 0.15
            left = rng.random() < max(0.02, min(0.9, risk))
            leave = (START + timedelta(days=rng.randint(60, DAYS - 1))) if left else None
            staff.append((f"EMP-{eid:03d}", code, role, rate, hire.isoformat(),
                          leave.isoformat() if leave else "", commute_km, training_hours))
            for d in range(DAYS):
                day = START + timedelta(days=d)
                if leave and day > leave:
                    break
                if day.weekday() == (eid % 7):
                    continue  # weekly day off
                hours = 8.0
                if code == "BR-OLD" and role in ("Cook", "Kitchen helper"):
                    hours += rng.choice([0, 1, 2, 3, 4])  # planted overtime
                elif rng.random() < 0.15:
                    hours += rng.choice([1, 2])
                if rng.random() < 0.03:
                    continue  # absence
                shifts.append((day.isoformat(), code, f"EMP-{eid:03d}", hours))
    return staff, shifts


def gen_staff_history(rng, n=600):
    """Past and present employees over 5 years, for the attrition model in module 12.

    Made-up drivers: long commute, little training, many overtime hours, low pay vs role
    and the Old Town branch raise the chance of leaving within 12 months.
    """
    rows = []
    for i in range(1, n + 1):
        branch = rng.choice([b[0] for b in BRANCHES])
        role, base_rate = rng.choice(ROLES)
        rate = round(base_rate * rng.uniform(0.85, 1.2), 2)
        commute = round(rng.uniform(1, 30), 1)
        training = rng.choice([0, 4, 8, 16, 24, 40])
        overtime = round(max(0, rng.gauss(18 if branch == "BR-OLD" else 8, 6)), 1)
        z = (-1.6 + 0.06 * commute - 0.05 * training + 0.07 * overtime
             - 2.0 * (rate / base_rate - 1) + (0.5 if branch == "BR-OLD" else 0))
        p = 1 / (1 + math.exp(-z))
        left = 1 if rng.random() < p else 0
        rows.append((f"H-{i:04d}", branch, role, rate, commute, training, overtime, left))
    return rows


def main():
    DATA_DIR.mkdir(exist_ok=True)
    rng = random.Random(2026)
    write_csv(
        "ingredients.csv",
        ["code", "name", "purchase_unit", "pack_size", "base_unit", "pack_price_usd", "yield_pct"],
        INGREDIENTS,
    )
    write_csv("menu_items.csv", ["code", "name", "category", "price_incl_vat_usd"], MENU)
    write_csv("recipe_lines.csv", ["menu_code", "ingredient_code", "qty_base_units"], RECIPE_LINES)
    write_csv("branches.csv", ["code", "name", "size_factor"], BRANCHES)
    write_csv("bom_tree.csv", ["parent_code", "child_code", "qty_per_unit"], BOM_TREE)
    write_csv("sales_daily.csv", ["date", "branch", "menu_code", "qty"], gen_sales(rng))
    write_csv("purchases.csv", ["po_number", "date", "branch", "supplier", "ingredient_code",
                                "packs", "pack_price_usd"], gen_purchases(rng))
    staff, shifts = gen_staff_and_shifts(rng)
    write_csv("staff.csv", ["employee_id", "branch", "role", "hourly_rate_usd", "hire_date",
                            "leave_date", "commute_km", "training_hours"], staff)
    write_csv("staff_history.csv", ["employee_id", "branch", "role", "hourly_rate_usd",
                                    "commute_km", "training_hours", "monthly_overtime_hours",
                                    "left_within_12m"], gen_staff_history(rng))
    write_csv("shifts.csv", ["date", "branch", "employee_id", "hours"], shifts)


if __name__ == "__main__":
    main()
