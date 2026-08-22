"""
Configuração do banco de dados usando SQLAlchemy.

Este arquivo é responsável por criar a conexão com o banco de dados,
configurar a sessão e definir a base para os modelos (tabelas).
"""
from sqlalchemy.orm import declarative_base, sessionmaker
from sqlalchemy import create_engine

# Define a URL de conexão com o banco de dados.
# Neste caso, estamos usando SQLite. O arquivo será criado no diretório atual com o nome 'techstone.db'.
SQLALCHEMY_DATABASE_URL = "sqlite:///./maindatabase.db"

# Cria o "motor" (engine) do banco de dados.
# Ele gerencia a comunicação real com o banco de dados.
# connect_args={"check_same_thread": False} é necessário apenas para SQLite,
# permitindo que mais de uma thread acesse o banco ao mesmo tempo (comum em APIs).
engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})

# Cria uma fábrica de sessões (SessionLocal).
# Cada instância de SessionLocal será uma sessão de banco de dados independente.
# autocommit=False: Não salva alterações automaticamente (precisamos dar commit explicitamente).
# autoflush=False: Não envia alterações para o banco antes de consultar (controle manual).
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Cria a classe Base.
# Todos os modelos (classes que representam tabelas) herdarão desta classe para que o SQLAlchemy as reconheça.
Base = declarative_base()

def get_session():
    """
    Função geradora para obter uma sessão do banco de dados.

    Esta função é usada como uma dependência (Depends) nas rotas do FastAPI.
    Ela cria uma nova sessão para cada requisição e garante que a sessão
    seja fechada ao final, mesmo se ocorrer um erro.
    """
    db = SessionLocal()
    try:
        # O 'yield' entrega a sessão para a rota que a solicitou e pausa a execução desta função.
        yield db
    finally:
        # O bloco 'finally' é executado após a rota terminar (ou se der erro), fechando a conexão.
        db.close()


    