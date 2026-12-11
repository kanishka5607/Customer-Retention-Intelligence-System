def simulate_discount(monthly_charge, probability, discount_pct):
    if not 0 <= discount_pct < 100:
        raise ValueError("discount_pct must be at least 0 and below 100")
    new_charge = monthly_charge * (1 - discount_pct / 100)
    break_even = 1 - (1 - probability) / (1 - discount_pct / 100)
    possible = break_even >= 0
    return {
        "discount_pct": discount_pct,
        "new_charge": round(new_charge, 2),
        "monthly_discount_cost": round(monthly_charge - new_charge, 2),
        "break_even_probability": round(break_even, 3) if possible else None,
        "needed_drop_in_probability": round(probability - break_even, 3) if possible else None,
    }