# Module 9 lab: branch P&L dashboard

Turn a year of sales and shifts into the monthly P&L an owner reads: revenue, food cost, labour cost and prime cost per branch, plus weekday patterns and charts.

## How to work

Open dashboard.py and fill in every part marked `TODO`, top to bottom. After each step run:

```
cd module-09-dashboards
pytest -q
```

| Step | What you write | What you practise |
| --- | --- | --- |
| 1 | `sales_with_revenue`, `recipe_costs`, `labour_cost` | pandas merge, groupby, vector maths |
| 2 | `monthly_pnl`, `weekday_profile`, `flag_months` | KPIs, pivot tables, filtering |
| 3 | `save_charts` (given: read and run it) | matplotlib charts |

## Hand in

1. All tests pass.
2. A `NOTES.md` file in this folder. In NOTES.md, name the branch with a labour problem, show the numbers, and propose one action.
3. One bug you hit and how you found it.
