from fastapi import FastAPI

import pandas as pd
import joblib

from schema import FishPriceInput

app = FastAPI(
    title="Fish Price Forecast API",
    version="1.0"
)

model = joblib.load(
    r"C:\Users\selva\OneDrive\Desktop\fisheries\models\xgboost_model.pkl"
)

@app.get("/")
def home():

    return {
        "message":
        "Fish Price Forecast API Running"
    }

@app.post("/predict")
def predict_price(
    data: FishPriceInput
):

    input_data = pd.DataFrame(
        [data.dict()]
    )

    prediction = model.predict(
        input_data
    )[0]

    return {
        "Predicted_Price":
        round(
            float(prediction),
            2
        )
    }