from pydantic import BaseModel
from datetime import date, time


class UsuarioBase(BaseModel):
    nombre: str
    apellido_pat: str
    apellido_mat: str | None = None
    matricula: str
    correo: str
    contrasena: str
    telefono: str
    fecha_nacimiento: date
    id_tipo: int


class UsuarioCreate(UsuarioBase):
    pass


class Usuario(UsuarioBase):
    id_usuario: int

    class Config:
        from_attributes = True


class ConductorBase(BaseModel):
    id_usuario: int
    num_licencia: str


class ConductorCreate(ConductorBase):
    pass


class Conductor(ConductorBase):
    id_conductor: int

    class Config:
        from_attributes = True


class PasajeroBase(BaseModel):
    id_usuario: int


class PasajeroCreate(PasajeroBase):
    pass


class Pasajero(PasajeroBase):
    id_pasajero: int

    class Config:
        from_attributes = True


class VehiculoBase(BaseModel):
    id_conductor: int
    modelo: str
    marca: str
    color: str
    capacidad: int
    placas: str


class VehiculoCreate(VehiculoBase):
    pass


class Vehiculo(VehiculoBase):
    id_vehiculo: int

    class Config:
        from_attributes = True


class ViajeBase(BaseModel):
    id_conductor: int
    origen: str
    destino: str
    fecha: date
    hora: time
    lugares_disponibles: int
    costo: float
    id_estado: int


class ViajeCreate(ViajeBase):
    pass


class Viaje(ViajeBase):
    id_viaje: int

    class Config:
        from_attributes = True