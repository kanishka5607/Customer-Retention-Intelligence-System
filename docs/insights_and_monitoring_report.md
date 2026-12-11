# Customer Insights and Model Monitoring Report

## Behavior insights (all 7,043 customers)
- Month-to-month churn falls with tenure (51.4% at 0-12 months to 26.0% at 49-72); one-year contracts stay at 8-13% and two-year at 0-3%.
- Without tech support: DSL 27.8% vs 9.7% with it; fiber optic 49.4% vs 22.6% with it.
- K-Means (4 segments, built without the churn label; silhouette about 0.34 for all k from 2 to 6, so groups are a convenient description, not natural clusters):

| Segment | Customers | Avg tenure | Avg charge | Month-to-month | Fiber | Churn |
|---|---|---|---|---|---|---|
| 0 Mid-price DSL, month-to-month | 1,479 | 18.0 | 49.8 | 77.8% | 0% | 28.0% |
| 1 New fiber, month-to-month | 1,908 | 17.6 | 84.8 | 95.2% | 100% | 56.4% |
| 2 Loyal, high-spend | 2,110 | 57.1 | 89.0 | 17.9% | 56.3% | 12.4% |
| 3 Low-cost basic | 1,546 | 30.7 | 21.2 | 34.3% | 0% | 7.5% |

- Segment 1 holds about 27% of customers and about 58% of all churners.

## Monitoring
- Method: Population Stability Index (below 0.1 stable, 0.1 to 0.25 moderate, above 0.25 significant; rule-of-thumb cut-offs), missing-value rates, prediction shift, and recall when labels exist.
- Normal batch: all PSI about 0.01, no alerts. Recall 0.941 vs 0.892 is within sampling noise for about 190 churners per batch.
- SIMULATED drift (prices +25%, more month-to-month, 5% blank TotalCharges): MonthlyCharges PSI 1.09 and a missing-value alert; Contract (0.220) and prediction PSI (0.245) just below the alert line.
- Drift can be detected without labels; a performance drop can only be confirmed once real churn outcomes arrive.

## Limitations
- Drift was simulated by us; no real time-series data exists in this dataset.
- Segment and pivot findings are associations, not causes.
