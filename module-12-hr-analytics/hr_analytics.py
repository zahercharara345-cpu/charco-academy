"""Module 12 lab: people analytics for a restaurant chain.

Labour is the second-biggest cost after food, and staff turnover is the biggest hidden cost
(every leaver means hiring, training and slower service). You measure labour productivity,
find overtime hot spots, and build a model that shows WHY people leave, so managers can act.

Ethics rule for this module: never use protected or personal attributes (age, gender,
religion, nationality, family status, health) as model inputs, and never use a model score
alone to decide about a person. The data here contains none of them, on purpose.
"""

from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

DATA_DIR = Path(__file__).resolve().parent.parent / "data"
VAT_RATE = 0.11
DRIVERS = ["commute_km", "training_hours", "monthly_overtime_hours", "pay_vs_role"]


def read(name):
    """Given: read a CSV from the data folder."""
    return pd.read_csv(DATA_DIR / name)


# Step 1: productivity --------------------------------------------------------------------

def sales_per_labour_hour():
    """SPLH per branch for the whole year: revenue without VAT / hours worked, 2 decimals.

    Return a Series indexed by branch code, highest first. A higher SPLH means each paid hour
    produces more sales.
    """
    # TODO: your code here
    raise NotImplementedError


def overtime_by_role():
    """Overtime hours (hours above 8 in a shift) per branch and role.

    DataFrame with columns branch, role, overtime_hours (1 decimal), shifts, overtime_share_pct
    (% of shifts with any overtime, 1 decimal). Sorted by overtime_hours, biggest first.
    """
    # TODO: your code here
    raise NotImplementedError


def turnover_rate():
    """2026 turnover % per branch from staff.csv: leavers in 2026 / headcount at 1 Jan 2026,
    1 decimal, as a Series indexed by branch code."""
    # TODO: your code here
    raise NotImplementedError


# Step 2: the attrition model --------------------------------------------------------------

def attrition_features():
    """From staff_history.csv build (X, y):
    - pay_vs_role = hourly_rate_usd / the average hourly rate of that role (2 decimals)
    - X = the DRIVERS columns plus one 0/1 column per branch named branch_<code>
    - y = left_within_12m
    Do not include employee_id, role or any personal attribute in X.
    """
    # TODO: your code here
    raise NotImplementedError


def train_attrition_model(X, y, seed=42):
    """Split 75/25 with stratify=y and random_state=seed, scale with StandardScaler (fit on the
    training part only), fit LogisticRegression, and return (model, scaler, test_auc).
    test_auc is roc_auc_score on the test part, 3 decimals."""
    # TODO: your code here
    raise NotImplementedError


def driver_table(model, columns):
    """Explain the model: DataFrame with columns feature, effect (the coefficient, 3 decimals)
    and direction ("raises risk" if effect > 0 else "lowers risk"), sorted by the size of the
    effect, biggest first. Because inputs were scaled, sizes can be compared."""
    # TODO: your code here
    raise NotImplementedError


def what_if(model, scaler, row, change):
    """Risk before and after a change for one employee row (a Series with X's columns).

    change is a dict like {"training_hours": 24}. Return (before, after) probabilities of leaving,
    3 decimals each. This is how a manager tests an action before taking it.
    """
    # TODO: your code here
    raise NotImplementedError


if __name__ == "__main__":
    print("SPLH\n", sales_per_labour_hour())
    print(overtime_by_role().head())
    print("turnover %\n", turnover_rate())
    X, y = attrition_features()
    model, scaler, auc = train_attrition_model(X, y)
    print("AUC", auc)
    print(driver_table(model, X.columns))
