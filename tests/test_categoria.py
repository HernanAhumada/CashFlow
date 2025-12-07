import pytest
from app.repositories.categoria_repository import CategoriaRepository

def test_crear_categoria():
    repo = CategoriaRepository()
    categoria = repo.crear_categoria("Comida", "Gastos de alimentación")
    
    assert categoria.nombre == "COMIDA" # Debe ser mayúsculas
    assert categoria.descripcion == "Gastos de alimentación"

def test_listar_categorias():
    repo = CategoriaRepository()
    repo.crear_categoria("Transporte")
    repo.crear_categoria("Salud")
    
    categorias = repo.listar_categorias()
    assert len(categorias) >= 2
    nombres = [c.nombre for c in categorias]
    assert "TRANSPORTE" in nombres
    assert "SALUD" in nombres
