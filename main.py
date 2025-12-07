from app.db import engine, get_session
from app.models.base import Base
from app.repositories.usuario_repository import UsuarioRepository
from app.repositories.categoria_repository import CategoriaRepository
from app.repositories.gasto_repository import GastoRepository
from datetime import date
import app.models # Importar modelos para que SQLAlchemy los reconozca

def main():
    print("Recreando base de datos...")
    # Eliminar tablas existentes para asegurar que se use el nuevo esquema
    Base.metadata.drop_all(bind=engine)
    print("Tablas eliminadas.")
    
    print("Creando tablas en la base de datos...")
    Base.metadata.create_all(bind=engine)
    
    session = get_session()
    
    # Repositorios
    usuario_repo = UsuarioRepository()
    categoria_repo = CategoriaRepository()
    gasto_repo = GastoRepository()
    
    # 1. Crear Usuario
    print("Creando usuario...")
    try:
        usuario = usuario_repo.crear_usuario("3001234567", "Juan Perez", "juan.perez@example.com")
        print(f"Usuario creado: {usuario.nombre} (WhatsApp: {usuario.whatsapp})")
    except ValueError as e:
        print(f"Usuario ya existe: {e}")
        # Buscar el usuario si ya existe para usarlo
        usuario = usuario_repo.buscar_por_whatsapp("3001234567")

    # 2. Crear Categorías
    print("Creando categorías...")
    cat_comida = categoria_repo.crear_categoria("Comida", "Gastos de alimentación")
    cat_transporte = categoria_repo.crear_categoria("Transporte", "Gastos de movilidad")
    print(f"Categorías creadas: {cat_comida.nombre}, {cat_transporte.nombre}")

    # 3. Registrar Gastos
    print("Registrando gastos...")
    gasto1 = gasto_repo.registrar_gasto(usuario.whatsapp, 150.00, date.today(), "Supermercado", cat_comida.nombre)
    gasto2 = gasto_repo.registrar_gasto(usuario.whatsapp, 25.50, date.today(), "Taxi", cat_transporte.nombre)
    print(f"Gastos registrados: {gasto1.descripcion} (${gasto1.monto}), {gasto2.descripcion} (${gasto2.monto})")

    # 4. Consultar Totales
    total = gasto_repo.obtener_total_gastos_por_usuario(usuario.whatsapp)
    print(f"\nTotal gastado por {usuario.nombre}: ${total}")
    
    # 5. Reporte Mensual
    print("\nReporte mensual:")
    reporte = gasto_repo.obtener_total_gastos_del_mes_por_categoria(usuario.whatsapp, date.today().year, date.today().month)
    for cat_nombre, monto in reporte:
        print(f" - {cat_nombre}: ${monto}")

if __name__ == "__main__":
    main()
