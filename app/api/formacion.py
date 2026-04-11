from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from db.db import get_db
import crud.formacion as crud
import schemas.formacion as schemas

router = APIRouter(prefix="/formacion", tags=["Formacion"])

@router.post("/")
def crear(data: schemas.FormacionCreate, db: Session = Depends(get_db)):
    return crud.crear(db, data)

@router.get("/")
def listar(db: Session = Depends(get_db)):
    return crud.listar(db)

@router.get("/{id}")
def obtener(id: int, db: Session = Depends(get_db)):
    obj = crud.obtener(db, id)
    if not obj:
        raise HTTPException(status_code=404, detail="No encontrado")
    return obj

@router.put("/{id}")
def actualizar(id: int, data: schemas.FormacionUpdate, db: Session = Depends(get_db)):
    obj = crud.obtener(db, id)
    if not obj:
        raise HTTPException(status_code=404, detail="No encontrado")
    return crud.actualizar(db, id, data)

@router.delete("/{id}")
def eliminar(id: int, db: Session = Depends(get_db)):
    obj = crud.obtener(db, id)
    if not obj:
        raise HTTPException(status_code=404, detail="No encontrado")
    crud.eliminar(db, id)
    return {"mensaje": "Eliminado correctamente"}