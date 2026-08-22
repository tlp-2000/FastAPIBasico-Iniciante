from sqlalchemy import Column, Integer, String, Boolean, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from .database import Base

# Base é a classe que todos os modelos herdam.
# Ela cria a ligação entre o Python e as tabelas do banco de dados.


class Author(Base):
    # Nome da tabela no banco de dados
    __tablename__ = "authors"

    # Campos da tabela authors
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    name = Column(String, index=True)
    bio = Column(String(50), nullable=False)

    # Relacionamento com livros: um autor pode ter vários livros.
    books = relationship("Book", back_populates="author", cascade="all, delete-orphan")


class Book(Base):
    __tablename__ = "books"

    # Campos da tabela books
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    title = Column(String(50), index=True, nullable=False)
    author_id = Column(Integer, ForeignKey('authors.id'))
    is_available = Column(Boolean, default=True)

    # Relacionamento com autor: cada livro pertence a um autor.
    author = relationship("Author", back_populates="books")
    # Relacionamento com empréstimos: um livro pode aparecer em vários empréstimos.
    loans = relationship("Loan", back_populates="book", cascade="all, delete-orphan")


class Loan(Base):
    __tablename__ = "loans"

    # Campos da tabela loans
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    user_name = Column(String(50), index=True, nullable=False)
    book_id = Column(Integer, ForeignKey('books.id'))
    loan_date = Column(DateTime, nullable=False)
    return_date = Column(DateTime, nullable=False)

    # Relacionamento com livro: o empréstimo está ligado a um livro específico.
    book = relationship("Book", back_populates="loans")