# Heart Disease Prediction API

This project provides a simple machine learning app for heart disease prediction using:

- `FastAPI` for the backend API
- `Streamlit` for the frontend UI
- a serialized scikit-learn model stored in `model/heartdetection.pkl`

The app accepts common clinical input features and returns a prediction indicating heart disease risk.

## Project Structure

```text
ML_Model/
|-- app.py
|-- frontend.py
|-- requirements.txt
|-- model/
|   |-- heartdetection.pkl
|   `-- predict.py
|-- schema/
|   `-- user_input.py
`-- README.md
```

## Features

- REST API endpoint for prediction
- health check endpoint
- Streamlit UI for entering patient data
- Pydantic schema validation for request fields

## Requirements

- Python 3.10+ recommended
- pip

## Installation

1. Create and activate a virtual environment.

Windows PowerShell:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

2. Install dependencies.

```powershell
pip install -r requirements.txt
```

## Run the Backend

Start the FastAPI server with Uvicorn:

```powershell
uvicorn app:app --reload
```

The API will be available at:

- `http://127.0.0.1:8000`
- Swagger docs: `http://127.0.0.1:8000/docs`
- ReDoc: `http://127.0.0.1:8000/redoc`

## Run the Frontend

In a separate terminal, start Streamlit:

```powershell
streamlit run frontend.py
```

The frontend sends prediction requests to:

```text
http://127.0.0.1:8000/predict
```

Make sure the FastAPI backend is running before using the Streamlit app.

## API Endpoints

### `GET /`

Returns a welcome message.

### `GET /health`

Returns application health information:

- API status
- model version
- whether the model loaded successfully

### `POST /predict`

Accepts patient data and returns a prediction.

Example request body:

```json
{
  "age": 30,
  "sex": 1,
  "cp": 2,
  "trestbps": 120,
  "chol": 200,
  "fbs": 0,
  "restecg": 1,
  "thalach": 150,
  "exang": 0,
  "oldpeak": 1.0,
  "slope": 1,
  "ca": 0,
  "thal": 2
}
```

Example response:

```json
{
  "prediction": 1
}
```

## Input Fields

The API expects these fields:

- `age`: age of the patient
- `sex`: `0` = female, `1` = male
- `cp`: chest pain type
- `trestbps`: resting blood pressure
- `chol`: serum cholesterol
- `fbs`: fasting blood sugar greater than 120 mg/dl
- `restecg`: resting electrocardiographic result
- `thalach`: maximum heart rate achieved
- `exang`: exercise induced angina
- `oldpeak`: ST depression induced by exercise
- `slope`: slope of the peak exercise ST segment
- `ca`: number of major vessels colored by fluoroscopy
- `thal`: thalassemia category

## How It Works

1. The frontend collects patient data.
2. The data is sent to the FastAPI `/predict` endpoint.
3. FastAPI validates the payload using `schema/user_input.py`.
4. The backend loads the trained model through `model/predict.py`.
5. The model returns a prediction.
6. The API sends the prediction back to the frontend.

## Notes

- The trained model file `model/heartdetection.pkl` is required for the app to run.
- `scikit-learn` should stay aligned with the version used to save the model.
- Start the FastAPI backend before using the Streamlit frontend.
