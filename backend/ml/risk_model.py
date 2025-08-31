# ml/risk_model.py

def predict_risk(steps, sleep_hours, food_intake, heart_rate):
    """
    Dummy function to predict diabetes & hypertension risk.
    Returns risk percentages as integers (0-100).
    """
    # Simple placeholder logic
    diabetes_risk = min(100, max(0, 100 - steps // 1000 - sleep_hours*5))
    hypertension_risk = min(100, max(0, heart_rate - 60))
    return {"diabetes_risk": diabetes_risk, "hypertension_risk": hypertension_risk}
