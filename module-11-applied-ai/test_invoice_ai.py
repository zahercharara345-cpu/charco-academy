import json
from pathlib import Path

import pytest

import invoice_ai as ai

HERE = Path(__file__).resolve().parent


@pytest.fixture(scope="module")
def catalog():
    return ai.load_catalog()


def out(name):
    return (HERE / "model_outputs" / name).read_text()


def test_redact():
    text = (HERE / "invoices" / "inv_001.txt").read_text()
    clean = ai.redact(text)
    assert "[PHONE]" in clean and "[EMAIL]" in clean and "[IBAN]" in clean
    assert "70 123 456" not in clean and "freshfarm" not in clean and "0019 0122" not in clean
    assert "FF-2026-0912" in clean and "56.60" in clean and "14/09/2026" in clean  # business data kept
    assert "[PHONE]" in ai.redact("call Rami on 03 555 777")


def test_build_prompt(catalog):
    text = (HERE / "invoices" / "inv_001.txt").read_text()
    p = ai.build_prompt(text, [c["name"] for c in catalog.values()])
    assert "<invoice>" in p and "</invoice>" in p and "<our_items>" in p
    assert "Halloumi" in p and "Tomatos red" in p
    assert "orders@freshfarm.example" not in p
    assert "JSON" in p and "guess" in p


def test_extract_json_plain_and_fenced():
    assert ai.extract_json(out("inv_001.json"))["invoice_no"] == "FF-2026-0912"
    assert ai.extract_json(out("inv_002.json"))["total"] == 278.32


@pytest.mark.parametrize("raw", ["Sorry, I cannot read this.", "```json\n{broken\n```", "[1, 2]"])
def test_extract_json_refuses_bad_answers(raw):
    with pytest.raises(ValueError):
        ai.extract_json(raw)


def test_validate_good_invoice():
    assert ai.validate_invoice(ai.extract_json(out("inv_001.json"))) == []


def test_validate_catches_problems():
    data = ai.extract_json(out("inv_003.json"))
    assert ai.validate_invoice(data) == ["line 2: bad qty", "lines do not add up to total"]
    bad = json.loads(out("inv_001.json"))
    bad["lines"][0]["amount"] = 20.00
    assert ai.validate_invoice(bad) == ["line 1: amount does not match qty x price",
                                        "lines do not add up to total"]
    assert ai.validate_invoice({"supplier": "x"})[0] == "missing invoice_no"


def test_match_score():
    assert ai.match_score("Iceberg lettuce", "Iceberg lettuce") == 1.0
    assert ai.match_score("Peppers mixed (bell)", "Bell pepper") > 0.9
    assert ai.match_score("Napkins", "Tomato") < 0.5


@pytest.mark.parametrize("desc, code", [("Tomatos red", "ING-009"), ("Onions yellow", "ING-010"),
                                         ("Mozarella grated 2kg bag", "ING-007"),
                                         ("Burger buns bag of 8", "ING-002"), ("Napkins", None)])
def test_match_item(catalog, desc, code):
    assert ai.match_item(desc, catalog)[0] == code


def test_review_outcomes(catalog):
    assert ai.review(out("inv_001.json"), catalog)["status"] == "auto_post"
    r2 = ai.review(out("inv_002.json"), catalog)
    assert r2["status"] == "needs_review"
    assert "unmatched: Beef patties box/40" in r2["problems"]   # fuzzy matching has limits
    r3 = ai.review(out("inv_003.json"), catalog)
    assert "price +35.0%: Halloumi cheese block 1kg" in r3["problems"]
    assert r3["lines"][0]["code"] == "ING-017"
    assert ai.review("no json here", catalog)["status"] == "rejected"


def test_estimate_cost():
    assert ai.estimate_cost_usd(2_000, 500) == 0.018
    assert ai.estimate_cost_usd(10_000, 2_000, 0.10, 0.50) == 0.002
