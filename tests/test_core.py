import pytest
from src.config import MODEL_PATH
from src.features import validate_record
from src.risk import risk_level
from src.simulation import simulate_discount

RISKY = {"SeniorCitizen": 0, "Partner": "No", "Dependents": "No", "tenure": 2, "PhoneService": "Yes",
         "MultipleLines": "No", "InternetService": "Fiber optic", "OnlineSecurity": "No", "OnlineBackup": "No",
         "DeviceProtection": "No", "TechSupport": "No", "StreamingTV": "No", "StreamingMovies": "No",
         "Contract": "Month-to-month", "PaperlessBilling": "Yes", "PaymentMethod": "Electronic check",
         "MonthlyCharges": 70.70, "TotalCharges": 151.65}
LOYAL = {"SeniorCitizen": 0, "Partner": "Yes", "Dependents": "Yes", "tenure": 60, "PhoneService": "Yes",
         "MultipleLines": "Yes", "InternetService": "DSL", "OnlineSecurity": "Yes", "OnlineBackup": "Yes",
         "DeviceProtection": "Yes", "TechSupport": "Yes", "StreamingTV": "No", "StreamingMovies": "No",
         "Contract": "Two year", "PaperlessBilling": "No", "PaymentMethod": "Bank transfer (automatic)",
         "MonthlyCharges": 65.0, "TotalCharges": 3900.0}

def test_valid_record_has_no_errors():
    assert validate_record(RISKY) == []

def test_validation_lists_all_errors():
    bad = dict(RISKY)
    bad["Contract"] = "Weekly"
    bad.pop("tenure")
    assert len(validate_record(bad)) == 2

def test_risk_levels():
    assert [risk_level(p) for p in (0.1, 0.3, 0.6, 0.9)] == ["Low", "Medium", "High", "Critical"]
    assert risk_level(0.25) == "Medium"

def test_discount_arithmetic():
    r = simulate_discount(100, 0.5, 10)
    assert r["new_charge"] == 90.0 and r["monthly_discount_cost"] == 10.0
    assert r["break_even_probability"] == round(1 - 0.5 / 0.9, 3)

def test_discount_rejects_bad_input():
    with pytest.raises(ValueError):
        simulate_discount(100, 0.5, 100)

@pytest.mark.skipif(not MODEL_PATH.exists(), reason="model file not found")
def test_risky_scores_higher_than_loyal():
    from src.predict import predict_customer
    assert predict_customer(RISKY)["churn_probability"] > predict_customer(LOYAL)["churn_probability"]