import pandas as pd
import pytest

import hr_analytics as hr


def test_splh():
    s = hr.sales_per_labour_hour()
    assert list(s.index) == ["BR-MAL", "BR-HAR", "BR-OLD"]
    assert 10 < s.min() < s.max() < 40


def test_overtime_hot_spot():
    ot = hr.overtime_by_role()
    assert list(ot.columns) == ["branch", "role", "overtime_hours", "shifts", "overtime_share_pct"]
    top = ot.iloc[0]
    assert top["branch"] == "BR-OLD" and top["role"] == "Cook"
    assert top["overtime_share_pct"] > 50
    assert ot["overtime_hours"].is_monotonic_decreasing


def test_turnover_rate():
    t = hr.turnover_rate()
    staff = hr.read("staff.csv")
    old = staff[staff["branch"] == "BR-OLD"]
    expected = round(100 * old["leave_date"].fillna("").str.startswith("2026").sum() / len(old), 1)
    assert t["BR-OLD"] == expected
    assert t.idxmax() == "BR-OLD"


def test_features_are_clean():
    X, y = hr.attrition_features()
    assert len(X) == len(y) == 600
    for col in hr.DRIVERS + ["branch_BR-HAR", "branch_BR-MAL", "branch_BR-OLD"]:
        assert col in X.columns
    assert not {"employee_id", "role", "branch", "left_within_12m"} & set(X.columns)
    assert X["pay_vs_role"].between(0.7, 1.4).all()


def test_model_is_useful_and_explainable():
    X, y = hr.attrition_features()
    model, scaler, auc = hr.train_attrition_model(X, y)
    assert auc > 0.7
    drivers = hr.driver_table(model, X.columns)
    assert list(drivers.columns) == ["feature", "effect", "direction"]
    effects = dict(zip(drivers["feature"], drivers["effect"]))
    assert effects["training_hours"] < 0 and effects["commute_km"] > 0
    assert effects["monthly_overtime_hours"] > 0
    assert drivers["effect"].abs().is_monotonic_decreasing


def test_what_if_training_lowers_risk():
    X, y = hr.attrition_features()
    model, scaler, _ = hr.train_attrition_model(X, y)
    row = X.iloc[0].copy()
    row["training_hours"] = 0
    before, after = hr.what_if(model, scaler, row, {"training_hours": 40})
    assert 0 <= after < before <= 1
