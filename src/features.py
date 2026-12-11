from .config import ALLOWED, RAW_CATEGORICAL, RAW_NUMERIC, SUPPORT_COLS, SERVICE_COLS

def add_counts(df):
    out = df.copy()
    out["SupportServiceCount"] = (out[SUPPORT_COLS] == "Yes").sum(axis=1)
    out["ServiceCount"] = (out[SERVICE_COLS] == "Yes").sum(axis=1) + (out["InternetService"] != "No").astype(int)
    return out

def validate_record(record):
    errors = []
    for col in RAW_CATEGORICAL:
        if col not in record:
            errors.append(f"Missing field: {col}")
        elif record[col] not in ALLOWED[col]:
            errors.append(f"{col} must be one of {ALLOWED[col]}, got '{record[col]}'")
    for col in RAW_NUMERIC:
        if col not in record:
            errors.append(f"Missing field: {col}")
            continue
        try:
            value = float(record[col])
        except (TypeError, ValueError):
            errors.append(f"{col} must be a number, got '{record[col]}'")
            continue
        if value < 0:
            errors.append(f"{col} cannot be negative")
    if "SeniorCitizen" in record and record["SeniorCitizen"] not in (0, 1):
        errors.append("SeniorCitizen must be 0 or 1")
    return errors