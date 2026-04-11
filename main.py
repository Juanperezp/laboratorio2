from fastapi import FastAPI
from api import personal, formacion

app = FastAPI(title="API Evaluación 2")

app.include_router(personal.router)
app.include_router(formacion.router)