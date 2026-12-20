
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.services.consultation_service import recuperer_donnees

router = APIRouter()


@router.get("/donnees/{donnees_id}")
def consulter_donnees(
    donnees_id: int,
    db: Session = Depends(get_db)
):
    donnees = recuperer_donnees(
        db=db,
        donnees_id=donnees_id
    )

    if donnees is None:
        raise HTTPException(
            status_code=404,
            detail="Données introuvables."
        )

    return {
        "id": donnees.id,
        "document_id": donnees.document_id,
        "gender": donnees.gender,
        "age": float(donnees.age) if donnees.age is not None else None,
        "hypertension": donnees.hypertension,
        "heart_disease": donnees.heart_disease,
        "smoking_history": donnees.smoking_history,
        "bmi": float(donnees.bmi) if donnees.bmi is not None else None,
        "HbA1c_level": float(donnees.hba1c_level) if donnees.hba1c_level is not None else None,
        "blood_glucose_level": float(donnees.blood_glucose_level) if donnees.blood_glucose_level is not None else None,
        "validee": donnees.validee,
        "date_creation": donnees.date_creation
    }
