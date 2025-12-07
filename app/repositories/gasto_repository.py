from app.db import get_session
from app.models.gasto import Gasto
from sqlalchemy import func

class GastoRepository:
    def __init__(self):
        self.session = get_session()

    def registrar_gasto(self, usuario_whatsapp, monto, fecha, descripcion=None, categoria_nombre=None):
        gasto = Gasto(
            usuario_whatsapp=usuario_whatsapp,
            monto=monto,
            fecha=fecha,
            descripcion=descripcion,
            categoria_nombre=categoria_nombre.upper() if categoria_nombre else None
        )
        self.session.add(gasto)
        self.session.commit()
        return gasto

    def listar_gastos_por_usuario(self, usuario_whatsapp):
        return self.session.query(Gasto).filter_by(usuario_whatsapp=usuario_whatsapp).all()

    def obtener_total_gastos_por_usuario(self, usuario_whatsapp):
        total = self.session.query(func.sum(Gasto.monto)).filter_by(usuario_whatsapp=usuario_whatsapp).scalar()
        return total if total else 0

    def listar_gastos_por_categoria(self, usuario_whatsapp, categoria_nombre):
        return self.session.query(Gasto).filter_by(usuario_whatsapp=usuario_whatsapp, categoria_nombre=categoria_nombre.upper()).all()

    def listar_gastos_por_categoria_y_rango_fechas(self, usuario_whatsapp, categoria_nombre, fecha_inicio, fecha_fin):
        return self.session.query(Gasto).filter(
            Gasto.usuario_whatsapp == usuario_whatsapp,
            Gasto.categoria_nombre == categoria_nombre.upper(),
            Gasto.fecha >= fecha_inicio,
            Gasto.fecha <= fecha_fin
        ).all()

    def obtener_total_gastos_del_mes_por_categoria(self, usuario_whatsapp, anio, mes):
        from sqlalchemy import extract
        from app.models.categoria import Categoria
        
        resultados = self.session.query(
            Categoria.nombre,
            func.sum(Gasto.monto)
        ).join(Gasto, Categoria.nombre == Gasto.categoria_nombre).filter(
            Gasto.usuario_whatsapp == usuario_whatsapp,
            extract('year', Gasto.fecha) == anio,
            extract('month', Gasto.fecha) == mes
        ).group_by(Categoria.nombre).all()
        
        return resultados
