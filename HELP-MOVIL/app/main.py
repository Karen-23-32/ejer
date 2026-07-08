from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app import crud

app = FastAPI(
    title="Help Movil",
    version="1.0.0"
)

@app.get("/")
def inicio():
    return {"mensaje": "Bienvenido a Help Movil"}

@app.get("/usuarios")
def usuarios(db: Session = Depends(get_db)):
    return crud.obtener_usuarios(db)

@app.get("/conductores")
def conductores():
    return {"mensaje": "Endpoint de conductores"}

@app.get("/pasajeros")
def pasajeros():
    return {"mensaje": "Endpoint de pasajeros"}

@app.get("/vehiculos")
def vehiculos():
    return {"mensaje": "Endpoint de vehículos"}

@app.get("/viajes")
def viajes():
    return {"mensaje": "Endpoint de viajes"}