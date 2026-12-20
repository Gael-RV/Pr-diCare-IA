
from sqlalchemy import Column, Integer, String, Text, DateTime
from sqlalchemy.sql import func

from app.db.database import Base


class Document(Base):
    __tablename__ = "documents"

    id = Column(Integer, primary_key=True, index=True)

    nom_fichier = Column(String(255), nullable=False)

    chemin_fichier = Column(Text, nullable=False)

    type_fichier = Column(String(50), nullable=False)

    date_importation = Column(
        DateTime,
        server_default=func.now()
    )

    statut_extraction = Column(
        String(30),
        server_default="EN_ATTENTE"
    )
