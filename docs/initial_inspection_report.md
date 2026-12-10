# Initial Dataset Inspection Report

## Size and structure
- 7,043 customers, 21 columns (2 integer, 1 float, 18 text columns)
- Target variable: Churn

## Target distribution
- No: 5,174 (73.46%)
- Yes: 1,869 (26.54%)
- The classes are imbalanced, so accuracy alone is not a suitable metric.

## Data quality observations
- No missing values reported by Pandas, and no duplicate rows or customer IDs.
- TotalCharges is stored as text because 11 rows contain blank values. All 11 customers have tenure 0 (new customers not yet billed).
- MultipleLines and six internet add-on columns contain "No phone service" or "No internet service", which repeat information from other columns.
- SeniorCitizen is coded 0/1 while other yes/no columns use text.
- customerID is an identifier and will be excluded from model inputs.

## Numeric summary
- SeniorCitizen: about 16.2% of customers
- tenure: 0 to 72 months, mean 32.4, median 29
- MonthlyCharges: 18.25 to 118.75, mean 64.76, median 70.35

## Limitations
- Single snapshot of a fictional company, so results do not describe a real telecom company.
- No complaint data and no record of past retention offers.

## Next step
Phase 3: data cleaning (fix TotalCharges, review category values).
