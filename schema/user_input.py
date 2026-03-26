from pydantic import BaseModel, Field
from typing import Literal

class UserInput(BaseModel):
    age: int = Field(..., ge=1, le=120, example=30)
    sex: Literal[0, 1] = Field(..., example=1)
    cp: Literal[0, 1, 2, 3] = Field(..., example=2)
    trestbps: int = Field(..., ge=80, le=250, example=140)
    chol: int = Field(..., ge=100, le=600, example=200)
    fbs: Literal[0, 1] = Field(..., example=0)
    restecg: Literal[0, 1, 2] = Field(..., example=1)
    thalach: int = Field(..., ge=60, le=220, example=150)
    exang: Literal[0, 1] = Field(..., example=0)
    oldpeak: float = Field(..., ge=0.0, le=10.0, example=1.0)
    slope: Literal[0, 1, 2] = Field(..., example=1)
    ca: int = Field(..., ge=0, le=4, example=0)
    thal: Literal[0, 1, 2, 3] = Field(..., example=2)
