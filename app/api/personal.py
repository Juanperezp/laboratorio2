from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from db.db import get_db
import crud.personal as crud
import schemas.personal as schemas

router = APIRouter(prefix="/personal", tags=["Personal"])

@router.post("/", response_model=schemas.PersonalOut)
def crear(data: schemas.PersonalCreate, db: Session = Depends(get_db)):
    return crud.crear(db, data)

@router.get("/", response_model=list[schemas.PersonalOut])
def listar(db: Session = Depends(get_db)):
    return crud.listar(db)

@router.get("/{id}", response_model=schemas.PersonalOut)
def obtener(id: int, db: Session = Depends(get_db)):
    obj = crud.obtener(db, id)
    if not obj:
        raise HTTPException(status_code=404, detail="No encontrado")
    return obj

@router.put("/{id}")
def actualizar(id: int, data: schemas.PersonalUpdate, db: Session = Depends(get_db)):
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