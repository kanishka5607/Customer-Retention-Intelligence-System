# EDA Report

Analysis performed on the training set only (5,634 customers, stratified 80/20 split, random_state 42). Churn rate: 26.54% in both train and test.

## Key observations
- Contract type is the strongest pattern: churn is 42.7% for month-to-month, 11.1% for one-year and 2.9% for two-year contracts.
- Churn falls as tenure grows: 47.3% (0-12 months), 28.6% (13-24), 20.2% (25-48), 9.9% (49-72).
- Fiber optic customers churn more (42.1%) than DSL (18.7%) or no internet (7.2%).
- Electronic check users churn most (45.7%); automatic payment methods are lowest (14.9% to 16.2%).
- Customers without tech support (41.8%) or online security (41.9%) churn far more than those with them (15.2% and 14.4%).
- Seniors, customers without partners or dependents, and paperless-billing customers show higher churn.
- Gender shows no meaningful difference (26.6% vs 26.4%).
- Churned customers pay more per month (median 80.0 vs 64.4) and have shorter tenure (median 10 vs 38 months).
- tenure and TotalCharges are strongly correlated (0.83).
- Month-to-month customers account for about 87% of the monthly revenue of churned customers in the training data.

## Limitations
- These are associations, not proof of cause (for example, contract type and tenure are related).
- Findings come from one sample dataset of a fictional company.
