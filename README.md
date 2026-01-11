📉 Telco Customer Churn — ML API

Machine Learning API for predicting customer churn in a telecom company.
The service estimates churn probability and allows flexible decision-making using thresholds.

🚀 Features

Predict customer churn (/predict)

Get churn probability (/predict_proba)

Health check endpoint (/health)

Trained ML pipeline with preprocessing

Ready for Docker deployment

🧠 ML Approach
Problem

Customer churn prediction (binary classification).

Target: Churn (Yes / No)

Main business goal: detect customers likely to leave the service

Challenges

Class imbalance (more non-churn than churn)

Categorical + numerical features

Business-critical recall for churned customers

Solution

Logistic Regression with class_weight='balanced'

Pipeline with preprocessing:

Numerical features → median imputation

Categorical features → most frequent imputation + OneHotEncoding

Threshold tuning using predicted probabilities

Recall-oriented evaluation



📊 Model Evaluation (Validation Set)

Metric	Class 0 (No churn)	Class 1 (Churn)

Precision	0.91	0.50

Recall	0.72	0.80

F1-score	0.80	0.62

Model is optimized for high recall on churned customers, which is critical for business retention strategies.

........................................

🔌 API Endpoints
✅ Health Check
GET /health


Response

{
  "status": "ok"
}

..........................................

🔮 Predict Churn (Binary)
POST /predict


Request body

{
  "SeniorCitizen": 0,
  "Partner": "Yes",
  "Dependents": "No",
  "tenure": 12,
  "Contract": "Month-to-month",
  "PaymentMethod": "Electronic check",
  "InternetService": "Fiber optic",
  "MonthlyCharges": 85.5,
  "TotalCharges": 1024.3
}

Response

{
  "churn": 1
}


.................................

📈 Predict Churn Probability
POST /predict_proba


Response

{
  "churn_probability": 0.82
}


This endpoint allows flexible threshold selection and risk-based decision making.

🧪 Tech Stack

Python 3.12

FastAPI

scikit-learn

pandas

numpy

joblib

Pydantic



..........................................................

🐳 Run with Docker
docker build -t churn-api .
docker run -p 8000:8000 churn-api


Open Swagger UI:

http://localhost:8000/docs



.............................................................

🎯 Key ML Concepts Demonstrated

Baseline model

ML pipelines

Feature preprocessing

Class imbalance handling

Threshold tuning

Model interpretability (coefficients)

ML → API integration

📌 Author

Alymbek
Junior Machine Learning Engineer
Focused on real-world ML pipelines and production-ready systems.






