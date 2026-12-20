
from sqlalchemy import Column, Integer, String, Numeric, Boolean, DateTime, ForeignKey
from sqlalchemy.sql import func

from app.db.database import Base


class DonneeExtraite(Base):
    __tablename__ = "donnees_extraites"

    id = Column(Integer, primary_key=True, index=True)

    document_id = Column(Integer, ForeignKey("documents.id", ondelete="CASCADE"), nullable=True)

    gender = Column(String(30))
    age = Column(Numeric(5, 2))
    hypertension = Column(Integer)
    heart_disease = Column(Integer)
    smoking_history = Column(String(50))
    bmi = Column(Numeric(5, 2))
    hba1c_level = Column(Numeric(5, 2))
    blood_glucose_level = Column(Numeric(7, 2))

    validee = Column(Boolean, default=False)

    date_creation = Column(
        DateTime,
        server_default=func.now()
    )
