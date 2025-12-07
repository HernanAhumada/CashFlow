from app.db import get_session
from app.models.categoria import Categoria
from datetime import datetime

class CategoriaRepository:
    def __init__(self):
        self.session = get_session()

    def crear_categoria(self, nombre, descripcion=None):
        nombre_upper = nombre.upper()
        categoria = Categoria(nombre=nombre_upper, descripcion=descripcion, fecha_creacion=datetime.now())
        self.session.add(categoria)
        self.session.commit()
        return categoria

    def listar_categorias(self):
        return self.session.query(Categoria).all()

    def buscar_por_nombre(self, nombre):
        return self.session.query(Categoria).filter_by(nombre=nombre.upper()).first()
