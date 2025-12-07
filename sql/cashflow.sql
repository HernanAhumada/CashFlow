-- Eliminar tablas si existen (orden inverso a creación por dependencias)
DROP TABLE IF EXISTS gastos CASCADE;
DROP TABLE IF EXISTS categorias CASCADE;
DROP TABLE IF EXISTS usuarios CASCADE;

-- Crear tabla de usuarios
CREATE TABLE usuarios (
    whatsapp VARCHAR(20) PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    email VARCHAR(150),
    fecha_registro TIMESTAMP DEFAULT NOW(),
    fecha_baja TIMESTAMP
);

-- Crear tabla de categorías
CREATE TABLE categorias (
    nombre VARCHAR(100) PRIMARY KEY, -- Nombre en mayúsculas será forzado por la app
    id SERIAL, -- Se mantiene id aunque no sea PK
    descripcion TEXT,
    fecha_creacion TIMESTAMP DEFAULT NOW()
);

-- Crear tabla de gastos
CREATE TABLE gastos (
    id SERIAL PRIMARY KEY,
    monto NUMERIC(10,2) NOT NULL CHECK (monto > 0),
    fecha DATE NOT NULL,
    descripcion TEXT,
    usuario_whatsapp VARCHAR(20) REFERENCES usuarios(whatsapp) ON DELETE CASCADE,
    categoria_nombre VARCHAR(100) REFERENCES categorias(nombre) ON DELETE SET NULL
);