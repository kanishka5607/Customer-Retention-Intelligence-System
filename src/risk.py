import pandas as pd
from .config import RISK_CUTOFFS, RISK_LEVELS

def risk_level(p):
    low, mid, high = RISK_CUTOFFS
    return "Low" if p < low else "Medium" if p < mid else "High" if p < high else "Critical"

def risk_summary(probabilities, monthly_charges):
    df = pd.DataFrame({"p": list(probabilities), "charge": list(monthly_charges)})
    df["risk_level"] = pd.Categorical([risk_level(p) for p in df["p"]], categories=RISK_LEVELS, ordered=True)
    df["exposure"] = df["p"] * df["charge"]
    out = df.groupby("risk_level", observed=False).agg(
        customers=("p", "size"), avg_probability=("p", "mean"), expected_exposure=("exposure", "sum"))
    out["share_%"] = (out["customers"] / len(df) * 100).round(1)
    return out.round(3)