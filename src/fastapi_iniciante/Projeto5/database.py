"""
Configuração do banco de dados para o Projeto 5 (Secure Portal).

Este módulo estabelece a conexão com o banco de dados SQLite usando SQLAlchemy,
configura a sessão e define a base para os modelos ORM.
"""
from sqlalchemy.orm import sessionmaker, declarative_base
from sqlalchemy import create_engine 

# URL de conexão com o banco de dados SQLite.
# O arquivo 'secure_portal.db' será criado no diretório atual.
SQLALCHEMY_URL_DATABASE = "sqlite:///./secure_portal.db"

# Criação do motor (engine) de conexão.
# connect_args={"check_same_thread": False} é necessário para SQLite em aplicações multithread (como FastAPI).
engine = create_engine(SQLALCHEMY_URL_DATABASE, connect_args={"check_same_thread": False})

# Fábrica de sessões para criar instâncias de sessão do banco de dados.
# autocommit=False: Transações não são comitadas automaticamente.
# autoflush=False: Alterações não são enviadas ao banco automaticamente antes de queries.
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Classe base para os modelos declarativos.
# Todos os modelos ORM devem herdar desta classe.
Base = declarative_base()

def get_session():
    """
    Dependência para obter uma sessão de banco de dados.

    Cria uma nova sessão para cada requisição e garante que ela seja fechada
    ao final, mesmo em caso de erros.
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()