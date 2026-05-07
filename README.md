# End-to-End Time Series Forecasting System with REST API

## Project Overview

This project focuses on building a production-ready time-series forecasting system for predicting the next 8 weeks of beverage sales across multiple states using historical sales data.

The system includes:

- Data preprocessing
- Exploratory Data Analysis (EDA)
- Feature engineering
- Multiple forecasting models
- Model comparison and automatic best model selection
- Future forecasting pipeline
- REST API deployment using FastAPI

---

# Business Objective

The goal of this project is to forecast future sales trends to support:

- Inventory planning
- Demand forecasting
- Revenue estimation
- Supply chain optimization
- Resource allocation

---

# Dataset Information

The dataset contains:

- State
- Date
- Total
- Category

Target variable:
    * Total

* The dataset represents a multi-state time-series forecasting problem.

# Data Preprocessing

* The following preprocessing steps were performed:
    * Mixed datetime format handling
    * Datetime conversion using pandas
    * Total column conversion from string to numeric
    * Chronological sorting
    * Missing value handling
    * Removal of non-informative columns

# Exploratory Data Analysis

* EDA revealed:

    * Overall upward sales trend
    * Seasonal fluctuations
    * State-wise variability
    * High sales concentration in Texas, California, and Florida

# Feature Engineering

* The following forecasting features were created:

    * Lag Features
        - lag_1
        - lag_7
        - lag_30
    * Rolling Features
        - rolling_mean_7
        - rolling_std_7
    * Date Features
        - day_of_week
        - month
        - week
        - is_weekend
    
# Forecasting Models Implemented

* The following models were trained and compared:

    * SARIMA
    * Facebook Prophet
    * XGBoost
    * LSTM

# Model Evaluation

* Evaluation metrics:

    * MAE (Mean Absolute Error)
    * RMSE (Root Mean Squared Error)
* Final Model Comparison

| Model   | RMSE           |
| ------- | -------------- |
| XGBoost | 10.08 Million  |
| LSTM    | 27.56 Million  |
| SARIMA  | 225.50 Million |
| Prophet | 282.79 Million |

# Best Model

* XGBoost achieved the best forecasting performance and was selected as the final production model.

# Future Forecasting

* An iterative forecasting pipeline was implemented to generate future 8-week sales predictions.

# The pipeline:
* Uses previous predictions recursively
* Generates future dates automatically
* Produces state-wise future forecasts

# REST API Deployment

* The trained XGBoost model was deployed using FastAPI.

## API Features:

* REST prediction endpoint
* JSON request/response
* Swagger UI documentation
* Real-time inference

# Running the API

## dependencies
    pip install -r requirements.txt

## Start FastAPI server
    uvicorn app:app --reload

## API Documentation

### After running the server, open:
    http://127.0.0.1:8000/docs

### Sample Prediction Request:

    {
    "lag_1": 22511772,
    "lag_7": 21499314,
    "lag_30": 21604743,
    "rolling_mean_7": 21439650,
    "rolling_std_7": 1086944,
    "day_of_week": 6,
    "month": 5,
    "week": 18,
    "is_weekend": 1
    }

## Technologies Used
* Python
* Pandas
* NumPy
* Matplotlib
* Seaborn
* Statsmodels
* Prophet
* XGBoost
* TensorFlow / Keras
* FastAPI
* Joblib

# Project Outcome

* The project successfully demonstrates an end-to-end forecasting workflow including:

    * preprocessing
    * feature engineering
    * forecasting
    * model comparison
    * future prediction
    * REST API deployment

* The system is designed as a production-style machine learning forecasting pipeline.
