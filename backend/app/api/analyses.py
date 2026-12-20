
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.services.analyse_service import effectuer_et_enregistrer_analyse

router = APIRouter()


@router.post("/analyses/{donnees_id}")
def lancer_analyse(
    donnees_id: int,
    db: Session = Depends(get_db)
):
    try:
        analyse = effectuer_et_enregistrer_analyse(
            db=db,
            donnees_id=donnees_id
        )

        return {
            "message": "Analyse effectuée et enregistrée avec succès.",
            "analyse": {
                "id": analyse.id,
                "donnees_id": analyse.donnees_id,
                "classe_predite": analyse.classe_predite,
                "probabilite_classe_0": float(
                    analyse.probabilite_classe_0
                ),
                "probabilite_classe_1": float(
                    analyse.probabilite_classe_1
                ),
                "date_analyse": analyse.date_analyse
            }
        }

    except ValueError as erreur:
        raise HTTPException(
            status_code=422,
            detail=str(erreur)
        )

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Une erreur est survenue pendant l'analyse."
        )
