#uvicorn src.fastapi_iniciante.Projeto2.main:app --reload
"""
Arquivo principal da aplicação FastAPI.

Este arquivo é o ponto de entrada que inicializa a aplicação,
cria as tabelas no banco de dados e inclui as rotas definidas
em outros arquivos.
"""

from fastapi import FastAPI
from .routes import router as api_router
from .database import Base, engine


# Criação das tabelas no banco de dados.
# O `Base.metadata.create_all` usa o motor (engine) do SQLAlchemy para criar
# todas as tabelas que foram definidas usando a Base declarativa (em models.py, por exemplo).
Base.metadata.create_all(bind=engine)

# Instancia a aplicação FastAPI. O título será usado na documentação automática (Swagger/OpenAPI).
app = FastAPI(title="Fastapi Iniciante Exemplo")

# Inclui as rotas definidas no arquivo `routes.py`.
# Isso ajuda a organizar o projeto, mantendo os endpoints separados da configuração principal.
app.include_router(api_router)
