from sqlalchemy import Column, Integer, String, Date, ForeignKey
from app.db.database import Base

class Formacion(Base):
    __tablename__ = "formacion"
    __table_args__ = {"schema": "grupo_11"}

    idFormacion = Column(Integer, primary_key=True, index=True)
    idPersona = Column(Integer, ForeignKey("grupo_11.personal.idPersona"))
    nivelDeFormacion = Column(String(50))
    tituloObtenido = Column(String(100))
    institucion = Column(String(100))
    fechaFinal = Column(Date)
    