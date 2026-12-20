
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.schemas.prediction import PredictionInput
from app.services.modification_service import modifier_donnees

router = APIRouter()


@router.put("/donnees/{donnees_id}")
def mettre_a_jour_donnees(
    donnees_id: int,
    nouvelles_donnees: PredictionInput,
    db: Session = Depends(get_db)
):
    donnees_dict = nouvelles_donnees.model_dump()

    try:
        nouvelle_donnee = modifier_donnees(
            db=db,
            donnees_id=donnees_id,
            nouvelles_donnees=donnees_dict
        )

        return {
            "message": "Données modifiées avec succès.",
            "ancien_donnees_id": donnees_id,
            "nouveau_donnees_id": nouvelle_donnee.id,
            "validee": nouvelle_donnee.validee
        }

    except ValueError as erreur:
        raise HTTPException(
            status_code=422,
            detail=str(erreur)
        )

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Erreur lors de la modification des données."
        )
