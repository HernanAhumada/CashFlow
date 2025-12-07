import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.models.base import Base
import app.models  # Import all models to ensure they are registered with SQLAlchemy
from unittest.mock import patch

# Use SQLite in-memory database for tests
TEST_DATABASE_URL = "sqlite:///:memory:"

@pytest.fixture(scope="session")
def test_engine():
    # check_same_thread=False is needed for SQLite with multiple threads (though pytest usually runs in one)
    return create_engine(TEST_DATABASE_URL, connect_args={"check_same_thread": False})

@pytest.fixture(scope="function")
def db_session(test_engine):
    # Create tables
    Base.metadata.create_all(bind=test_engine)
    
    Session = sessionmaker(bind=test_engine)
    session = Session()
    
    yield session
    
    # Teardown
    session.close()
    Base.metadata.drop_all(bind=test_engine)

@pytest.fixture(autouse=True)
def mock_db_session(db_session):
    # Patch get_session in repository to ensure it uses our test session
    # Also patch SessionLocal in app.db just in case
    with patch("app.repositories.usuario_repository.get_session", return_value=db_session), \
         patch("app.db.SessionLocal", return_value=db_session):
        yield
