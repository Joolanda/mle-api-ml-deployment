# **Deploy a Machine Learning Model with FastAPI locally**

In this excercise, you will learn how to deploy a machine learning model using FastAPI on your local machine. You will set up a virtual environment, install the necessary dependencies, and run the FastAPI application that serves the ML model. 

The application will load the model from an MLFlow server running on a GCP Compute Engine instance and use it to make predictions based on input data. The fastapi application is in the folder `webservice_locally` and consists of the following files and folder:
- `app.py`: The main FastAPI application that defines the endpoints for making predictions. The endpoints include:
  - `POST /predict`: Accepts a list of taxi ride data and returns the predicted duration.
  -  `POST /predict_batch`: Accepts a list of taxi ride data, makes predictions.
  -  `POST /predict_bq`: Accepts a list of taxi ride data, makes predictions and stores them in a BigQuery table.
- `data_model.py`: Defines the data models for input and output using Pydantic.
- `predict.py`: Contains the logic for loading the model from MLFlow and making predictions.
- `.env`: Contains environment variables for configuration.
- `sa_key/`: A folder containing the service account key for GCP authentication.

## **Prerequisites**
Your MLFlow server should be running. So if you stopped the SQL Server in GCP, you need to start it again first, than the Compute Engine and in the end the MLFlow for that you need to ssh into the Compute Engine and run the following command:

```bash
source mlflow/bin/activate
mlflow server \
 -h 0.0.0.0 \
 -p 5000 \
 --backend-store-uri postgresql://<db-user>:<db-password@<db-private-ip>:5432/<db-name> \
 --default-artifact-root gs://<gcs bucket>/<folder>
```

### **Install the GCP SDK CLI**

The GCP SDK is a set of tools that you can use to manage resources and applications hosted on GCP. You can install the GCP SDK on your local machine, or you can use the GCP console.

To install the GCP SDK on your local machine, go to [https://cloud.google.com/cli](https://cloud.google.com/cli) and follow the instructions for your operating system.

For macOS, you can install the GCP SDK by running the following command in your terminal:

```bash
brew cask install google-cloud-sdk
```

 For `PowerShell` CLI :
Using Chocolatey (if installed)
`choco install gcloudsdk`

Or download and run the installer directly
(New-Object Net.WebClient).DownloadFile("https://dl.google.com/dl/cloudsdk/channels/rapid/GoogleCloudSDKInstaller.exe", "$env:Temp\GoogleCloudSDKInstaller.exe")
& $env:Temp\GoogleCloudSDKInstaller.exe

  For `Git-Bash` CLI :

Download the installer
curl -O https://dl.google.com/dl/cloudsdk/channels/rapid/GoogleCloudSDKInstaller.exe

 Run it (opens the GUI installer)
./GoogleCloudSDKInstaller.exe

## Environment

Set up a new virtual environment. For this purpose you can use the following commands:

### **`macOS`**

```BASH
  pyenv local 3.11.3
  python -m venv .venv
  source .venv/bin/activate
  pip install --upgrade pip
  pip install -r requirements.txt
```

### **`WindowsOS`**

 For `PowerShell` CLI :

```powershell
  pyenv local 3.11.3
  python -m venv .venv
  .venv\Scripts\Activate.ps1
  python -m pip install --upgrade pip
  pip install -r requirements.txt
```

  For `Git-Bash` CLI :

```BASH
  pyenv local 3.11.3
  python -m venv .venv
  source .venv/Scripts/activate
  python -m pip install --upgrade pip
  pip install -r requirements.txt
```

## **Set up your .env file**
Create a `.env` file in the `webservice_locally` folder and add the following environment variables:

```plaintext
MLFLOW_TRACKING_URI=<your-mlflow-tracking-uri>
GOOGLE_APPLICATION_CREDENTIALS=<path-to-your-service-account-key>
GCP_PROJECT=<your-gcp-project-id>
BIGQUERY_TABLE=<your-dataset>.<your-table>
```
Replace the placeholders with your actual values. The `GOOGLE_APPLICATION_CREDENTIALS` should point to the JSON file of your service account key that has access to the GCP resources. 
In the `BIGQUERY_TABLE` variable, specify the BigQuery table where you want to store the predictions. For this scenario, you can create a new dataset and table in BigQuery to store the predictions.

## **Grant permissions to your service account**
Open your JSON key file and find this field: `"client_email": "your-service-account-email"`. 
That's your service account identity.
Grant it the required BigQuery roles by running the following commands in your terminal:

```bash
GCP_PROJECT="<your-gcp-project-id>"
SA_EMAIL="<your-service-account-email>"
# Allow creating BigQuery jobs (needed by pandas.to_gbq)
gcloud projects add-iam-policy-binding $GCP_PROJECT \
  --member="serviceAccount:$SA_EMAIL" \
  --role="roles/bigquery.jobUser"
# Allow reading/ writing data to BigQuery tables
gcloud projects add-iam-policy-binding $GCP_PROJECT \
  --member="serviceAccount:$SA_EMAIL" \
  --role="roles/bigquery.dataEditor"
```
Replace the placeholders with your actual values. 

## **Run the FastAPI application**
Navigate to the `webservice_locally` folder in your terminal and run the following command to start the FastAPI application:
```bash
uvicorn app:app --reload --port 9696