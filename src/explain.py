import pandas as pd
from .config import RAW_NUMERIC
from .features import add_counts
from .predict import load_bundle

_cache = {}

def _parts():
    if not _cache:
        import shap
        cc = load_bundle()["model"].calibrated_classifiers_[0]
        pipe = getattr(cc, "estimator", None) or cc.base_estimator
        prep, tree = pipe.named_steps["prep"], pipe.named_steps["model"]
        _cache.update(prep=prep, explainer=shap.TreeExplainer(tree),
                      names=[n.split("__", 1)[1] for n in prep.get_feature_names_out()])
    return _cache

def explain_customer(record, top_k=4):
    parts = _parts()
    row = add_counts(pd.DataFrame([record]))
    row[RAW_NUMERIC] = row[RAW_NUMERIC].astype(float)
    X = parts["prep"].transform(row[load_bundle()["features"]])
    values = parts["explainer"].shap_values(X)
    if isinstance(values, list):
        values = values[1]
    contributions = dict(zip(parts["names"], map(float, values[0])))
    top = sorted(contributions.items(), key=lambda kv: -kv[1])[:top_k]
    return {"contributions": contributions, "top_reasons": [(n, round(v, 2)) for n, v in top if v > 0]}