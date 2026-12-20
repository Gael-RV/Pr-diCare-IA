
from sqlalchemy.orm import Session

from app.models.analyse import Analyse


def recuperer_historique_analyses(
    db: Session,
    donnees_id: int
):
    analyses = db.query(Analyse).filter(
        Analyse.donnees_id == donnees_id
    ).order_by(
        Analyse.date_analyse.desc()
    ).all()

    return analyses
