# Importa a classe BaseModel do Pydantic, usada para criar modelos de dados
from pydantic import BaseModel
# Importa Optional para permitir que atributos sejam opcionais
from typing import List, Optional

# Define a classe base para representar um post
class PostBase(BaseModel):
    """Base para os schemas de Post com atributos comuns."""
    # Título do post (obrigatório)
    title: str 
    # Conteúdo do post (obrigatório)
    content: str


# Define a classe para criar um novo post, herdando de PostBase
class PostCreate(PostBase):
    """Schema para criação de Post. Herda title e content."""
    # Não adiciona novos atributos, apenas reutiliza os de PostBase
    pass


# Define a classe para leitura de um post, herdando de PostBase
class PostRead(PostBase):
    """Schema para leitura de Post. Inclui ID e owner_id."""
    # Adiciona o ID do post (obrigatorio)
    id: int
    owner_id: Optional[int] = None

    class Config:
        from_attributes = True


# Define a classe para atualizar um post
class PostUpdate(BaseModel):
    """Schema para atualização de Post. Todos os campos são opcionais."""
    # Novo titulo do post (opcional)
    title: Optional[str] = None
    # Novo Conteudo do post (opcional)
    content: Optional[str] = None


class UserBase(BaseModel):
    """Base para os schemas de User."""
    email: str

class UserCreate(UserBase):
    """Schema para criação de User. Requer senha."""
    password: str


class UserRead(UserBase):
    """Schema para leitura de User. Inclui ID e lista de posts."""
    id: int
    # Retorna a Lista De Posts Deste Usuario (Opcional)
    posts: List[PostRead] = []

    class Config:
        from_attributes = True
