# app/models/categoria.py
from sqlalchemy import Column, Integer, String, TIMESTAMP, Text
from sqlalchemy.orm import relationship
from app.models.base import Base

class Categoria(Base):
    __tablename__ = "categorias"
    
    nombre = Column(String(100), primary_key=True)
    id = Column(Integer, autoincrement=True) # Se mantiene id pero no es PK
    descripcion = Column(Text)
    fecha_creacion = Column(TIMESTAMP)

    #Relación con gastos
    gastos = relationship("Gasto", back_populates="categoria")