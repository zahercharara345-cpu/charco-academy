"""Automatic checks for the Module 2 lab. Run with:  pytest -q

Each test is one step of the lab. Make them pass one at a time, top to bottom.
"""

import pytest

import recipe_cost as rc


# Step 1: money basics -------------------------------------------------------

def test_lbp_to_usd():
    assert rc.lbp_to_usd(450_000, 90_000) == 5.0


def test_lbp_to_usd_rejects_bad_rate():
    with pytest.raises(ValueError):
        rc.lbp_to_usd(100, 0)


def test_unit_cost_per_patty():
    # a box of 40 patties costs 52.00 USD
    assert rc.unit_cost(52.00, 40) == pytest.approx(1.30)


def test_unit_cost_rejects_zero_pack():
    with pytest.raises(ValueError):
        rc.unit_cost(10, 0)


# Step 2: yield ----------------------------------------------------------------

def test_usable_cost_with_yield():
    # chicken: 0.0055 USD per gram bought, but only 85% is usable after trimming
    assert rc.usable_unit_cost(0.0055, 85) == pytest.approx(0.006471, abs=1e-6)


def test_full_yield_changes_nothing():
    assert rc.usable_unit_cost(0.25, 100) == pytest.approx(0.25)


@pytest.mark.parametrize("bad", [0, -5, 120])
def test_yield_must_be_a_real_percentage(bad):
    with pytest.raises(ValueError):
        rc.usable_unit_cost(1.0, bad)


def test_line_cost():
    # 120 g of chicken at 0.0055 USD/g with 85% yield
    assert rc.line_cost(120, 0.0055, 85) == pytest.approx(0.7765, abs=1e-4)


# Step 3: price and food cost % ----------------------------------------------

def test_price_ex_vat():
    assert rc.price_ex_vat(7.50) == pytest.approx(6.7568, abs=1e-4)


def test_food_cost_pct():
    assert rc.food_cost_pct(1.84, 6.76) == 27.2


@pytest.mark.parametrize("pct, expected", [(25.0, "GREEN"), (30.0, "GREEN"), (32.2, "AMBER"),
                                            (35.0, "AMBER"), (35.1, "RED")])
def test_cost_status(pct, expected):
    assert rc.cost_status(pct) == expected


def test_suggested_price_rounds_up_to_quarter():
    # 1.84 cost at 30% target -> 6.13 ex VAT -> 6.81 incl 11% VAT -> 7.00
    assert rc.suggested_price(1.84) == 7.00


# Step 4: reading the sample data ----------------------------------------------

def test_load_ingredients():
    ing = rc.load_ingredients()
    assert len(ing) == 23
    assert ing["ING-003"]["cost_per_unit"] == pytest.approx(1.30)
    assert ing["ING-004"]["yield_pct"] == 85


def test_load_recipes():
    recipes = rc.load_recipes()
    assert len(recipes) == 8
    assert ("ING-003", 1.0) in recipes["MNU-01"]


# Step 5: recipe cost --------------------------------------------------------

def test_recipe_cost_classic_burger():
    cost = rc.recipe_cost(rc.load_recipes()["MNU-01"], rc.load_ingredients())
    assert cost == pytest.approx(1.8409, abs=1e-3)


def test_recipe_cost_unknown_ingredient():
    with pytest.raises(KeyError):
        rc.recipe_cost([("ING-999", 10)], rc.load_ingredients())


# Step 6: the menu report ------------------------------------------------------

def test_menu_report_worst_item_first():
    report = rc.menu_report(rc.load_menu(), rc.load_recipes(), rc.load_ingredients())
    assert len(report) == 8
    worst = report[0]
    assert worst["code"] == "MNU-05"
    assert worst["status"] == "RED"
    pcts = [r["food_cost_pct"] for r in report]
    assert pcts == sorted(pcts, reverse=True)
