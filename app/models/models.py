from sqlalchemy import Column, String, Integer, ForeignKey, Boolean, Date, DateTime
from sqlalchemy.orm import relationship
from app.database import Base
from datetime import datetime

class TemporalModel:
    """Mixin para añadir campos de validez temporal (SCD Tipo 2)"""
    valido_desde = Column(DateTime, default=datetime.utcnow, nullable=False)
    valido_hasta = Column(DateTime, nullable=True) # NULL significa que es el registro actual

class ComunidadAutonoma(Base):
    __tablename__ = "comunidades_autonomas"
    id = Column(Integer, primary_key=True)
    descripcion = Column(String, nullable=False)

class Provincia(Base):
    __tablename__ = "provincias"
    id = Column(Integer, primary_key=True)
    descripcion = Column(String, nullable=False)
    comunidad_id = Column(Integer, ForeignKey("comunidades_autonomas.id"))

class Localidad(Base):
    __tablename__ = "localidades"
    id = Column(Integer, primary_key=True)
    descripcion = Column(String, nullable=False)
    provincia_id = Column(Integer, ForeignKey("provincias.id"))

class Pais(Base):
    __tablename__ = "paises"
    id = Column(Integer, primary_key=True)
    descripcion = Column(String, nullable=False)

class EstadoEntidad(Base):
    __tablename__ = "estados_entidad"
    id = Column(Integer, primary_key=True)
    descripcion = Column(String, nullable=False)

class TipoUnidad(Base):
    __tablename__ = "tipos_unidad"
    id = Column(Integer, primary_key=True)
    descripcion = Column(String, nullable=False)

class UnidadOrganica(Base, TemporalModel):
    __tablename__ = "unidades_organicas"
    # Usamos una PK compuesta para permitir múltiples versiones del mismo código DIR3
    id_version = Column(Integer, primary_key=True, autoincrement=True)
    codigo = Column(String(9), nullable=False, index=True)
    denominacion = Column(String, nullable=False)
    nivel_jerarquico = Column(Integer)
    codigo_raiz = Column(String(9), nullable=True)
    codigo_superior = Column(String(9), nullable=True)
    estado_id = Column(Integer, ForeignKey("estados_entidad.id"))
    fecha_alta_oficial = Column(Date) # Fecha de alta en el DIR3 original
    tipo_unidad_id = Column(Integer, ForeignKey("tipos_unidad.id"))
    pais_id = Column(Integer, ForeignKey("paises.id"))
    provincia_id = Column(Integer, ForeignKey("provincias.id"))
    localidad_id = Column(Integer, ForeignKey("localidades.id"))

    estado = relationship("EstadoEntidad")
    pais = relationship("Pais")
    provincia = relationship("Provincia")
    localidad = relationship("Localidad")

class Oficina(Base, TemporalModel):
    __tablename__ = "oficinas"
    id_version = Column(Integer, primary_key=True, autoincrement=True)
    codigo = Column(String(9), nullable=False, index=True)
    denominacion = Column(String, nullable=False)
    estado_id = Column(Integer, ForeignKey("estados_entidad.id"))
    fecha_alta_oficial = Column(Date)
    unidad_responsable_codigo = Column(String(9))
    pais_id = Column(Integer, ForeignKey("paises.id"))
    provincia_id = Column(Integer, ForeignKey("provincias.id"))
    localidad_id = Column(Integer, ForeignKey("localidades.id"))
    es_sir = Column(Boolean, default=False)

    estado = relationship("EstadoEntidad")
    pais = relationship("Pais")
    provincia = relationship("Provincia")
    localidad = relationship("Localidad")
