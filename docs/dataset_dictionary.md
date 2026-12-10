# Data Dictionary: IBM Telco Customer Churn

Source: IBM Sample Data Sets (fictional telecom company), obtained via Kaggle (blastchar/telco-customer-churn). 7,043 rows, 21 columns.
The dataset does not state a currency, so monetary values are treated as generic units.

| Column | Type | Meaning | Values |
|--------|------|---------|--------|
| customerID | text | Unique customer identifier (not used as a model input) | e.g. 7590-VHVEG |
| gender | categorical | Customer gender | Female, Male |
| SeniorCitizen | binary (0/1) | Whether the customer is a senior citizen | 0, 1 |
| Partner | categorical | Has a partner | Yes, No |
| Dependents | categorical | Has dependents | Yes, No |
| tenure | numeric | Months the customer has stayed | 0 to 72 |
| PhoneService | categorical | Has phone service | Yes, No |
| MultipleLines | categorical | Has multiple phone lines | Yes, No, No phone service |
| InternetService | categorical | Type of internet service | DSL, Fiber optic, No |
| OnlineSecurity | categorical | Has online security add-on | Yes, No, No internet service |
| OnlineBackup | categorical | Has online backup add-on | Yes, No, No internet service |
| DeviceProtection | categorical | Has device protection add-on | Yes, No, No internet service |
| TechSupport | categorical | Has technical support add-on | Yes, No, No internet service |
| StreamingTV | categorical | Streams TV | Yes, No, No internet service |
| StreamingMovies | categorical | Streams movies | Yes, No, No internet service |
| Contract | categorical | Contract type | Month-to-month, One year, Two year |
| PaperlessBilling | categorical | Uses paperless billing | Yes, No |
| PaymentMethod | categorical | How the customer pays | Electronic check, Mailed check, Bank transfer (automatic), Credit card (automatic) |
| MonthlyCharges | numeric | Current monthly charge | 18.25 to 118.75 |
| TotalCharges | numeric (stored as text) | Total charged over the customer's stay | 11 blanks, all with tenure 0 |
| Churn | target (categorical) | Whether the customer left | Yes, No |
