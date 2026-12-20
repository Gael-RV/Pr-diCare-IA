
import pandas as pd
import joblib

from pathlib import Path

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, confusion_matrix


# Chemins du projet
BASE_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = BASE_DIR / "data" / "processed" / "dataset.csv"
MODEL_PATH = BASE_DIR / "models" / "diabetes_model.joblib"


# Chargement des données
df = pd.read_csv(DATA_PATH)

print("Dimensions du dataset :", df.shape)


# Séparation des variables
X = df.drop("diabetes", axis=1)
y = df["diabetes"]


# Colonnes catégorielles et numériques
colonnes_categorielles = ["gender", "smoking_history"]

colonnes_numeriques = [
    "age",
    "hypertension",
    "heart_disease",
    "bmi",
    "HbA1c_level",
    "blood_glucose_level"
]


# Séparation entraînement / test
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)


# Préprocesseur
preprocesseur = ColumnTransformer(
    transformers=[
        (
            "categoriel",
            OneHotEncoder(handle_unknown="ignore"),
            colonnes_categorielles
        ),
        (
            "numerique",
            StandardScaler(),
            colonnes_numeriques
        )
    ]
)


# Pipeline complet
modele = Pipeline(
    steps=[
        ("preprocesseur", preprocesseur),
        (
            "classificateur",
            LogisticRegression(max_iter=1000)
        )
    ]
)


# Entraînement
print("\nEntraînement du modèle...")
modele.fit(X_train, y_train)


# Évaluation
y_pred = modele.predict(X_test)

print("\nRapport de classification :")
print(classification_report(y_test, y_pred))

print("\nMatrice de confusion :")
print(confusion_matrix(y_test, y_pred))


# Sauvegarde
MODEL_PATH.parent.mkdir(parents=True, exist_ok=True)

joblib.dump(modele, MODEL_PATH)

print("\nModèle sauvegardé :", MODEL_PATH)
