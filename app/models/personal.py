from sqlalchemy import Column, Integer, String, Boolean
from app.db.database import Base

class Personal(Base):
    __tablename__ = "personal"
    __table_args__ = {"schema": "grupo_11"}

    idPersona = Column(Integer, primary_key=True, index=True)
    idCargo = Column(Integer)
    nombre = Column(String(50))
    documento = Column(String(50))
    correo = Column(String(50))
    telefono = Column(String(50))
    estado = Column(Boolean)