import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), ".."))  # Add root folder to Python path

from ml.risk_model import predict_risk
from ml.recommender import get_recommendations
from fastapi import FastAPI
from pydantic import BaseModel
from typing import List

# Create FastAPI app
app = FastAPI()

# Rest of your routes and models follow...


# 1. Create FastAPI app
app = FastAPI()

# 2. Data models
class User(BaseModel):
    id: int
    name: str
    age: int
    gender: str

class DailyLog(BaseModel):
    user_id: int
    steps: int
    sleep_hours: float
    food_intake: str
    heart_rate: int
class InputData(BaseModel):
    age: int
    bmi: float
    exercise: int
    sleep_hours: int

# 3. In-memory storage
users: List[User] = []
logs: List[DailyLog] = []

@app.get("/")
def home():
    return {"message": "Lifestyle Risk API is running 🚀"}

# 4. Routes
@app.get("/")
def read_root():
    return {"msg": "Server is running!"}

@app.post("/register/")
def register_user(user: User):
    users.append(user)
    return {"msg": "User registered successfully", "user": user}

@app.post("/log/")
def log_data(log: DailyLog):
    logs.append(log)
    return {"msg": "Log saved successfully", "log": log}

@app.get("/logs/{user_id}")
def get_logs(user_id: int):
    user_logs = [log for log in logs if log.user_id == user_id]
    return {"user_id": user_id, "logs": user_logs}

@app.post("/predict")
def predict(data: InputData):
    # Dummy logic (replace with your ML model later)
    risk_score = data.bmi * 0.5 + data.age * 0.2 - data.exercise * 0.3
    return {"risk_score": risk_score, "status": "High risk" if risk_score > 50 else "Low risk"}

from ml.risk_model import predict_risk

class RiskInput(BaseModel):
    steps: int
    sleep_hours: float
    food_intake: str
    heart_rate: int

@app.post("/predict/")
def predict(input_data: RiskInput):
    risk = predict_risk(
        input_data.steps,
        input_data.sleep_hours,
        input_data.food_intake,
        input_data.heart_rate
    )
    return {"risk_prediction": risk}

from ml.recommender import get_recommendations

@app.post("/recommend/")
def recommend(risk_input: RiskInput):
    # First, get risk prediction
    risk = predict_risk(
        risk_input.steps,
        risk_input.sleep_hours,
        risk_input.food_intake,
        risk_input.heart_rate
    )
    # Then, get diet and workout suggestions
    recommendations = get_recommendations(risk)
    return {"risk_prediction": risk, "recommendations": recommendations}

from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# Allow frontend to access backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],       # Allow all origins for now
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
