import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from datetime import datetime, timedelta

from database import Base, get_session
from main import app

# 1. Configuração do Banco de Dados de Teste (Em Memória)
SQLALCHEMY_DATABASE_URL = "sqlite:///:memory:"
engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


# 2. Fixture que substitui a sessão de banco real pela de teste
@pytest.fixture(name="session")
def session_fixture():
# Cria as tabelas no banco em memória
    Base.metadata.create_all(bind=engine)
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()
        # Deleta as tabelas para o próximo teste começar do zero
        Base.metadata.drop_all(bind=engine)


# 3. Fixture para o cliente de teste HTTP
@pytest.fixture(name="client")
def client_fixture(session):
    def override_get_session():
        try:
            yield session
        finally:
            session.close()
    # Faz o FastAPI usar o nosso banco de teste em vez do real
    app.dependency_overrides[get_session] = override_get_session
    yield TestClient(app)
    # Limpa a substituição após o término do teste
    app.dependency_overrides.clear()


# -----------------------------------------------------------------
# Seus Casos de Teste (Testes de Sucesso)
# -----------------------------------------------------------------

def test_create_event_sucess(client):
    # Organizar (Arrange)
    event_data = {
        "titulo": "show de rock",
        "descriçao": "Melhor show do ano",
        "data": (datetime.utcnow() + timedelta(days=5)).isoformat(),
        "max_capacidade": 2

    }

    # Agir (Act)
    response = client.post("/events/", json=event_data)
    
    # Asserção (Assert)
    assert response.status_code == 201
    data = response.json()
    assert data["titulo"] == "Show de Rock"
    assert "id" in data
