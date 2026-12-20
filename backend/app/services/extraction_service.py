
import pymupdf
import pytesseract
from PIL import Image
from pathlib import Path


pytesseract.pytesseract.tesseract_cmd = (
    r"C:\Program Files\Tesseract-OCR\tesseract.exe"
)


def extraire_texte_pdf(chemin_fichier: str) -> str:
    """
    Extrait le texte d'un document PDF classique.
    """

    texte_complet = ""

    with pymupdf.open(chemin_fichier) as document:
        for page in document:
            texte_complet += page.get_text() + "\n"

    return texte_complet.strip()







def extraire_texte_image(chemin_fichier: str) -> str:
    """
    Extrait le texte d'une image grâce à Tesseract OCR.
    """

    image = Image.open(chemin_fichier)

    texte = pytesseract.image_to_string(
        image,
        lang="fra+eng"
    )

    return texte.strip()

def extraire_texte_pdf_avec_ocr(chemin_fichier: str) -> str:
    """
    Extrait le texte d'un PDF.
    Utilise OCR si le PDF ne contient pas de texte exploitable.
    """

    texte = extraire_texte_pdf(chemin_fichier)

    if texte:
        return texte

    texte_ocr = ""

    with pymupdf.open(chemin_fichier) as document:
        for page in document:
            pix = page.get_pixmap(dpi=300)

            image = Image.frombytes(
                "RGB",
                [pix.width, pix.height],
                pix.samples
            )

            texte_ocr += pytesseract.image_to_string(
                image,
                lang="fra+eng"
            ) + "\n"

    return texte_ocr.strip()






def extraire_texte_document(chemin_fichier: str) -> str:
    """
    Identifie le format du document et utilise
    la méthode d'extraction appropriée.
    """

    extension = Path(chemin_fichier).suffix.lower()

    if extension == ".pdf":
        return extraire_texte_pdf_avec_ocr(chemin_fichier)

    elif extension in [".png", ".jpg", ".jpeg", ".tiff", ".bmp"]:
        return extraire_texte_image(chemin_fichier)

    else:
        raise ValueError("Format de document non pris en charge.")
