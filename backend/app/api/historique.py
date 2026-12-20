
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.models.donnee_extraite import DonneeExtraite
from app.services.historique_service import recuperer_historique_analyses

router = APIRouter()


@router.get("/analyses/historique/{donnees_id}")
def consulter_historique(
    donnees_id: int,
    db: Session = Depends(get_db)
):
    donnees = db.query(DonneeExtraite).filter(
        DonneeExtraite.id == donnees_id
    ).first()

    if donnees is None:
        raise HTTPException(
            status_code=404,
            detail="Données introuvables."
        )

    analyses = recuperer_historique_analyses(
        db=db,
        donnees_id=donnees_id
    )

    return {
        "donnees_id": donnees_id,
        "nombre_analyses": len(analyses),
        "historique": [
            {
                "id": analyse.id,
                "classe_predite": analyse.classe_predite,
                "probabilite_classe_0": float(
                    analyse.probabilite_classe_0
                ),
                "probabilite_classe_1": float(
                    analyse.probabilite_classe_1
                ),
                "date_analyse": analyse.date_analyse
            }
            for analyse in analyses
        ]
    }
