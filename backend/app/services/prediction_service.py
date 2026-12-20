
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[3]
ML_SRC_PATH = BASE_DIR / "machine-learning" / "src"

sys.path.insert(0, str(ML_SRC_PATH))

from predict import predire_donnees


CHAMPS_OBLIGATOIRES = [
    "gender",
    "age",
    "hypertension",
    "heart_disease",
    "smoking_history",
    "bmi",
    "HbA1c_level",
    "blood_glucose_level"
]


def effectuer_prediction(donnees: dict):

    champs_manquants = [
        champ
        for champ in CHAMPS_OBLIGATOIRES
        if donnees.get(champ) is None
    ]

    if champs_manquants:
        raise ValueError(
            f"Informations manquantes : {', '.join(champs_manquants)}"
        )

    resultat = predire_donnees(donnees)

    return resultat
