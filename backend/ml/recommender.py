# ml/recommender.py

def get_recommendations(risk):
    """
    Returns diet and workout recommendations based on risk levels.
    risk: dict with 'diabetes_risk' and 'hypertension_risk'
    """
    diabetes = risk.get("diabetes_risk", 0)
    hypertension = risk.get("hypertension_risk", 0)

    # Simple rules (can be improved later)
    diet = []
    workout = []

    if diabetes > 50:
        diet.append("Reduce sugar and refined carbs")
        workout.append("30 mins brisk walking daily")
    else:
        diet.append("Maintain balanced diet")
        workout.append("20 mins light cardio daily")

    if hypertension > 50:
        diet.append("Limit salt intake")
        workout.append("Include yoga and meditation")
    else:
        diet.append("Stay hydrated")
        workout.append("Strength training 2-3 times/week")

    return {"diet": diet, "workout": workout}
