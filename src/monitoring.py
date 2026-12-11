import json
import numpy as np
import pandas as pd
from .config import BASELINE_PATH, TRAIN_PATH, RISK_LEVELS
from .features import add_counts
from .predict import load_bundle, predict_batch
from .risk import risk_level

def is_discrete(s):
    return (not pd.api.types.is_numeric_dtype(s)) or s.nunique() <= 10

def psi(base_s, new_s):
    if is_discrete(base_s):
        cats = sorted(set(base_s.dropna().unique()) | set(new_s.dropna().unique()))
        b = base_s.value_counts(normalize=True).reindex(cats).fillna(0)
        n = new_s.value_counts(normalize=True).reindex(cats).fillna(0)
    else:
        edges = np.unique(np.quantile(base_s.dropna(), np.linspace(0, 1, 11)))
        edges[0], edges[-1] = -np.inf, np.inf
        b = pd.Series(np.histogram(base_s.dropna(), edges)[0] / base_s.notna().sum())
        n = pd.Series(np.histogram(new_s.dropna(), edges)[0] / new_s.notna().sum())
    b, n = b.clip(lower=1e-4), n.clip(lower=1e-4)
    return float(((n - b) * np.log(n / b)).sum())

def tier_share(probabilities):
    s = pd.Series([risk_level(p) for p in probabilities])
    return s.value_counts(normalize=True).reindex(RISK_LEVELS).fillna(0).mul(100).round(1).to_dict()

def check_batch(new_df):
    features = load_bundle()["features"]
    base = pd.read_csv(TRAIN_PATH)
    stats = json.loads(BASELINE_PATH.read_text())
    new = add_counts(new_df)
    probs = predict_batch(new)
    rows = sorted(({"feature": c, "psi": round(psi(base[c], new[c]), 3)} for c in features),
                  key=lambda r: -r["psi"])
    missing_change = float((new[features].isna().mean() - base[features].isna().mean()).abs().max())
    shift = float(probs.mean() - stats["reference_mean_probability"])
    alerts, watch = [], []
    alerts += [f"significant drift in {r['feature']}" for r in rows if r["psi"] >= 0.25]
    watch += [f"moderate drift in {r['feature']}" for r in rows if 0.10 <= r["psi"] < 0.25]
    if missing_change > 0.05:
        alerts.append("missing values increased")
    if abs(shift) > 0.05:
        alerts.append("average predicted probability shifted")
    elif abs(shift) > 0.03:
        watch.append("average predicted probability is drifting")
    return {"features": rows, "missing_rate_change": round(missing_change, 3),
            "mean_probability": round(float(probs.mean()), 3), "probability_shift": round(shift, 3),
            "tier_share": tier_share(probs), "alerts": alerts, "watch": watch}