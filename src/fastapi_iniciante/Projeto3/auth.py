from fastapi.security import OAuth2PasswordBearer
from jose import JWTError, jwt
from passlib.context import CryptContext
from datetime import datetime, timedelta
from typing import Annotated, Optional
from fastapi import Depends, HTTPException, status
from sqlmodel import Session, select
from .database import get_session
from .schemas import User



# =====================
# Configurações de autenticação e segurança
# =====================

# Chave secreta usada para assinar e verificar tokens JWT.
SECRET_KEY = "09d25e094faa6ca2556c818166b7a9563b93f7099f6f0f4caa6cf63b88e8d3e7"
# Algoritmo de assinatura dos tokens JWT.
ALGORITHM = "HS256"
# Tempo de expiração do token de acesso (em minutos).
ACCESS_TOKEN_EXPIRE_MINUTES = 30

# Contexto de criptografia para senhas. Permite usar diferentes algoritmos de hash.
pwd_context = CryptContext(schemes=['argon2', 'bcrypt'], deprecated="auto")

# Esquema OAuth2 para autenticação baseada em token Bearer.
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """
    Verifica se a senha fornecida pelo usuário corresponde ao hash armazenado no banco de dados.
    Retorna True se a senha estiver correta, False caso contrário.
    """
    return pwd_context.verify(plain_password, hashed_password)



def get_password_hash(password: str) -> str:
    """
    Gera um hash seguro para a senha fornecida.
    Sempre armazene senhas de usuários de forma criptografada!
    """
    return pwd_context.hash(password)



def create_access_token(data: dict, expires_delta: Optional[timedelta] = None) -> str:
    """
    Cria um token de acesso JWT com os dados fornecidos e uma data de expiração.
    O token é usado para autenticar o usuário nas rotas protegidas.
    """
    to_encode = data.copy()
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(minutes=15)

    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt



async def get_current_user(
    token: Annotated[str, Depends(oauth2_scheme)],
    session: Session = Depends(get_session)
):
    """
    Recupera o usuário atual com base no token JWT fornecido.
    Decodifica o token, extrai o nome de usuário e busca o usuário no banco de dados.
    Lança exceção se o token for inválido ou o usuário não existir.
    """
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Credenciais Inválidas",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        # Decodifica o token JWT para obter o nome de usuário
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        username = payload.get("sub")
        if not isinstance(username, str):
            raise credentials_exception
    except JWTError:
        raise credentials_exception

    # Busca o usuário no banco de dados pelo nome de usuário
    statement = select(User).where(User.username == username)
    user = session.exec(statement).first()
    if user is None:
        raise credentials_exception
    return user