from pydantic import BaseModel
from typing import List


class GroupBase(BaseModel):
    """
    Modelo base para grupo.
    name: nome do grupo.
    """
    name: str



class Group(GroupBase):
    """
    Modelo de grupo completo, incluindo o id.
    id: identificador único do grupo.
    """
    id: int
    class Config:
        from_attributes = True



class UserBase(BaseModel):
    """
    Modelo base para usuário.
    username: nome de usuário.
    """
    username: str



class UserCreate(UserBase):
    """
    Modelo para criação de usuário.
    password: senha do usuário.
    """
    password: str


class UserPublic(UserBase):
    """
    Modelo público de usuário (retorno de dados).
    id: identificador único do usuário.
    groups: lista de grupos aos quais o usuário pertence.
    """
    id: int
    groups: List[Group] = []
    class Config:
        from_attributes = True



class Token(BaseModel):
    """
    Modelo para o token de autenticação JWT.
    access_token: o token JWT.
    token_type: tipo do token (normalmente 'bearer').
    """
    access_token: str
    token_type: str


