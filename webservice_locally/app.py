from fastapi import FastAPI
from data_model import TaxiRide, TaxiRidePrediction
from predict import predict
from typing import List
import pandas as pd
from dotenv import load_dotenv
import os
from google.cloud import bigquery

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


@app.post("/predict_bq", response_model=List[TaxiRidePrediction])
def predict_bq(data: List[TaxiRide]):
    """
    Predicts taxi ride durations for a list of rides, stores results in BigQuery,
    and returns the predictions.
    """
    load_dotenv()
    project_id = os.getenv("GCP_PROJECT")
    bq_table = os.getenv("BIGQUERY_TABLE") # e.g., "your_dataset.your_table"

    if not project_id or not bq_table:
        raise ValueError("Missing environment variables: GCP_PROJECT_ID and BIGQUERY_TABLE")

    predictions = []
    for ride in data:
        prediction = predict("lr-ride-duration", ride)
        predictions.append(TaxiRidePrediction(**ride.model_dump(), predicted_duration=prediction))

    # Convert predictions to DataFrame
    df = pd.DataFrame([p.model_dump() for p in predictions])

    # Explicitly verify credentials
    try:
        client = bigquery.Client(project=project_id)
        client.get_dataset(bq_table.split(".")[0])
    except Exception as e:
        raise RuntimeError(f"BigQuery access check failed: {e}")

    # Write results to BigQuery (append mode)
    df.to_gbq(destination_table=bq_table, project_id=project_id, if_exists="append")

    return predictions