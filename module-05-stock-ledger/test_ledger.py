import dataclasses

import pytest

from ledger import StockLedger

CHICKEN = "ING-004"


@pytest.fixture
def led():
    s = StockLedger()
    s.receive(CHICKEN, 5000, 0.0055)   # 5 kg at 27.50
    s.receive(CHICKEN, 5000, 0.0065)   # 5 kg at 32.50 (price went up)
    return s


def test_empty_item():
    s = StockLedger()
    assert s.on_hand("X") == 0 and s.stock_value("X") == 0 and s.wac("X") == 0.0


def test_wac_after_two_receipts(led):
    assert led.on_hand(CHICKEN) == 10000
    assert led.stock_value(CHICKEN) == pytest.approx(60.0)
    assert led.wac(CHICKEN) == pytest.approx(0.006)


def test_issue_uses_wac_and_keeps_it(led):
    m = led.issue(CHICKEN, 2000, "sales")
    assert m.qty == -2000 and m.unit_cost == pytest.approx(0.006)
    assert led.on_hand(CHICKEN) == 8000
    assert led.wac(CHICKEN) == pytest.approx(0.006)


def test_new_receipt_moves_wac(led):
    led.issue(CHICKEN, 8000, "sales")       # 2000 g left at 0.006
    led.receive(CHICKEN, 2000, 0.0080)
    assert led.wac(CHICKEN) == pytest.approx(0.007)


@pytest.mark.parametrize("qty, cost", [(0, 1), (-5, 1), (5, 0)])
def test_bad_receipts_refused(qty, cost):
    with pytest.raises(ValueError):
        StockLedger().receive("X", qty, cost)


def test_no_negative_stock(led):
    with pytest.raises(ValueError):
        led.issue(CHICKEN, 10001, "sales")


def test_issue_needs_reason(led):
    with pytest.raises(ValueError):
        led.issue(CHICKEN, 10, "")


def test_movements_cannot_be_changed(led):
    m = led.movements[0]
    with pytest.raises(dataclasses.FrozenInstanceError):
        m.qty = 1
    assert isinstance(led.movements, tuple)


def test_reversal_undoes_a_wrong_receipt(led):
    wrong = led.receive(CHICKEN, 50000, 0.0055)   # typed 50 kg instead of 5 kg
    r = led.reverse(wrong.id, "typo: 50 kg instead of 5 kg")
    assert r.kind == "reversal" and r.reverses == wrong.id and r.qty == -50000
    assert led.on_hand(CHICKEN) == 10000
    assert led.wac(CHICKEN) == pytest.approx(0.006)
    assert len(led.movements) == 4   # history kept: nothing deleted


def test_reversal_rules(led):
    with pytest.raises(ValueError):
        led.reverse(1, "")
    with pytest.raises(ValueError):
        led.reverse(999, "no such movement")
    r = led.reverse(1, "duplicate entry")
    with pytest.raises(ValueError):
        led.reverse(1, "again")
    with pytest.raises(ValueError):
        led.reverse(r.id, "reverse the reversal")


def test_count_variance(led):
    v = led.count_variance(CHICKEN, 9400)
    assert v == {"expected": 10000, "counted": 9400, "variance_qty": -600, "variance_usd": -3.6}


def test_post_count_loss_and_gain(led):
    m = led.post_count(CHICKEN, 9400)
    assert m.kind == "issue" and m.reason == "count loss"
    assert led.on_hand(CHICKEN) == 9400
    g = led.post_count(CHICKEN, 9500)
    assert g.kind == "receipt" and g.reason == "count gain"
    assert led.wac(CHICKEN) == pytest.approx(0.006)
    assert led.post_count(CHICKEN, 9500) is None
