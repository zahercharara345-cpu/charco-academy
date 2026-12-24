# Module 10 lab: forecasting and anomaly detection

Predict tomorrow's sales so the kitchen preps the right amount, prove the model beats the manager's 'same as last week' rule, and flag unusual purchase prices.

## How to work

Open forecast.py and fill in every part marked `TODO`, top to bottom. After each step run:

```
cd module-10-machine-learning
pytest -q
```

| Step | What you write | What you practise |
| --- | --- | --- |
| A1 | `make_features` | Feature engineering for time series |
| A2 | `split`, `mae`, `baseline_mae`, `train_and_score`, `prep_quantity` | Train/test split in time, baselines, linear regression |
| B | `price_anomalies` | z-scores, anomaly detection |

## Hand in

1. All tests pass.
2. A `NOTES.md` file in this folder. In NOTES.md, report baseline vs model error in units and what that means in grams of chicken per day.
3. One bug you hit and how you found it.
