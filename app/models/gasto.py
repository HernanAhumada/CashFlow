from sqlalchemy import Column, Integer, Numeric, Date, Text, ForeignKey, String
from sqlalchemy.orm import relationship
from app.models.base import Base

class Gasto(Base):
    __tablename__ = "gastos"

    id = Column(Integer, primary_key=True)
    monto = Column(Numeric(10,2), nullable=False)
    fecha = Column(Date, nullable=False)
    descripcion = Column(Text)

    usuario_whatsapp = Column(String(20), ForeignKey("usuarios.whatsapp", ondelete="CASCADE"))
    categoria_nombre = Column(String(100), ForeignKey("categorias.nombre", ondelete="SET NULL"))

    # Relaciones
    usuario = relationship("Usuario", back_populates="gastos")
    categoria = relationship("Categoria", back_populates="gastos")