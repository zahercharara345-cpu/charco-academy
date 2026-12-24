# Module 5 lab: stock ledger with weighted average cost

Build the heart of an inventory system: an append-only ledger where stock is never edited, mistakes are reversed, and the weighted average cost (WAC) updates on each receipt.

## How to work

Open ledger.py and fill in every part marked `TODO`, top to bottom. After each step run:

```
cd module-05-stock-ledger
pytest -q
```

| Step | What you write | What you practise |
| --- | --- | --- |
| 1 | `on_hand`, `stock_value`, `wac` | Aggregating a ledger |
| 2 | `receive`, `issue`, `reverse` | Business rules, immutability, audit trail |
| 3 | `count_variance`, `post_count` | Physical counts vs book stock |

## Hand in

1. All tests pass.
2. A `NOTES.md` file in this folder. In NOTES.md, explain why the ERP never deletes a wrong movement.
3. One bug you hit and how you found it.
