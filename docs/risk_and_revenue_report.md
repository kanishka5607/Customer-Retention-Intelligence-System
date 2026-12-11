# Risk Segmentation and Revenue at Risk Report

Scored on the held-out test set (1,409 customers) with the calibrated Gradient Boosting model. Risk cut-offs (25/50/75%) are initial thresholds; the table checks them against actual outcomes.

| Risk level | Customers | Share | Avg predicted probability | Actual churn rate | Expected monthly exposure |
|---|---|---|---|---|---|
| Low | 812 | 57.6% | 8.5% | 8.1% | 4,369 |
| Medium | 315 | 22.4% | 37.3% | 39.7% | 8,416 |
| High | 212 | 15.0% | 61.4% | 59.0% | 9,956 |
| Critical | 70 | 5.0% | 82.1% | 82.9% | 4,741 |

## Revenue
- Total monthly revenue in the test set: 90,301 (currency not stated in the dataset)
- Expected exposure (probability x monthly charge): 27,481
- Monthly revenue of customers who actually left: 27,215
- High and Critical risk: 20% of customers, about 53% of expected exposure
- High-value customers (top charge quartile) at High or Critical risk: 88, expected exposure 5,660

## Limitations
- Exposure is a simplified one-month expectation, not actual lost revenue.
- Tier results for High and Critical rest on small groups (212 and 70 customers).
- Single train-test split of a sample dataset from a fictional company.
- 
