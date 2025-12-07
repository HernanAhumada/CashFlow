# app/models/usuario.py
from sqlalchemy import Column, String, TIMESTAMP
from sqlalchemy.orm import relationship
from app.models.base import Base

class Usuario(Base):
    __tablename__ = "usuarios"

    whatsapp = Column(String(20), primary_key=True)
    nombre = Column(String(100), nullable=False)
    email = Column(String(150), nullable=True)
    fecha_registro = Column(TIMESTAMP)
    fecha_baja = Column(TIMESTAMP, nullable=True)
    
    # Relación con gastos
    gastos = relationship("Gasto", back_populates="usuario")
