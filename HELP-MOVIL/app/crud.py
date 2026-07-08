from sqlalchemy.orm import Session
from app import models, schemas


# ===== USUARIOS =====

def obtener_usuarios(db: Session):
    return db.query(models.Usuario).all()


def crear_usuario(db: Session, usuario: schemas.UsuarioCreate):
    nuevo = models.Usuario(**usuario.model_dump())
    db.add(nuevo)
    db.commit()
    db.refresh(nuevo)
    return nuevo


# ===== CONDUCTORES =====

def obtener_conductores(db: Session):
    return db.query(models.Conductor).all()


# ===== PASAJEROS =====

def obtener_pasajeros(db: Session):
    return db.query(models.Pasajero).all()


# ===== VEHICULOS =====

def obtener_vehiculos(db: Session):
    return db.query(models.Vehiculo).all()


# ===== VIAJES =====

def obtener_viajes(db: Session):
    return db.query(models.Viaje).all()