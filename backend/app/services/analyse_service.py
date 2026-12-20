
from sqlalchemy.orm import Session

from app.models.analyse import Analyse
from app.models.donnee_extraite import DonneeExtraite
from app.services.prediction_service import effectuer_prediction


def effectuer_et_enregistrer_analyse(
    db: Session,
    donnees_id: int
):
    # 1. Récupérer les données enregistrées
    donnees = db.query(DonneeExtraite).filter(
        DonneeExtraite.id == donnees_id
    ).first()

    if donnees is None:
        raise ValueError("Données introuvables.")

    # 2. Vérifier que les données ont été validées
    if not donnees.validee:
        raise ValueError("Les données doivent être validées.")

    # 3. Préparer les données pour le modèle ML
    donnees_dict = {
        "gender": donnees.gender,
        "age": float(donnees.age),
        "hypertension": donnees.hypertension,
        "heart_disease": donnees.heart_disease,
        "smoking_history": donnees.smoking_history,
        "bmi": float(donnees.bmi),
        "HbA1c_level": float(donnees.hba1c_level),
        "blood_glucose_level": float(donnees.blood_glucose_level)
    }

    # 4. Effectuer la prédiction
    resultat = effectuer_prediction(donnees_dict)

    # 5. Enregistrer le résultat
    nouvelle_analyse = Analyse(
        donnees_id=donnees.id,
        classe_predite=resultat["classe_predite"],
        probabilite_classe_0=resultat["probabilite_classe_0"],
        probabilite_classe_1=resultat["probabilite_classe_1"]
    )

    try:
        db.add(nouvelle_analyse)
        db.commit()
        db.refresh(nouvelle_analyse)

        return nouvelle_analyse

    except Exception:
        db.rollback()
        raise
