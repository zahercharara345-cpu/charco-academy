# Module 11 lab: an AI invoice reader you can trust

A language model reads supplier invoices. You build everything around it that makes it safe: redaction, a strict output format, number checks, item matching, price alerts and a review queue. The tests use saved model answers, so no API key is needed. `read_with_claude.py` is an optional real call.

## How to work

Open invoice_ai.py and fill in every part marked `TODO`, top to bottom. After each step run:

```
cd module-11-applied-ai
pytest -q
```

| Step | What you write | What you practise |
| --- | --- | --- |
| 1 | `redact`, `build_prompt` | Privacy, prompt design |
| 2 | `extract_json`, `validate_invoice` | Never trusting model output |
| 3 | `match_score`, `match_item` | Fuzzy matching |
| 4 | `price_change_pct`, `review`, `estimate_cost_usd` | Human-in-the-loop, cost |

## Hand in

1. All tests pass.
2. A `NOTES.md` file in this folder. In NOTES.md, explain why 'Beef patties box/40' is not matched and how a supplier alias table (as in the real ERP) would fix it.
3. One bug you hit and how you found it.
