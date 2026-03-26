from fastapi import FastAPI, HTTPException
from fastapi.responses import JSONResponse
from model.predict import model
from schema.user_input import UserInput
from model.predict import predict_output, modelVersion

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "Welcome to the Heart Disease Prediction API. Use the /predict endpoint to get predictions."}

@app.get("/health")
def health_check():
    return {
        "status": "OK",
        "Version": modelVersion,
        "Model_loaded": model is not None
    }

@app.post("/predict")
def predict_heart_disease(data: UserInput):
    user_input = {
        'age': data.age,
        'sex': data.sex,
        'cp': data.cp,
        'trestbps': data.trestbps,
        'chol': data.chol,
        'fbs': data.fbs,
        'restecg': data.restecg,
        'thalach': data.thalach,
        'exang': data.exang,
        'oldpeak': data.oldpeak,
        'slope': data.slope,
        'ca': data.ca,
        'thal': data.thal
    }
    try:
        prediction = predict_output(user_input)
    except Exception as exc:
        raise HTTPException(status_code=500, detail=f"Prediction failed: {exc}") from exc

    return JSONResponse(status_code=200, content={"prediction": int(prediction)})

