
from datetime import datetime, timedelta
from jose import jwt
from passlib.context import CryptContext



# =====================
# Configurações de segurança e autenticação
# =====================

# Chave secreta usada para assinar e verificar tokens JWT.
SECRET_KEY = "09d25e094faa6ca2556c818166b7a9563b93f7099f6f0f4caa6cf63b88e8d3e7"
# Algoritmo de assinatura dos tokens JWT.
ALGORITHM = "HS256"
# Contexto de criptografia para senhas. Permite usar diferentes algoritmos de hash.
pwd_context = CryptContext(schemes=['argon2', 'bcrypt'], deprecated="auto")


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """
    Verifica se a senha em texto plano corresponde à senha hash armazenada.
    Retorna True se a senha estiver correta, False caso contrário.
    """
    return pwd_context.verify(plain_password, hashed_password)


def get_password_hash(password: str) -> str:
    """
    Gera um hash seguro para a senha fornecida.
    Sempre armazene senhas de usuários de forma criptografada!
    """
    return pwd_context.hash(password)



def create_access_token(data: dict, expires_delta: timedelta | None = None) -> str:
    """
    Cria um token de acesso JWT com os dados fornecidos e uma data de expiração.
    O token é usado para autenticar o usuário nas rotas protegidas.
    """
    to_encode = data.copy()

    # Define o tempo de expiração do token
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(minutes=15)

    # Adiciona a data de expiração ao token
    to_encode.update({"exp": expire})
    # Gera o token JWT assinado
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt