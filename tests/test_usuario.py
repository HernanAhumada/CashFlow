# tests/test_usuario.py
import pytest
from app.repositories.usuario_repository import UsuarioRepository
from datetime import datetime

def test_crear_usuario():
    repo = UsuarioRepository()
    
    # Crear un usuario con whatsapp
    usuario = repo.crear_usuario("1234567890", "Hernán", "hernan@example.com")
    
    # Validaciones
    assert usuario.whatsapp == "1234567890"
    assert usuario.nombre == "Hernán"
    assert usuario.email == "hernan@example.com"

def test_listar_usuarios():
    repo = UsuarioRepository()
    
    # Insertar un usuario de prueba
    repo.crear_usuario("0987654321", "Ana", "ana@example.com")
    
    # Listar usuarios
    usuarios = repo.listar_usuarios()
    
    # Validar que hay al menos un usuario
    assert len(usuarios) > 0
    assert any(u.whatsapp == "0987654321" for u in usuarios)

def test_crear_usuario_duplicado_activo():
    repo = UsuarioRepository()
    
    # Crear un usuario
    repo.crear_usuario("111222333", "Carlos")
    
    # Intentar crear el mismo usuario nuevamente debería lanzar ValueError
    with pytest.raises(ValueError, match="El usuario con whatsapp 111222333 ya existe y está activo"):
        repo.crear_usuario("111222333", "Carlos Duplicado")

def test_reactivar_usuario_baja():
    repo = UsuarioRepository()
    
    # 1. Crear usuario
    usuario = repo.crear_usuario("999888777", "Usuario Baja")
    
    # 2. Dar de baja (simulado manualmente por ahora, ya que no tenemos metodo dar_baja aun)
    usuario.fecha_baja = datetime.now()
    repo.session.commit()
    
    # Verificar que no sale en listar
    usuarios = repo.listar_usuarios()
    assert not any(u.whatsapp == "999888777" for u in usuarios)
    
    # 3. Intentar "crear" de nuevo (debería reactivar)
    usuario_reactivado = repo.crear_usuario("999888777", "Usuario Reactivado", "nuevo@email.com")
    
    assert usuario_reactivado.fecha_baja is None
    assert usuario_reactivado.nombre == "Usuario Reactivado"
    assert usuario_reactivado.email == "nuevo@email.com"
    
    # Verificar que ahora sí sale en listar
    usuarios = repo.listar_usuarios()
    assert any(u.whatsapp == "999888777" for u in usuarios)