from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MODEL_PATH = ROOT / "models" / "saved_models" / "final_model.joblib"
BASELINE_PATH = ROOT / "models" / "saved_models" / "baseline_stats.json"
TRAIN_PATH = ROOT / "data" / "processed" / "train_features.csv"
TEST_PATH = ROOT / "data" / "processed" / "test_features.csv"

RISK_LEVELS = ["Low", "Medium", "High", "Critical"]
RISK_CUTOFFS = (0.25, 0.50, 0.75)
HIGH_CHARGE = 90.0  # 75th percentile of MonthlyCharges in the training data

YES_NO = ["Yes", "No"]
ADDON = ["Yes", "No", "No internet service"]
ALLOWED = {
    "Partner": YES_NO, "Dependents": YES_NO, "PhoneService": YES_NO,
    "MultipleLines": ["Yes", "No", "No phone service"],
    "InternetService": ["DSL", "Fiber optic", "No"],
    "OnlineSecurity": ADDON, "OnlineBackup": ADDON, "DeviceProtection": ADDON,
    "TechSupport": ADDON, "StreamingTV": ADDON, "StreamingMovies": ADDON,
    "Contract": ["Month-to-month", "One year", "Two year"],
    "PaperlessBilling": YES_NO,
    "PaymentMethod": ["Electronic check", "Mailed check", "Bank transfer (automatic)", "Credit card (automatic)"],
}
RAW_CATEGORICAL = list(ALLOWED)
RAW_NUMERIC = ["SeniorCitizen", "tenure", "MonthlyCharges", "TotalCharges"]
SUPPORT_COLS = ["OnlineSecurity", "OnlineBackup", "DeviceProtection", "TechSupport"]
SERVICE_COLS = SUPPORT_COLS + ["PhoneService", "MultipleLines", "StreamingTV", "StreamingMovies"]