from fastapi import FastAPI
import pandas as pd
import joblib
from .schema import ClientData
import uvicorn

app = FastAPI(title='Churn Prediction API')



model_path = 'model/churn_model.joblib'
model = joblib.load(model_path)


@app.post('/predict')
async def predict_churn(data: ClientData):

    df = pd.DataFrame([data.dict()])

    y_pred = model.predict_proba(df)[0][1]
    prediction = int(y_pred >= 0.4)

    return {
        'churn_probability': round(prediction, 3),
        'churn_prediction': prediction
    }


@app.get('/health')
def health():
    try:
        _ = model
        return {'status': 'ok'}

    except Exception:
        return {'status': 'error'}


@app.post("/predict_proba")
def predict_proba(data: ClientData):
    df = pd.DataFrame([data.dict()])
    proba = model.predict_proba(df)[0][1]

    return {"churn_probability": round(float(proba), 3)}


if __name__ == '__main__':
    uvicorn.run(app, host='127.0.0.1', port=8001)



