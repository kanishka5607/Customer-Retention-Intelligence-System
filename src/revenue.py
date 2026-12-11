def expected_exposure(probability, monthly_charge):
    return round(float(probability) * float(monthly_charge), 2)

def portfolio_exposure(probabilities, monthly_charges):
    return float(sum(p * c for p, c in zip(probabilities, monthly_charges)))