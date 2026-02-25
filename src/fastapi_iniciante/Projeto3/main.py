
# uvicorn src.fastapi_iniciante.Projeto3.main:app --reload

'''
"CoinTrack: Gerenciador de Finanças Pessoais".

É um projeto prático, onde cada usuário tem suas próprias transações 
(receitas/despesas) e só pode ver/editar os dados que pertencem a ele.
'''

# Importa a classe principal do FastAPI para criar a aplicação web
from fastapi import FastAPI
# Importa o gerenciador de contexto assíncrono para controlar o ciclo de vida da aplicação
from fastapi.concurrency import asynccontextmanager
# Importa a base de dados e modelos do SQLModel
from sqlmodel import SQLModel
# Importa o roteador das rotas CRUD (operações de transação)
from .routesCrud import router as api_router
# Importa o roteador das rotas de autenticação (login, registro)
from .routesauth import router as auth_router
# Importa o objeto engine para conexão com o banco de dados
from .database import engine

# Define uma função de ciclo de vida da aplicação para criar as tabelas no banco ao iniciar
@asynccontextmanager
async def lifespan(app: FastAPI):
    # Cria todas as tabelas definidas nos modelos, se não existirem
    SQLModel.metadata.create_all(engine)
    # Permite que a aplicação continue rodando normalmente
    yield

# Cria a instância principal da aplicação FastAPI, usando o ciclo de vida definido e um título customizado
app = FastAPI(lifespan=lifespan, title="CoinTrack API")

# Adiciona as rotas CRUD (transações) à aplicação
app.include_router(api_router)
# Adiciona as rotas de autenticação (login, registro) à aplicação
app.include_router(auth_router)
