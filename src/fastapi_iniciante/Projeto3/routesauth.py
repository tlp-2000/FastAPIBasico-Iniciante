
from datetime import timedelta
from typing import Annotated
from fastapi import Depends, HTTPException, APIRouter, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlmodel import select, Session
from .database import get_session
from .models import UserRead, UserCreate
from .schemas import User
from .auth import get_password_hash, create_access_token, verify_password
from .auth import ACCESS_TOKEN_EXPIRE_MINUTES


# Cria um roteador para agrupar as rotas de autenticação
router = APIRouter()


@router.post("/register", response_model=UserRead, status_code=status.HTTP_201_CREATED)
def register_user(
    user: UserCreate,  # Dados do novo usuário (nome, senha)
    session: Session = Depends(get_session)  # Sessão do banco de dados
):
    """
    Rota para registrar um novo usuário.
    Recebe os dados do usuário, verifica se já existe, salva no banco e retorna o usuário criado.
    """
    # Verifica se já existe um usuário com o mesmo nome
    statement = select(User).where(User.username == user.username)
    if session.exec(statement).first():
        raise HTTPException(status_code=400, detail="Username Ja Existe")
    # Gera o hash da senha antes de salvar
    hashed_pwd = get_password_hash(user.password)
    db_user = User(username=user.username, hashed_password=hashed_pwd)
    session.add(db_user)
    session.commit()
    session.refresh(db_user)
    return db_user

@router.post("/token")
def login_for_acesss_token(
    form_data: Annotated[OAuth2PasswordRequestForm, Depends()],  # Dados do formulário de login
    session: Session = Depends(get_session)  # Sessão do banco de dados
):
    """
    Rota para login e geração de token de acesso.
    Recebe usuário e senha, valida e retorna o token JWT para autenticação.
    """
    # Busca o usuário pelo nome informado
    statement = select(User).where(User.username == form_data.username)
    user = session.exec(statement).first()
    # Verifica se o usuário existe e se a senha está correta
    if not user or not verify_password(form_data.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Usuário ou senha incorretos",
            headers={"WWW-Authenticate": "Bearer"},
        )
    # Define o tempo de expiração do token
    access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    # Cria o token JWT com o nome do usuário
    access_token = create_access_token(
        data={"sub": user.username}, expires_delta=access_token_expires
    )
    # Retorna o token para o usuário
    return {"access_token": access_token, "token_type": "bearer"}
