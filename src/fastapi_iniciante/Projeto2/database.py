"""
Este módulo configura a conexão com o banco de dados usando SQLAlchemy.

Funções e classes principais:
- `engine`: Cria a conexão com o banco de dados SQLite.
- `SessionLocal`: Configura a sessão do banco de dados.
- `Base`: Classe base para modelos declarativos do SQLAlchemy.
- `get_db`: Gerenciador de contexto para obter uma sessão do banco de dados.

Constantes:
- `SQLALCHEMY_DATABASE_URL`: URL de conexão com o banco de dados SQLite.
"""

from sqlalchemy import create_engine
from sqlalchemy.orm import Session, declarative_base, sessionmaker

# URL de conexão com o banco de dados SQLite
SQLALCHEMY_DATABASE_URL = "sqlite:///./sql_app.db"

# Criação do engine para conexão com o banco de dados
engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}
)

# Configuração da sessão do banco de dados
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Classe base para modelos declarativos do SQLAlchemy
Base = declarative_base()

def get_db():
    """
    Gerenciador de contexto para obter uma sessão do banco de dados.

    Retorna:
        Generator[Session, None, None]: Sessão do banco de dados.
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()