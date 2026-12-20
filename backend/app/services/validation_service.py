
from sqlalchemy.orm import Session

from app.models.donnee_extraite import DonneeExtraite


CHAMPS_OBLIGATOIRES = {
    "gender": "Sexe",
    "age": "Âge",
    "hypertension": "Hypertension",
    "heart_disease": "Maladie cardiaque",
    "smoking_history": "Historique de tabagisme",
    "bmi": "IMC",
    "hba1c_level": "HbA1c",
    "blood_glucose_level": "Glycémie"
}


def valider_donnees(
    db: Session,
    donnees_id: int
):
    donnees = db.query(DonneeExtraite).filter(
        DonneeExtraite.id == donnees_id
    ).first()

    if donnees is None:
        raise ValueError("Données introuvables.")

    champs_manquants = [
        nom
        for champ, nom in CHAMPS_OBLIGATOIRES.items()
        if getattr(donnees, champ) is None
    ]

    if champs_manquants:
        raise ValueError(
            "Informations manquantes : "
            + ", ".join(champs_manquants)
        )

    try:
        donnees.validee = True
        db.commit()
        db.refresh(donnees)

        return donnees

    except Exception:
        db.rollback()
        raise
