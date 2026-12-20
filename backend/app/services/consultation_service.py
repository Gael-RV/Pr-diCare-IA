
from sqlalchemy.orm import Session

from app.models.donnee_extraite import DonneeExtraite


def recuperer_donnees(
    db: Session,
    donnees_id: int
):
    donnees = db.query(DonneeExtraite).filter(
        DonneeExtraite.id == donnees_id
    ).first()

    return donnees
