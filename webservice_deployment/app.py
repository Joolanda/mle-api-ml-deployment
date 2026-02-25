from fastapi import FastAPI
from data_model import TaxiRide, TaxiRidePrediction
from predict import predict
from typing import List


app = FastAPI()

@app.get("/")
def index():
    return {"message": "NYC Taxi Ride Duration Prediction"}


@app.post("/predict", response_model=TaxiRidePrediction)
def predict_duration(data: TaxiRide):
    prediction = predict("lr-ride-duration", data)
    return TaxiRidePrediction(**data.model_dump(), predicted_duration=prediction)

@app.post("/predict_batch", response_model=List[TaxiRidePrediction])
def predict_batch(data: List[TaxiRide]):
    predictions = []
    for ride in data:
        prediction = predict("lr-ride-duration", ride)
        predictions.append(TaxiRidePrediction(**ride.model_dump(), predicted_duration=prediction))
    return predictions
