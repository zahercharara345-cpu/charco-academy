# Module 12 lab: people analytics

Measure labour productivity, find overtime hot spots and turnover, and build an explainable model of why staff leave, with a what-if tool for managers.

## How to work

Open hr_analytics.py and fill in every part marked `TODO`, top to bottom. After each step run:

```
cd module-12-hr-analytics
pytest -q
```

| Step | What you write | What you practise |
| --- | --- | --- |
| 1 | `sales_per_labour_hour`, `overtime_by_role`, `turnover_rate` | Labour KPIs |
| 2 | `attrition_features`, `train_attrition_model` | Logistic regression, scaling, AUC |
| 3 | `driver_table`, `what_if` | Explaining a model, testing actions |

## Hand in

1. All tests pass.
2. A `NOTES.md` file in this folder. In NOTES.md, write a half-page memo to the Old Town manager: the problem, the evidence, and two actions with their expected effect. Read the ethics rule at the top of hr_analytics.py first.
3. One bug you hit and how you found it.
