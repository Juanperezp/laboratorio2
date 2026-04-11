from fastapi import FastAPI
from app.db.database import engine, Base
from app.api import personal, formacion

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Sistema de Laboratorios", version="1.0.0")

app.include_router(personal.router, prefix="/personal", tags=["Personal"])
app.include_router(formacion.router, prefix="/formacion", tags=["Formacion"])

@app.get("/")
def root():
    return {"mensaje": "Servicio web de laboratorios funcionando"}

