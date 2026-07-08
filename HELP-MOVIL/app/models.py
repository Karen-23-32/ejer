from sqlalchemy import Column, Integer, String, Date, Time, DECIMAL, ForeignKey
from sqlalchemy.orm import relationship
from app.database import Base


class Tipo(Base):
    __tablename__ = "tipo"

    id_tipo = Column(Integer, primary_key=True)
    descripcion = Column(String(30), nullable=False)


class Estado(Base):
    __tablename__ = "estado"

    id_estado = Column(Integer, primary_key=True)
    descripcion = Column(String(30), nullable=False)


class Usuario(Base):
    __tablename__ = "usuarios"

    id_usuario = Column(Integer, primary_key=True)
    nombre = Column(String(50), nullable=False)
    apellido_pat = Column(String(50), nullable=False)
    apellido_mat = Column(String(50))
    matricula = Column(String(20), unique=True)
    correo = Column(String(100), unique=True)
    contrasena = Column(String(100))
    telefono = Column(String(15))
    fecha_nacimiento = Column(Date)

    id_tipo = Column(Integer, ForeignKey("tipo.id_tipo"))


class Pasajero(Base):
    __tablename__ = "pasajeros"

    id_pasajero = Column(Integer, primary_key=True)
    id_usuario = Column(Integer, ForeignKey("usuarios.id_usuario"))


class Conductor(Base):
    __tablename__ = "conductores"

    id_conductor = Column(Integer, primary_key=True)
    id_usuario = Column(Integer, ForeignKey("usuarios.id_usuario"))
    num_licencia = Column(String(30))


class Vehiculo(Base):
    __tablename__ = "vehiculos"

    id_vehiculo = Column(Integer, primary_key=True)
    id_conductor = Column(Integer, ForeignKey("conductores.id_conductor"))
    modelo = Column(String(50))
    marca = Column(String(50))
    color = Column(String(30))
    capacidad = Column(Integer)
    placas = Column(String(20))


class Viaje(Base):
    __tablename__ = "viajes"

    id_viaje = Column(Integer, primary_key=True)
    id_conductor = Column(Integer, ForeignKey("conductores.id_conductor"))
    origen = Column(String(100))
    destino = Column(String(100))
    fecha = Column(Date)
    hora = Column(Time)
    lugares_disponibles = Column(Integer)
    costo = Column(DECIMAL(8,2))
    id_estado = Column(Integer, ForeignKey("estado.id_estado"))


class Solicitud(Base):
    __tablename__ = "solicitudes"

    id_solicitud = Column(Integer, primary_key=True)
    id_viaje = Column(Integer, ForeignKey("viajes.id_viaje"))
    id_pasajero = Column(Integer, ForeignKey("pasajeros.id_pasajero"))


class FinalizarViaje(Base):
    __tablename__ = "finalizar_viaje"

    id_finalizado = Column(Integer, primary_key=True)
    id_viaje = Column(Integer, ForeignKey("viajes.id_viaje"))
    pago = Column(DECIMAL(8,2))