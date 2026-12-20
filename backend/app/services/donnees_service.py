
import re


def extraire_donnees_medicales(texte: str) -> dict:
    """
    Récupère les informations médicales présentes
    dans un texte extrait d'un PDF ou d'une image.

    Les informations absentes restent à None.
    """

    donnees = {
        "gender": None,
        "age": None,
        "hypertension": None,
        "heart_disease": None,
        "smoking_history": None,
        "bmi": None,
        "HbA1c_level": None,
        "blood_glucose_level": None
    }

    # 1. Récupération de l'âge
    age = re.search(
        r"âge\s*[:\-]?\s*(\d+(?:[.,]\d+)?)\s*ans",
        texte,
        re.IGNORECASE
    )

    if age:
        donnees["age"] = float(age.group(1).replace(",", "."))

    # 2. Récupération de l'HbA1c
    hba1c = re.search(
        r"(?:HbA1c|hémoglobine glyquée)"
        r"\s*[:\-]?\s*(\d+(?:[.,]\d+)?)",
        texte,
        re.IGNORECASE
    )

    if hba1c:
        donnees["HbA1c_level"] = float(
            hba1c.group(1).replace(",", ".")
        )

    # 3. Récupération de la glycémie
    glycemie = re.search(
        r"glycémie(?:\s+à\s+jeun)?"
        r"\s*[:\-]?\s*(\d+(?:[.,]\d+)?)",
        texte,
        re.IGNORECASE
    )

    if glycemie:
        donnees["blood_glucose_level"] = float(
            glycemie.group(1).replace(",", ".")
        )

    # 4. Récupération de l'IMC
    imc = re.search(
        r"(?:IMC|indice de masse corporelle)"
        r"\s*[:\-]?\s*(\d+(?:[.,]\d+)?)",
        texte,
        re.IGNORECASE
    )

    if imc:
        donnees["bmi"] = float(
            imc.group(1).replace(",", ".")
        )

    return donnees
