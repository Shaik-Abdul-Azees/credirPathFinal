from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import joblib
import numpy as np

app = FastAPI(title="CreditPath AI – Loan Default Prediction")

# ----------------------------
# CORS (for Vite frontend)
# ----------------------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ----------------------------
# Load LightGBM model
# ----------------------------
model = joblib.load("../data/lightgbm_model.pkl")


@app.get("/")
def root():
    return {
        "project": "CreditPath AI",
        "model": "LightGBM",
        "status": "Backend running successfully"
    }

@app.post("/predict")
def predict(data: dict):
    """
    Expected input:
    {
      "features": [16 feature values in correct order]
    }
    """

    features = np.array(data["features"]).reshape(1, -1)

    prediction = int(model.predict(features)[0])
    probability = float(model.predict_proba(features)[0][1]) * 100

    return {
        "model_used": "LightGBM",
        "prediction": prediction,
        "risk_probability": round(probability, 2)
    }
