"""
Testes automatizados para o Projeto1.

Este módulo valida a criação de tarefas e o funcionamento básico
do endpoint `/tarefa/` usando um banco sqlite temporário.
"""

from fastapi.testclient import TestClient
from sqlmodel import Session, SQLModel, create_engine
from main import app, get_session

DATABASE_URL = "sqlite:///test_database.db"
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False}, echo=True)


def get_session_override():
    """Substitui a dependência do banco de dados por um banco de teste."""
    with Session(engine) as session:
        yield session


# Usa a sessão de teste para evitar alterar o banco de produção.
app.dependency_overrides[get_session] = get_session_override

# Cria as tabelas do banco de teste antes de executar os testes.
SQLModel.metadata.create_all(engine)

cliente = TestClient(app)


def test_create_and_read_tarefa():
    """Testa a criação de uma nova tarefa e valida os dados retornados."""
    response_create = cliente.post("/tarefa/", json={"name": "Minha primeira tarefa"})
    assert response_create.status_code == 200
    data = response_create.json()
    assert data["name"] == "Minha primeira tarefa"
    assert "id" in data
    assert "hora" in data
