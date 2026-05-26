from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

import joblib
import numpy as np

# Create FastAPI app
app = FastAPI()

# Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Connect static folder
app.mount("/static", StaticFiles(directory="static"), name="static")

# Connect templates folder
templates = Jinja2Templates(directory="templates")

# Load trained model
model = joblib.load("admission_model.pkl")

# Define input schema
class PredictionInput(BaseModel):
    year: int
    month: int


# Home page route
@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="index.html"
    )


# Prediction route
@app.post("/predict")
async def predict(data: PredictionInput):
    try:
        # Convert into model input format
        input_data = np.array([[data.year, data.month]])

        # Predict
        prediction = model.predict(input_data)

        # Return prediction
        return {
            "prediction": int(prediction[0])
        }

    except Exception as e:
        return {
            "error": str(e)
        }