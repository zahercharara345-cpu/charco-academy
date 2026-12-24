import pytest

import bom


@pytest.fixture
def tree():
    return bom.load_bom_tree()


def test_raw_code_explodes_to_itself(tree):
    assert bom.explode("ING-001", 3, tree) == {"ING-001": 3}


def test_one_level(tree):
    assert bom.explode("SR-GRL", 100, tree) == {"ING-GARLIC": 25, "ING-OIL-SUNFLOWER": 60, "ING-LEMON": 15}


def test_full_explosion(tree):
    needs = bom.explode("MNU-09", 1, tree)
    assert needs["ING-004"] == pytest.approx(132)
    assert needs["ING-SPICE-PAPRIKA"] == pytest.approx(5.5)
    assert needs["ING-SPICE-SALT"] == pytest.approx(2.2)
    assert needs["ING-021"] == 1
    assert "SR-FAJ" not in needs and "SR-SPC" not in needs
    assert len(needs) == 11


def test_explosion_scales(tree):
    assert bom.explode("MNU-09", 10, tree)["ING-004"] == pytest.approx(1320)


def test_cycle_is_caught():
    bad = {"A": [("B", 1)], "B": [("C", 1)], "C": [("A", 1)]}
    with pytest.raises(ValueError, match="cycle"):
        bom.explode("A", 1, bad)


def test_requirements_for_orders(tree):
    needs = bom.requirements_for_orders({"MNU-09": 2, "SR-FAJ": 1000}, tree)
    assert needs["ING-004"] == pytest.approx(2 * 132 + 600)


def test_depth(tree):
    assert bom.depth("ING-001", tree) == 0
    assert bom.depth("SR-GRL", tree) == 1
    assert bom.depth("MNU-09", tree) == 3


def test_pick_list_order():
    assert bom.pick_list({"B": 5, "A": 5, "C": 9}) == [("C", 9), ("A", 5), ("B", 5)]


@pytest.mark.parametrize("target, idx", [("ING-001", 0), ("ING-010", 3), ("ING-021", 5), ("ING-999", -1)])
def test_binary_search(target, idx):
    codes = ["ING-001", "ING-004", "ING-008", "ING-010", "ING-019", "ING-021"]
    assert bom.binary_search(codes, target) == idx


def test_binary_search_empty():
    assert bom.binary_search([], "X") == -1


def test_where_used(tree):
    assert bom.where_used("ING-SPICE-CUMIN", tree) == ["MNU-09", "SR-FAJ", "SR-SPC"]
