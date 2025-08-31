from fastapi import FastAPI
from pydantic import BaseModel
from typing import List
from ml.risk_model import predict_risk
from ml.recommender import get_recommendations
import sys, os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))


app = FastAPI(title="Lifestyle Risk API")

# --------- Data Models ---------
class User(BaseModel):
    id: int
    name: str
    age: int
    bmi: float

class DailyLog(BaseModel):
    user_id: int
    steps: int
    sleep_hours: float
    food_intake: str
    exercise: int

class InputData(BaseModel):
    age: int
    bmi: float
    exercise: int

class RiskInput(BaseModel):
    steps: int
    sleep_hours: float
    food_intake: str
    heart_rate: int


# --------- In-Memory Storage ---------
users = []
logs = []


# --------- Routes ---------
@app.get("/")
def read_root():
    return {"message": "Lifestyle hhh  API is running 🚀"}


# --- User Registration ---
@app.post("/register/")
def register_user(user: User):
    users.append(user.dict())
    return {"msg": "User registered successfully", "user": user}


# --- Log Daily Data ---
@app.post("/log/")
def log_data(log: DailyLog):
    logs.append(log.dict())
    return {"msg": "Log saved successfully", "log": log}


@app.get("/logs/{user_id}")
def get_logs(user_id: int):
    user_logs = [log for log in logs if log["user_id"] == user_id]
    return {"user_id": user_id, "logs": user_logs}


# --- Simple Prediction (dummy formula) ---
@app.post("/simple_predict/")
def simple_predict(data: InputData):
    risk_score = data.bmi * 0.5 + data.age * 0.2 - data.exercise * 0.3
    return {"risk_score": risk_score, "status": "High risk" if risk_score > 50 else "Low risk"}


# --- ML Model Prediction ---
@app.post("/predict/")
def predict(input_data: RiskInput):
    risk = predict_risk(
        input_data.steps,
        input_data.sleep_hours,
        input_data.food_intake,
        input_data.heart_rate
    )
    return {"risk_prediction": risk}


# --- Recommendations ---
@app.post("/recommend/")
def recommend(risk_input: RiskInput):
    risk = predict_risk(
        risk_input.steps,
        risk_input.sleep_hours,
        risk_input.food_intake,
        risk_input.heart_rate
    )
    recommendations = get_recommendations(risk)
    return {"risk_prediction": risk, "recommendations": recommendations}


from fastapi.middleware.cors import CORSMiddleware


# Allow frontend to access backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],       # Allow all origins for now
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
