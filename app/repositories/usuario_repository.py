from app.db import get_session
from app.models.usuario import Usuario
from sqlalchemy.exc import IntegrityError
from datetime import datetime

class UsuarioRepository:
    def __init__(self):
        self.session = get_session()

    def crear_usuario(self, whatsapp, nombre, email=None):
        usuario_existente = self.buscar_por_whatsapp(whatsapp)
        
        if usuario_existente:
            if usuario_existente.fecha_baja is None:
                raise ValueError(f"El usuario con whatsapp {whatsapp} ya existe y está activo.")
            else:
                # Reactivar usuario
                usuario_existente.fecha_baja = None
                usuario_existente.nombre = nombre
                usuario_existente.email = email
                self.session.commit()
                return usuario_existente

        try:
            usuario = Usuario(whatsapp=whatsapp, nombre=nombre, email=email, fecha_registro=datetime.now())
            self.session.add(usuario)
            self.session.commit()
            return usuario
        except IntegrityError:
            self.session.rollback()
            raise ValueError(f"El usuario con whatsapp {whatsapp} ya existe.")

    def listar_usuarios(self):
        return self.session.query(Usuario).filter(Usuario.fecha_baja == None).all()

    def buscar_por_whatsapp(self, whatsapp):
        return self.session.query(Usuario).filter_by(whatsapp=whatsapp).first()