# Data Cleaning Report

## Checks performed
- Missing values, duplicate rows and duplicate customer IDs
- Data types, blank or whitespace-only values, category consistency
- Outliers (IQR rule) in tenure, MonthlyCharges, TotalCharges

## Findings and actions
| Issue | Finding | Action |
|-------|---------|--------|
| TotalCharges stored as text | 11 blank values, all with tenure 0 and Churn = No | Converted to numeric and filled with 0 (no billing yet) |
| Whitespace in text columns | Stripped as a precaution | Applied to all text columns |
| Category consistency | "No phone service" and "No internet service" appear only where logically expected | No change |
| Outliers | None found in tenure, MonthlyCharges, TotalCharges | No change |
| Duplicates | None | No change |
| Target encoding | Churn is text | Added ChurnFlag (1 = left, 0 = stayed) |

## Result
- 7,043 rows kept (none removed), 22 columns including ChurnFlag
- Churn rate unchanged at 26.54%
- Churn and ChurnFlag must never be used as model inputs (target leakage)
