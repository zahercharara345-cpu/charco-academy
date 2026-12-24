import pandas as pd
import pytest

import dashboard as d


@pytest.fixture(scope="module")
def pnl():
    return d.monthly_pnl()


def test_sales_with_revenue():
    s = d.sales_with_revenue()
    assert {"month", "price_ex_vat", "revenue"} <= set(s.columns)
    assert len(s) == len(d.read("sales_daily.csv"))
    row = s[s["menu_code"] == "MNU-01"].iloc[0]
    assert row["price_ex_vat"] == pytest.approx(7.50 / 1.11)
    assert row["revenue"] == pytest.approx(row["qty"] * 7.50 / 1.11)
    assert row["month"] == row["date"][:7]


def test_recipe_costs():
    c = d.recipe_costs()
    assert c["MNU-01"] == pytest.approx(1.8409, abs=1e-3)
    assert c["MNU-05"] == pytest.approx(2.3203, abs=1e-3)
    assert len(c) == 8


def test_labour_cost_pays_overtime():
    lab = d.labour_cost()
    assert list(lab.columns) == ["branch", "month", "hours", "labour_cost"]
    shifts = d.read("shifts.csv").merge(d.read("staff.csv"), on=["employee_id", "branch"])
    jan = shifts[(shifts["branch"] == "BR-OLD") & shifts["date"].str.startswith("2026-01")]
    straight = (jan["hours"] * jan["hourly_rate_usd"]).sum()
    got = lab[(lab["branch"] == "BR-OLD") & (lab["month"] == "2026-01")]["labour_cost"].iloc[0]
    assert got > straight  # overtime premium was added
    extra = ((jan["hours"] - 8).clip(lower=0) * jan["hourly_rate_usd"] * 0.5).sum()
    assert got == pytest.approx(straight + extra, rel=1e-6)


def test_pnl_shape_and_totals(pnl):
    assert list(pnl.columns) == ["branch", "month", "revenue", "food_cost", "labour_cost",
                                 "food_pct", "labour_pct", "prime_pct"]
    assert len(pnl) == 36
    assert pnl["revenue"].sum() == pytest.approx(d.sales_with_revenue()["revenue"].sum(), abs=1)
    first = pnl.iloc[0]
    assert (first["branch"], first["month"]) == ("BR-HAR", "2026-01")
    assert first["prime_pct"] == pytest.approx(first["food_pct"] + first["labour_pct"], abs=0.11)


def test_planted_problem_old_town_labour(pnl):
    labour = pnl.groupby("branch")["labour_pct"].mean()
    assert labour.idxmax() == "BR-OLD"


def test_weekday_profile():
    w = d.weekday_profile()
    assert list(w.index) == ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    assert list(w.columns) == ["BR-HAR", "BR-MAL", "BR-OLD"]
    assert w["BR-MAL"].idxmax() == "Saturday"


def test_flag_months(pnl):
    flagged = d.flag_months(pnl)
    assert (flagged["prime_pct"] > 55).all()
    assert flagged["prime_pct"].is_monotonic_decreasing
    assert flagged.iloc[0]["branch"] == "BR-OLD"
    assert len(d.flag_months(pnl, prime_limit=100)) == 0


def test_charts(tmp_path):
    pytest.importorskip("matplotlib")
    paths = d.save_charts(tmp_path)
    assert all(p.exists() and p.stat().st_size > 1000 for p in paths)
