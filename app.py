from fastapi import FastAPI
import joblib
import numpy as np
from pydantic import BaseModel

# Initialize FastAPI app
app = FastAPI()

# Load trained model
model = joblib.load(
    'xgboost_sales_forecast.pkl'
)

# Input schema
class ForecastInput(BaseModel):

    lag_1: float
    lag_7: float
    lag_30: float
    rolling_mean_7: float
    rolling_std_7: float
    day_of_week: int
    month: int
    week: int
    is_weekend: int

# Home route
@app.get('/')

def home():

    return {
        'message': 'Sales Forecast API Running'
    }

# Prediction route
@app.post('/predict')

def predict(data: ForecastInput):

    features = np.array([[
        data.lag_1,
        data.lag_7,
        data.lag_30,
        data.rolling_mean_7,
        data.rolling_std_7,
        data.day_of_week,
        data.month,
        data.week,
        data.is_weekend
    ]])

    prediction = model.predict(features)[0]

    return {
        'forecast': float(prediction)
    }