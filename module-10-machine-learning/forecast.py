"""Module 10 lab: forecasting covers and spotting odd prices.

Part A predicts how many of each item a branch will sell tomorrow, so the kitchen preps the
right amount. A model is only useful if it beats a simple rule, so we measure both.
Part B flags purchase prices that are far from normal (a supplier error, or a price jump).
"""

from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression

DATA_DIR = Path(__file__).resolve().parent.parent / "data"
TEST_DAYS = 60


def daily_units(branch, menu_code):
    """Given: a DataFrame with columns date (datetime) and qty for one branch and item."""
    s = pd.read_csv(DATA_DIR / "sales_daily.csv", parse_dates=["date"])
    s = s[(s["branch"] == branch) & (s["menu_code"] == menu_code)]
    return s[["date", "qty"]].sort_values("date").reset_index(drop=True)


# Part A, step 1: features -------------------------------------------------------------

def make_features(df):
    """Add model inputs to a copy of df:
    - day_index: 0 for the first date, 1 for the next, ... (captures the trend)
    - one column per weekday named dow_0 .. dow_6 (Monday = 0), holding 1 or 0
    - month_sin and month_cos: sin and cos of 2*pi*day_of_year/365 (captures the season)
    - lag_7: qty on the same weekday last week (NaN for the first 7 rows)
    """
    # TODO: your code here
    raise NotImplementedError


FEATURES = ["day_index"] + [f"dow_{i}" for i in range(7)] + ["month_sin", "month_cos", "lag_7"]


# Part A, step 2: split, baseline, model ----------------------------------------------------

def split(df, test_days=TEST_DAYS):
    """Drop rows with missing lag_7, then return (train, test) where test is the LAST test_days
    rows. Never shuffle time series: the model must not learn from the future."""
    # TODO: your code here
    raise NotImplementedError


def mae(actual, predicted):
    """Mean absolute error: the average size of the miss, in units."""
    # TODO: your code here
    raise NotImplementedError


def baseline_mae(test):
    """The simple rule a manager uses: 'same as last week'. Its MAE on the test rows."""
    # TODO: your code here
    raise NotImplementedError


def train_and_score(train, test):
    """Fit sklearn LinearRegression on FEATURES -> qty using train. Return (model, test MAE)."""
    # TODO: your code here
    raise NotImplementedError


def prep_quantity(forecast_units, grams_per_unit, safety_pct=10):
    """Grams to prep: forecast * grams per unit, plus a safety margin, rounded UP to the next 100 g.

    Round the grams to 2 decimals before rounding up: 100 * 120 * 1.1 is 13200.000000000002 in
    floating point, which would wrongly round up to 13300.
    """
    # TODO: your code here
    raise NotImplementedError


# Part B: anomalies -------------------------------------------------------------------------

def price_anomalies(z_limit=3.0, baseline_months=3):
    """Flag purchase lines whose price is unusual for that ingredient.

    For each ingredient, take the mean and standard deviation of pack_price_usd over the first
    baseline_months months (Jan..Mar when 3). A line's z-score is (price - mean) / std.
    Return the purchase rows with abs(z) > z_limit, with a new column z (2 decimals),
    sorted by date then ingredient_code.
    """
    # TODO: your code here
    raise NotImplementedError


if __name__ == "__main__":
    df = make_features(daily_units("BR-MAL", "MNU-03"))
    train, test = split(df)
    model, score = train_and_score(train, test)
    print(f"baseline MAE {baseline_mae(test):.1f} units, model MAE {score:.1f} units")
    odd = price_anomalies()
    print(odd.groupby("ingredient_code").size().sort_values(ascending=False).head())
