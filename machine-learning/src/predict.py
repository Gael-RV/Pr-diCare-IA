
import pandas as pd
import joblib

from pathlib import Path


# Chemins du projet
BASE_DIR = Path(__file__).resolve().parent.parent

MODEL_PATH = BASE_DIR / "models" / "diabetes_model.joblib"


# Vérifier que le modèle existe
if not MODEL_PATH.exists():
    raise FileNotFoundError(
        f"Modèle introuvable : {MODEL_PATH}. "
        "Exécute d'abord train.py."
    )


# Charger le modèle entraîné
modele = joblib.load(MODEL_PATH)


# Colonnes attendues par le modèle
colonnes_attendues = [
    "gender",
    "age",
    "hypertension",
    "heart_disease",
    "smoking_history",
    "bmi",
    "HbA1c_level",
    "blood_glucose_level"
]


def predire_donnees(donnees: dict):

    # Vérifier les informations manquantes
    colonnes_manquantes = [
        colonne
        for colonne in colonnes_attendues
        if colonne not in donnees
    ]

    if colonnes_manquantes:
        raise ValueError(
            f"Informations manquantes : {colonnes_manquantes}"
        )

    # Transformer les données en DataFrame
    nouvelles_donnees = pd.DataFrame(
        [donnees],
        columns=colonnes_attendues
    )

    # Obtenir la classe prédite
    prediction = modele.predict(nouvelles_donnees)[0]

    # Obtenir les probabilités
    probabilites = modele.predict_proba(nouvelles_donnees)[0]

    # Préparer le résultat
    resultat = {
        "classe_predite": int(prediction),
        "probabilite_classe_0": float(probabilites[0]),
        "probabilite_classe_1": float(probabilites[1])
    }

    return resultat


# Exemple d'utilisation
if __name__ == "__main__":

    profil_test = {
        "gender": "Female",
        "age": 44,
        "hypertension": 0,
        "heart_disease": 0,
        "smoking_history": "never",
        "bmi": 29.5,
        "HbA1c_level": 6.8,
        "blood_glucose_level": 145
    }

    resultat = predire_donnees(profil_test)

    print("\nRésultat de la prédiction :")
    print(resultat)
