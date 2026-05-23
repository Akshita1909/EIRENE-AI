def classify_trend(velocity: float, momentum: float, interest_score: float) -> str:
    """
    Classify a trend into one of four states based on velocity, momentum, interest.

    States:
        Emerging  — velocity > 0.30, momentum > 0, interest < 50  → "GET IN NOW"
        Rising    — velocity > 0.10, momentum > 0, interest 50–80 → "TRENDING"
        Peaking   — velocity < 0.05, interest > 80                → "PEAK - ACT FAST"
        Fading    — velocity < 0, momentum < 0                    → "AVOID"
    """
    if velocity > 0.30 and momentum > 0 and interest_score < 50:
        return "Emerging"
    elif velocity > 0.10 and momentum > 0 and 50 <= interest_score <= 80:
        return "Rising"
    elif interest_score > 80 and velocity < 0.10:
        return "Peaking"
    elif velocity < 0 and momentum < 0:
        return "Fading"
    elif velocity > 0:
        return "Rising"
    else:
        return "Fading"
