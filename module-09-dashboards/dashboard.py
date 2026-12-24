"""Module 9 lab: a branch P&L dashboard with pandas.

Owners ask the same questions every month: how much did each branch sell, what did the food
and the staff cost, and is prime cost (food + labour) under control? You answer them from the
sample data and draw the charts a manager would look at.
"""

from pathlib import Path

import pandas as pd

DATA_DIR = Path(__file__).resolve().parent.parent / "data"
VAT_RATE = 0.11
OVERTIME_AFTER_HOURS = 8.0
OVERTIME_RATE = 1.5


def read(name):
    """Given: read a CSV from the data folder."""
    return pd.read_csv(DATA_DIR / name)


# Step 1: cleaning and joining ------------------------------------------------------

def sales_with_revenue():
    """Sales rows with three new columns:
    month ("2026-01"), price_ex_vat (menu price / 1.11) and revenue (qty * price_ex_vat).
    """
    # TODO: your code here
    raise NotImplementedError


def recipe_costs():
    """Theoretical cost per menu item as a Series indexed by menu code.

    cost = sum(qty * pack_price / pack_size / (yield_pct / 100)) over the recipe lines.
    """
    # TODO: your code here
    raise NotImplementedError


def labour_cost():
    """Labour cost per branch and month: DataFrame with columns branch, month, hours, labour_cost.

    Hours above 8 in one shift are paid at 1.5 x the hourly rate.
    """
    # TODO: your code here
    raise NotImplementedError


# Step 2: the monthly P&L ------------------------------------------------------------

def monthly_pnl():
    """One row per branch and month with columns:
    branch, month, revenue, food_cost, labour_cost, food_pct, labour_pct, prime_pct.
    Percentages are of revenue, rounded to 1 decimal. Money rounded to 2 decimals.
    Sorted by branch, then month.
    """
    # TODO: your code here
    raise NotImplementedError


def weekday_profile():
    """Average daily revenue per branch for each weekday.

    DataFrame indexed by weekday name (Monday..Sunday, in that order), one column per branch,
    rounded to 2 decimals.
    """
    # TODO: your code here
    raise NotImplementedError


def flag_months(pnl, prime_limit=55.0):
    """Rows of pnl whose prime_pct is above prime_limit, worst first."""
    # TODO: your code here
    raise NotImplementedError


# Step 3: charts ---------------------------------------------------------------------------

def save_charts(folder=Path(__file__).resolve().parent / "charts"):
    """Given (read it!): draws two charts with matplotlib and returns the file paths.

    1. A line chart of monthly revenue per branch.
    2. A bar chart of prime cost % per branch for the last month, with a line at the limit.
    """
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    folder.mkdir(exist_ok=True)
    pnl = monthly_pnl()
    paths = []

    fig, ax = plt.subplots(figsize=(8, 4))
    for branch, part in pnl.groupby("branch"):
        ax.plot(part["month"], part["revenue"], marker="o", label=branch)
    ax.set_title("Monthly revenue without VAT (USD)")
    ax.tick_params(axis="x", rotation=45)
    ax.legend()
    fig.tight_layout()
    paths.append(folder / "revenue_by_month.png")
    fig.savefig(paths[-1])
    plt.close(fig)

    last = pnl[pnl["month"] == pnl["month"].max()]
    fig, ax = plt.subplots(figsize=(6, 4))
    ax.bar(last["branch"], last["prime_pct"])
    ax.axhline(55, linestyle="--")
    ax.set_title(f"Prime cost % in {last['month'].iloc[0]}")
    fig.tight_layout()
    paths.append(folder / "prime_cost_last_month.png")
    fig.savefig(paths[-1])
    plt.close(fig)
    return paths


if __name__ == "__main__":
    pnl = monthly_pnl()
    print(pnl.groupby("branch")[["revenue", "food_cost", "labour_cost"]].sum().round(0))
    print(flag_months(pnl).head())
    print(save_charts())
