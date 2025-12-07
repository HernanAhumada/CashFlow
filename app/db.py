# app/db.py
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.config import DATABASE_URL

engine = create_engine(DATABASE_URL, echo=True)  # echo=True muestra las queries en consola
SessionLocal = sessionmaker(bind=engine)

def get_session():
    return SessionLocal()