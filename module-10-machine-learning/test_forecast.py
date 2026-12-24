import numpy as np
import pandas as pd
import pytest

import forecast as f


@pytest.fixture(scope="module")
def feats():
    return f.make_features(f.daily_units("BR-MAL", "MNU-03"))


def test_features(feats):
    for col in f.FEATURES:
        assert col in feats.columns, col
    assert feats["day_index"].iloc[0] == 0 and feats["day_index"].iloc[-1] == 364
    assert (feats[[f"dow_{i}" for i in range(7)]].sum(axis=1) == 1).all()
    jan1 = feats.iloc[0]
    assert jan1["dow_3"] == 1  # 1 Jan 2026 is a Thursday
    assert feats["lag_7"].isna().sum() == 7
    assert feats["lag_7"].iloc[7] == feats["qty"].iloc[0]
    assert feats["month_sin"].between(-1, 1).all()


def test_split_keeps_time_order(feats):
    train, test = f.split(feats)
    assert len(test) == 60 and len(train) == 365 - 7 - 60
    assert train["date"].max() < test["date"].min()
    assert not train["lag_7"].isna().any()


def test_mae():
    assert f.mae([10, 20, 30], [12, 18, 30]) == pytest.approx(4 / 3)


def test_model_beats_last_week(feats):
    train, test = f.split(feats)
    model, score = f.train_and_score(train, test)
    assert score < f.baseline_mae(test) * 0.9
    assert hasattr(model, "coef_") and len(model.coef_) == len(f.FEATURES)


@pytest.mark.parametrize("units, grams, safety, expected", [(100, 120, 10, 13200), (37, 120, 10, 4900),
                                                             (10, 50, 0, 500)])
def test_prep_quantity(units, grams, safety, expected):
    assert f.prep_quantity(units, grams, safety) == expected


def test_price_anomalies_find_the_halloumi_jump():
    odd = f.price_anomalies()
    assert "z" in odd.columns
    assert set(odd["ingredient_code"]) == {"ING-017"}
    assert odd["date"].min() >= pd.Timestamp("2026-07-01")
    assert (odd["z"] > 3).all()
