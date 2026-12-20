
from fastapi import APIRouter, HTTPException
from app.schemas.prediction import PredictionInput
from app.services.prediction_service import effectuer_prediction

router = APIRouter()


@router.post("/predict")
def predire(donnees: PredictionInput):

    donnees_dict = donnees.model_dump()

    try:
        resultat = effectuer_prediction(donnees_dict)

        return {
            "message": "Estimation statistique effectuée",
            "resultat": resultat
        }

    except ValueError as erreur:
        raise HTTPException(
            status_code=422,
            detail=str(erreur)
        )
