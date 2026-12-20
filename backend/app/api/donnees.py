
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel

from app.db.database import get_db
from app.models.document import Document
from app.schemas.prediction import PredictionInput
from app.services.enregistrement_service import enregistrer_donnees

router = APIRouter()


class DonneesEnregistrement(PredictionInput):
    document_id: int | None = None


@router.post("/donnees")
def creer_donnees(
    donnees: DonneesEnregistrement,
    db: Session = Depends(get_db)
):
    donnees_dict = donnees.model_dump(exclude={"document_id"})

    try:
        if donnees.document_id is not None:
            document = db.query(Document).filter(
                Document.id == donnees.document_id
            ).first()

            if document is None:
                raise HTTPException(
                    status_code=404,
                    detail="Document introuvable."
                )

        nouvelle_donnee = enregistrer_donnees(
            db=db,
            donnees=donnees_dict,
            document_id=donnees.document_id
        )

        return {
            "message": "Données enregistrées avec succès.",
            "donnees_id": nouvelle_donnee.id,
            "document_id": nouvelle_donnee.document_id
        }

    except ValueError as erreur:
        raise HTTPException(
            status_code=422,
            detail=str(erreur)
        )

    except HTTPException:
        raise

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Erreur lors de l'enregistrement des données."
        )
