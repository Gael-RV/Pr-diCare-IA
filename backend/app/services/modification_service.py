
from sqlalchemy.orm import Session

from app.models.donnee_extraite import DonneeExtraite
from app.services.enregistrement_service import enregistrer_donnees


def modifier_donnees(
    db: Session,
    donnees_id: int,
    nouvelles_donnees: dict
):
    ancienne_donnee = db.query(DonneeExtraite).filter(
        DonneeExtraite.id == donnees_id
    ).first()

    if ancienne_donnee is None:
        raise ValueError("Données introuvables.")

    document_id = ancienne_donnee.document_id

    nouvelle_donnee = enregistrer_donnees(
        db=db,
        donnees=nouvelles_donnees,
        document_id=document_id
    )

    return nouvelle_donnee
