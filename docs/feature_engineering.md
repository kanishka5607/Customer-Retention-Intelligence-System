# Feature Engineering Notes

## Engineered features (rules fixed in code; any thresholds learned from the training set only)
- TenureGroup: tenure in ranges 0-12, 13-24, 25-48, 49-72 months
- MonthlyChargeCategory: Low/Medium/High/Very high using training-set quartiles (35.66, 70.50, 90.00)
- SupportServiceCount: number of Yes among OnlineSecurity, OnlineBackup, DeviceProtection, TechSupport
- ServiceCount: number of subscribed services (phone, multiple lines, internet, add-ons, streaming)
- ContractMonths: 1, 12 or 24 (plain coding of contract type)
- AvgMonthlySpend: TotalCharges / tenure (MonthlyCharges when tenure is 0)

## Findings
- AvgMonthlySpend correlates 0.996 with MonthlyCharges, so it adds no information.
- Mutual information with churn (train set) is highest for Contract, tenure, OnlineSecurity, TechSupport, InternetService.
- gender, PhoneService and MultipleLines carry almost no information.

## Selected model inputs
- Numeric: tenure, MonthlyCharges, TotalCharges, SeniorCitizen, SupportServiceCount, ServiceCount
- Categorical: Partner, Dependents, InternetService, OnlineSecurity, OnlineBackup, DeviceProtection, TechSupport, StreamingTV, StreamingMovies, Contract, PaperlessBilling, PaymentMethod
- Excluded: customerID, Churn, ChurnFlag (target leakage), gender, PhoneService, MultipleLines, AvgMonthlySpend, ContractMonths, TenureGroup, MonthlyChargeCategory (kept for reporting)

## Caveats
- Mutual information is a guide only; it ignores feature interactions.
- Demographic features (SeniorCitizen, Partner, Dependents) should not drive discriminatory retention decisions.
