

from sqlalchemy.orm import Session

from app.models.donnee_extraite import DonneeExtraite


def enregistrer_donnees(
    db: Session,
    donnees: dict,
    document_id: int | None = None
):
    nouvelle_donnee = DonneeExtraite(
        document_id=document_id,
        gender=donnees.get("gender"),
        age=donnees.get("age"),
        hypertension=donnees.get("hypertension"),
        heart_disease=donnees.get("heart_disease"),
        smoking_history=donnees.get("smoking_history"),
        bmi=donnees.get("bmi"),
        hba1c_level=donnees.get("HbA1c_level"),
        blood_glucose_level=donnees.get("blood_glucose_level"),
        validee=False
    )

    try:
        db.add(nouvelle_donnee)
        db.commit()
        db.refresh(nouvelle_donnee)
        return nouvelle_donnee

    except Exception:
        db.rollback()
        raise
