# Module 2 lab: recipe cost calculator

You will write a Python program that answers the question every kitchen manager asks: **what does this dish cost us, and is the price right?**

At the end, `python recipe_cost.py` prints a report like this, worst item first:

```
Item                     Cost   Price   FC %  Status  Suggest
Halloumi Sub             ....    ....   ....  RED     ....
...
```

## Steps

Open `recipe_cost.py`. Each function marked `TODO` is one step. After each step, run:

```
cd module-02-recipe-cost
pytest -q
```

Work top to bottom. Failing tests further down are normal until you reach them.

| Step | Functions | What you practise |
| --- | --- | --- |
| 1 | `lbp_to_usd`, `unit_cost` | Variables, arithmetic, `if`, raising errors |
| 2 | `usable_unit_cost`, `line_cost` | Yield %, calling one function from another |
| 3 | `price_ex_vat`, `food_cost_pct`, `cost_status`, `suggested_price` | VAT, percentages, `if/elif/else`, rounding up |
| 4 | `load_ingredients`, `load_recipes` | Files, CSV, dictionaries, lists, type conversion |
| 5 | `recipe_cost` | Loops, lookups, `KeyError` |
| 6 | `menu_report` | Building a list of dicts, sorting with `key=` |

## Hand in

1. All tests pass (`pytest -q` shows `23 passed`).
2. A file `NOTES.md` in this folder with:
    - the report output,
    - which item is the worst and two ways to fix it (price, portion, or ingredient),
    - one bug you hit and how you found it.

## Stretch goals (optional, not graded)

- Add `--target 28` as a command-line option with `argparse`.
- Use `decimal.Decimal` instead of floats and explain the difference.
- Write the report to `report.csv`.
