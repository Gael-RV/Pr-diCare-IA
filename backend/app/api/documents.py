
from fastapi import APIRouter, UploadFile, File, HTTPException, Depends
from sqlalchemy.orm import Session
from pathlib import Path
from uuid import uuid4

from app.db.database import get_db
from app.models.document import Document
from app.services.extraction_service import extraire_texte_document
from app.services.donnees_service import extraire_donnees_medicales

router = APIRouter()

BASE_DIR = Path(__file__).resolve().parents[2]
DOSSIER_UPLOADS = BASE_DIR / "uploads"

FORMATS_AUTORISES = [
    ".pdf", ".png", ".jpg", ".jpeg", ".tiff", ".bmp"
]

TAILLE_MAX = 10 * 1024 * 1024


@router.post("/documents/extraire")
async def extraire_document(
    fichier: UploadFile = File(...),
    db: Session = Depends(get_db)
):
    extension = Path(fichier.filename or "").suffix.lower()

    if extension not in FORMATS_AUTORISES:
        raise HTTPException(
            status_code=400,
            detail="Format de fichier non pris en charge."
        )

    contenu = await fichier.read()

    if not contenu:
        raise HTTPException(
            status_code=400,
            detail="Le fichier est vide."
        )

    if len(contenu) > TAILLE_MAX:
        raise HTTPException(
            status_code=400,
            detail="Le fichier dépasse la limite de 10 Mo."
        )

    DOSSIER_UPLOADS.mkdir(parents=True, exist_ok=True)

    nom_fichier = f"{uuid4().hex}{extension}"
    chemin_fichier = DOSSIER_UPLOADS / nom_fichier

    chemin_fichier.write_bytes(contenu)

    try:
        texte = extraire_texte_document(str(chemin_fichier))

        if not texte.strip():
            raise HTTPException(
                status_code=422,
                detail="Aucun texte exploitable n'a été trouvé."
            )

        donnees = extraire_donnees_medicales(texte)

        nouveau_document = Document(
            nom_fichier=fichier.filename,
            chemin_fichier=str(chemin_fichier),
            type_fichier=extension,
            statut_extraction="TERMINEE"
        )

        db.add(nouveau_document)
        db.commit()
        db.refresh(nouveau_document)

        champs_manquants = [
            champ
            for champ, valeur in donnees.items()
            if valeur is None
        ]

        return {
            "message": "Document traité avec succès.",
            "document_id": nouveau_document.id,
            "donnees_extraites": donnees,
            "champs_manquants": champs_manquants
        }

    except HTTPException:
        raise

    except Exception:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail="Erreur lors du traitement du document."
        )
