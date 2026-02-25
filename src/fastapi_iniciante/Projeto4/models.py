"""
Modelos de dados (Tabelas) do sistema.

Este arquivo define as classes que representam as tabelas no banco de dados
usando o ORM (Object Relational Mapper) do SQLAlchemy.
"""
from sqlalchemy import Column, Integer, String, Float, ForeignKey
from sqlalchemy.orm import relationship
from .database import Base

class Categoria(Base):
    """
    Modelo que representa a tabela 'categorias'.
    
    Uma categoria serve para agrupar vários produtos.
    """
    __tablename__ = "categorias"

    # Coluna 'id': Chave primária (identificador único), indexada para busca rápida.
    id = Column(Integer, primary_key=True, index=True)
    
    # Coluna 'name': Nome da categoria. 'unique=True' impede nomes duplicados.
    name = Column(String, unique=True, index=True)
    
    # Relacionamento: Define a ligação com a tabela de produtos.
    # back_populates="category": Sincroniza com o atributo 'category' na classe Produto.
    # cascade="all, delete-orphan": Se a categoria for deletada, todos os seus produtos também serão.
    products = relationship("Produto", back_populates="category", cascade="all, delete-orphan")

class Produto(Base):
    """
    Modelo que representa a tabela 'produtos'.
    
    Cada produto pertence obrigatoriamente a uma categoria.
    """
    __tablename__ = "produtos"

    # Coluna 'id': Identificador único do produto.
    id = Column(Integer, primary_key=True, index=True)
    
    # Coluna 'name': Nome do produto.
    name = Column(String, index=True)
    
    # Coluna 'price': Preço do produto (ponto flutuante).
    price = Column(Float, index=True)
    
    # Coluna 'description': Descrição detalhada do produto.
    description = Column(String)

    # Chave Estrangeira (ForeignKey): Armazena o ID da categoria a qual este produto pertence.
    # "categorias.id" refere-se à tabela 'categorias' e coluna 'id'.
    category_id = Column(Integer, ForeignKey("categorias.id"))

    # Relacionamento: Permite acessar o objeto Categoria completo a partir de um produto.
    category = relationship("Categoria", back_populates="products")