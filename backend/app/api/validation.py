
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.services.validation_service import valider_donnees

router = APIRouter()


@router.post("/donnees/{donnees_id}/valider")
def valider(
    donnees_id: int,
    db: Session = Depends(get_db)
):
    try:
        donnees = valider_donnees(
            db=db,
            donnees_id=donnees_id
        )

        return {
            "message": "Données validées avec succès.",
            "donnees_id": donnees.id,
            "validee": donnees.validee
        }

    except ValueError as erreur:
        raise HTTPException(
            status_code=422,
            detail=str(erreur)
        )

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Erreur lors de la validation des données."
        )
