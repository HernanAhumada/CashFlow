import pytest
from datetime import date
from app.repositories.usuario_repository import UsuarioRepository
from app.repositories.categoria_repository import CategoriaRepository
from app.repositories.gasto_repository import GastoRepository

@pytest.fixture
def usuario_prueba():
    repo = UsuarioRepository()
    return repo.crear_usuario("555555555", "Test User", "test@example.com")

@pytest.fixture
def categoria_prueba():
    repo = CategoriaRepository()
    return repo.crear_categoria("Test Categoria")

def test_registrar_gasto(usuario_prueba, categoria_prueba):
    repo = GastoRepository()
    gasto = repo.registrar_gasto(
        usuario_whatsapp=usuario_prueba.whatsapp,
        monto=100.50,
        fecha=date.today(),
        descripcion="Almuerzo",
        categoria_nombre=categoria_prueba.nombre
    )
    
    assert gasto.id is not None
    assert gasto.monto == 100.50
    assert gasto.usuario_whatsapp == usuario_prueba.whatsapp
    assert gasto.categoria_nombre == categoria_prueba.nombre

def test_listar_gastos_por_usuario(usuario_prueba):
    repo = GastoRepository()
    repo.registrar_gasto(usuario_prueba.whatsapp, 50, date.today(), "Café")
    repo.registrar_gasto(usuario_prueba.whatsapp, 20, date.today(), "Pan")
    
    gastos = repo.listar_gastos_por_usuario(usuario_prueba.whatsapp)
    assert len(gastos) == 2

def test_obtener_total_gastos(usuario_prueba):
    repo = GastoRepository()
    repo.registrar_gasto(usuario_prueba.whatsapp, 100, date.today())
    repo.registrar_gasto(usuario_prueba.whatsapp, 50.50, date.today())
    
    total = repo.obtener_total_gastos_por_usuario(usuario_prueba.whatsapp)
    assert total == 150.50

def test_listar_gastos_por_categoria(usuario_prueba, categoria_prueba):
    repo = GastoRepository()
    repo.registrar_gasto(usuario_prueba.whatsapp, 100, date.today(), "Gasto Cat 1", categoria_prueba.nombre)
    repo.registrar_gasto(usuario_prueba.whatsapp, 50, date.today(), "Gasto Sin Cat")
    
    gastos = repo.listar_gastos_por_categoria(usuario_prueba.whatsapp, categoria_prueba.nombre)
    assert len(gastos) == 1
    assert gastos[0].descripcion == "Gasto Cat 1"

def test_listar_gastos_por_categoria_y_rango_fechas(usuario_prueba, categoria_prueba):
    repo = GastoRepository()
    fecha_hoy = date.today()
    fecha_ayer = date(fecha_hoy.year, fecha_hoy.month, fecha_hoy.day - 1) if fecha_hoy.day > 1 else date(fecha_hoy.year, fecha_hoy.month - 1, 28)
    
    repo.registrar_gasto(usuario_prueba.whatsapp, 100, fecha_hoy, "Gasto Hoy", categoria_prueba.nombre)
    repo.registrar_gasto(usuario_prueba.whatsapp, 50, fecha_ayer, "Gasto Ayer", categoria_prueba.nombre)
    
    # Filtrar solo hoy
    gastos = repo.listar_gastos_por_categoria_y_rango_fechas(usuario_prueba.whatsapp, categoria_prueba.nombre, fecha_hoy, fecha_hoy)
    assert len(gastos) == 1
    assert gastos[0].descripcion == "Gasto Hoy"

def test_obtener_total_gastos_del_mes_por_categoria(usuario_prueba):
    repo_cat = CategoriaRepository()
    cat1 = repo_cat.crear_categoria("Comida")
    cat2 = repo_cat.crear_categoria("Transporte")
    
    repo = GastoRepository()
    fecha_actual = date.today()
    
    # Gastos de este mes
    repo.registrar_gasto(usuario_prueba.whatsapp, 100, fecha_actual, "Almuerzo", cat1.nombre)
    repo.registrar_gasto(usuario_prueba.whatsapp, 50, fecha_actual, "Cena", cat1.nombre)
    repo.registrar_gasto(usuario_prueba.whatsapp, 30, fecha_actual, "Bus", cat2.nombre)
    
    # Gasto de otro mes (para asegurar que filtra bien)
    fecha_otro_mes = date(fecha_actual.year, fecha_actual.month - 1, 1) if fecha_actual.month > 1 else date(fecha_actual.year - 1, 12, 1)
    repo.registrar_gasto(usuario_prueba.whatsapp, 200, fecha_otro_mes, "Comida Pasada", cat1.nombre)
    
    resultados = repo.obtener_total_gastos_del_mes_por_categoria(usuario_prueba.whatsapp, fecha_actual.year, fecha_actual.month)
    
    # Convertir a diccionario para facilitar validación
    res_dict = {nombre: monto for nombre, monto in resultados}
    
    assert res_dict["COMIDA"] == 150
    assert res_dict["TRANSPORTE"] == 30
