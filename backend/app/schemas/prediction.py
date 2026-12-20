
from pydantic import BaseModel


class PredictionInput(BaseModel):

    gender: str | None = None
    age: float | None = None
    hypertension: int | None = None
    heart_disease: int | None = None
    smoking_history: str | None = None
    bmi: float | None = None
    HbA1c_level: float | None = None
    blood_glucose_level: float | None = None
