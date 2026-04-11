from app.models.personal import Personal

# ✅ Crear
def crear(db, data):
    nuevo = Personal(**data.dict())
    db.add(nuevo)
    db.commit()
    db.refresh(nuevo)
    return nuevo

def listar(db):
    return db.query(Personal).all()

def obtener(db, id):
    return db.query(Personal).filter(Personal.idPersona == id).first()

def actualizar(db, id, data):
    obj = obtener(db, id)
    if obj:
        for key, value in data.dict().items():
            setattr(obj, key, value)
        db.commit()
        db.refresh(obj)
    return obj

def eliminar(db, id):
    obj = obtener(db, id)
    if obj:
        db.delete(obj)
        db.commit()
    return obj