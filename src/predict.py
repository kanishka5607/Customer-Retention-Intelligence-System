import joblib
import pandas as pd
from .config import MODEL_PATH, RAW_NUMERIC
from .features import add_counts, validate_record
from .risk import risk_level

_bundle = None

def load_bundle():
    global _bundle
    if _bundle is None:
        _bundle = joblib.load(MODEL_PATH)
    return _bundle

def predict_batch(df):
    bundle = load_bundle()
    prepared = add_counts(df)
    return bundle["model"].predict_proba(prepared[bundle["features"]])[:, 1]

def predict_customer(record):
    errors = validate_record(record)
    if errors:
        raise ValueError("; ".join(errors))
    row = pd.DataFrame([record])
    row[RAW_NUMERIC] = row[RAW_NUMERIC].astype(float)
    p = float(predict_batch(row)[0])
    return {"churn_probability": round(p, 3),
            "likely_to_churn": bool(p >= load_bundle()["threshold"]),
            "risk_level": risk_level(p),
            "expected_revenue_exposure": round(p * float(record["MonthlyCharges"]), 2)}