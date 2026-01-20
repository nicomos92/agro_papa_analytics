from sqlalchemy import Column, Integer, String, Float
from .db import Base

class ProduccionPapa(Base):
    __tablename__ = "produccion_papa"

    id = Column(Integer, primary_key=True)
    campaña = Column(String)
    provincia = Column(String)
    superficie_cosechada = Column(Float)
    produccion_tn = Column(Float)
    rendimiento = Column(Float)
