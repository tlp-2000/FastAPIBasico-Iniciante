"""
Define os modelos de dados do SQLAlchemy.

Cada classe neste arquivo representa uma tabela no banco de dados.
O SQLAlchemy usa essas classes para interagir com o banco de dados
de forma orientada a objetos.
"""

from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from .database import Base

# Classe que representa a tabela "users" no banco de dados
class User(Base):
    """
    Modelo de dados para a tabela 'users'.

    Atributos:
        id (int): Identificador único do usuário.
        email (str): Endereço de email único.
        password (str): Senha do usuário (deve ser armazenada como hash).
    """
    __tablename__ = "users"  # Nome da tabela no banco de dados

    id = Column(Integer, primary_key=True, index=True)  # Coluna "id" é a chave primária e possui índice
    email = Column(String, unique=True, index=True)  # Coluna "email" deve ser única e possui índice
    password = Column(String)  # Coluna "password" para armazenar senhas

    # Relacionamento com a tabela "posts" (um usuário pode ter vários posts)
    posts = relationship("Post", back_populates="owner")

# Classe que representa a tabela "posts" no banco de dados
class Post(Base):
    """
    Modelo de dados para a tabela 'posts'.

    Atributos:
        id (int): Identificador único do post.
        title (str): Título do post.
        content (str): Conteúdo do post.
        owner_id (int): Chave estrangeira ligando ao usuário proprietário.
    """
    __tablename__ = "posts"  # Nome da tabela no banco de dados

    id = Column(Integer, primary_key=True, index=True)  # Coluna "id" é a chave primária e possui índice
    title = Column(String, index=True)  # Coluna "title" para armazenar o título do post, possui índice
    content = Column(String)  # Coluna "content" para armazenar o conteúdo do post
    owner_id = Column(Integer, ForeignKey("users.id"))  # Coluna "owner_id" é uma chave estrangeira para "users.id"

    # Relacionamento com a tabela "users" (cada post pertence a um usuário)
    owner = relationship("User", back_populates="posts")