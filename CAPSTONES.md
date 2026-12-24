# Capstone projects

Pick one in week 11 and build it in weeks 13 and 14, on the sample data in this repo, in your own private copy. Reuse code from your labs.

## What every capstone must have

- A README that states the business question in one sentence and shows the result.
- Automatic tests for the rules that matter (at least 10).
- One screen, report or chart a branch manager could use without your help.
- A short section called "What could go wrong", about wrong data, privacy and wrong decisions.
- A 10-minute demo and pitch to a panel, with the money impact in USD.

## 1. Menu engineering advisor

Combine sales mix and recipe cost. Sort items into stars, plowhorses, puzzles and dogs (popularity vs profit per item), and suggest a price, portion or recipe change for each dog and plowhorse, with its food cost effect. Builds on modules 2, 4 and 9.

## 2. Smart purchasing assistant

Forecast each ingredient's use per branch for next week from sales history and recipes, then suggest an order that covers it with a safety margin, rounded to whole packs. Compare your order with what the branch actually bought. Builds on modules 3, 5 and 10.

## 3. Variance detective

Compare what each branch bought with what its sales and recipes should have used (remember yield), rank the gaps in USD, and separate likely causes: waste, theft risk, recipe drift or data errors. One branch and one ingredient stand out. Builds on modules 3, 5 and 10.

## 4. AI invoice and price watcher

Extend module 11: read several invoices, keep a supplier alias table so repeated names match, post clean ones, queue doubtful ones, and chart price changes per supplier over the year. Builds on modules 4, 9 and 11.

## 5. Labour planner

Predict sales per hour or per day, build a weekly shift plan against a labour cost target, and show overtime and turnover risk per branch. Follow the ethics rule in module 12. Builds on modules 9, 10 and 12.

## Grading (100 points)

| Area | Points |
| --- | --- |
| Works on the sample data, tests pass | 30 |
| Business value and correct F&B logic | 25 |
| Code quality and reuse | 15 |
| Analysis or model quality, honest limits | 15 |
| Demo, pitch and answers | 15 |

A capstone passes at 60 points, with at least 20 on "works" and 15 on "business value".
