from typing import Annotated
from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
# CORREÇÃO: Importamos Session e select do SQLAlchemy, pois seu database.py usa SQLAlchemy puro, não SQLModel.
from sqlalchemy.orm import Session
from sqlalchemy import select
from . import models, schemas, security, database
from jose import JWTError, jwt

# Cria as tabelas no banco de dados se elas não existirem
models.Base.metadata.create_all(bind=database.engine)

app = FastAPI(title="SecureMember Portal")

# Define onde o FastAPI deve procurar o token (na URL "/token")
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")

@app.post("/register", response_model=schemas.UserPublic, status_code=status.HTTP_201_CREATED)
def register_user(user: schemas.UserCreate, db: Session = Depends(database.get_session)):
    """
    Rota para registrar um novo usuário.
    """
    # Prepara a consulta para verificar se o usuário já existe
    statement = select(models.User).where(models.User.username == user.username)
    
    # CORREÇÃO: db é uma sessão SQLAlchemy. Usamos .execute() e .scalars().first()
    # .execute() roda a query, .scalars() extrai os objetos ORM, .first() pega o primeiro resultado.
    if db.execute(statement).scalars().first():
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Username already registered")
    
    # Criptografa a senha antes de salvar
    hashed_password = security.get_password_hash(user.password)
    
    # Cria o objeto do usuário
    db_user = models.User(username=user.username, hashed_password=hashed_password)
    
    # Adiciona e salva no banco
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    
    return db_user
    


@app.post("/token", response_model=schemas.Token)
async def login_access_token(
    form_data: Annotated[OAuth2PasswordRequestForm, Depends()],
    session: Session = Depends(database.get_session)
):
    """
    Rota de Login. Recebe usuário e senha, valida e retorna o Token JWT.
    """
    # Busca o usuário pelo nome informado no formulário
    statement = select(models.User).where(models.User.username == form_data.username)
    user = session.execute(statement).scalars().first()
    
    # Verifica se o usuário existe e se a senha bate com o hash salvo
    if not user or not security.verify_password(form_data.password, user.hashed_password if user else ""): # type: ignore
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    # Define o tempo de vida do token
    access_token_expires = security.timedelta(minutes=30)
    
    # Cria o token JWT (Nota: mantive o nome da função create_acess_token conforme está no seu security.py)
    access_token = security.create_access_token(data={"sub": user.username}, expires_delta=access_token_expires)
    
    return {"access_token": access_token, "token_type": "bearer"}



# --- DEPENDÊNCIA PARA ROTAS PROTEGIDAS ---
async def get_current_user(token:str = Depends(oauth2_scheme), session: Session = Depends(database.get_session)):
    """
    Função dependência que valida o token e retorna o usuário atual.
    Se o token for inválido ou expirado, lança um erro 401.
    """
    # Define a exceção padrão para falhas de autenticação
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail = "Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        # Tenta decodificar o token usando a chave secreta e o algoritmo
        payload = jwt.decode(token, security.SECRET_KEY, algorithms=[security.ALGORITHM])
        
        # Extrai o nome de usuário (subject) do payload
        username = payload.get("sub")
        if not isinstance(username, str):
            raise credentials_exception
    except JWTError:
        raise credentials_exception
    
    # Busca o usuário no banco para garantir que ele ainda existe
    statement = select(models.User).where(models.User.username == username)
    user = session.execute(statement).scalars().first()
    
    if user is None:
        raise credentials_exception
    return user


@app.get("/me/", response_model=schemas.UserPublic)
def read_users_me(current_user: models.User = Depends(get_current_user)):
    """
    Rota protegida que retorna os dados do usuário logado.
    A mágica acontece no 'Depends(get_current_user)', que já valida o token e busca o usuário.
    """
    # Não precisamos consultar o banco novamente, o get_current_user já fez isso.
    return current_user

#uvicorn src.fastapi_iniciante.Projeto5.main:app --reload