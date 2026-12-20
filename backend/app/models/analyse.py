
from sqlalchemy import Column, Integer, Numeric, DateTime, ForeignKey
from sqlalchemy.sql import func

from app.db.database import Base


class Analyse(Base):
    __tablename__ = "analyses"

    id = Column(Integer, primary_key=True, index=True)

    donnees_id = Column(
        Integer,
        ForeignKey("donnees_extraites.id", ondelete="RESTRICT"),
        nullable=False
    )

    classe_predite = Column(Integer, nullable=False)

    probabilite_classe_0 = Column(Numeric(7, 6), nullable=False)

    probabilite_classe_1 = Column(Numeric(7, 6), nullable=False)

    date_analyse = Column(
        DateTime,
        server_default=func.now()
    )
