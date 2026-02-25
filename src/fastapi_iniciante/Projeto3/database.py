
from sqlmodel import create_engine, Session


# ==========================================
# 1. CONFIGURAÇÃO DO BANCO DE DADOS (DATABASE)
# ==========================================


# Nome do arquivo do banco de dados SQLite
sqlite_file_name = "database.db"
# URL de conexão para o banco de dados SQLite
sqlite_url = f"sqlite:///{sqlite_file_name}"



# Argumentos de conexão para o SQLite
# 'check_same_thread=False' permite que o banco seja acessado por diferentes threads (útil em aplicações web)
connect_args = {"check_same_thread": False}
# Cria o objeto engine, que gerencia a conexão com o banco de dados
engine = create_engine(sqlite_url, connect_args=connect_args)





def get_session():
    """
    Função geradora que fornece uma sessão de banco de dados para ser usada em operações.
    Utilizada com 'Depends' no FastAPI para garantir que a sessão seja aberta e fechada corretamente.
    """
    with Session(engine) as session:
        yield session