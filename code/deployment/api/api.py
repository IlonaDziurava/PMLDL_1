# code/deployment/api/api.py
from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import numpy as np

# Load model
model_data = joblib.load("models/model.pkl")
model = model_data["model"]
feature_names = model_data["feature_names"]

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "College Placement Prediction API is running!"}

class PlacementRequest(BaseModel):
    # Dynamically create all features as float
    IQ: float
    Prev_Sem_Result: float
    CGPA: float
    Academic_Performance: float
    Extra_Curricular_Score: float
    Communication_Skills: float
    Projects_Completed: float
    Internship_Experience: int  # 1 for Yes, 0 for No

@app.post("/predict")
def predict(data: PlacementRequest):
    # Convert input to array
    input_data = np.array([[data.IQ, data.Prev_Sem_Result, data.CGPA,
                            data.Academic_Performance, data.Extra_Curricular_Score,
                            data.Communication_Skills, data.Projects_Completed,
                            data.Internship_Experience]])
    
    pred = model.predict(input_data)[0]
    prob = model.predict_proba(input_data)[0][1]  # probability of Placement=1
    
    return {"placement": int(pred), "placement_prob": float(prob)}
