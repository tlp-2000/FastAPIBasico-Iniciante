from pydantic import BaseModel
from typing import Optional
from datetime import datetime

# -----------------------------
# Definições de schemas (modelos)
# -----------------------------
# Schemas são usados pelo FastAPI para validar e organizar os dados que entram
# e saem da aplicação. Eles funcionam como uma espécie de contrato para os dados.

class AuthorBase(BaseModel):
    # Campos básicos que descrevem um autor
    name: str  # nome do autor
    bio: str   # biografia curta do autor


class AuthorCreate(AuthorBase):
    # Este schema herda de AuthorBase e é usado quando criamos um novo autor.
    # Como já temos name e bio no AuthorBase, não precisamos adicionar nada aqui.
    pass


class AuthorRead(AuthorBase):
    # Este schema é usado para enviar dados de autor de volta para o cliente.
    # Ele inclui o id, que costuma ser gerado pelo banco de dados.
    id: int

    model_config = {
        # Permite que o schema leia atributos diretamente a partir de objetos ORM
        "from_attributes": True
    }


class BookBase(BaseModel):
    # Campos comuns para um livro
    title: str            # título do livro
    is_available: bool = True  # se o livro está disponível para empréstimo


class BookCreate(BookBase):
    # Schema para criar um livro. Além dos dados básicos do livro, precisamos
    # informar qual autor está ligado a ele.
    author_id: int  # id do autor no banco de dados


class BookRead(BookBase):
    # Schema para retornar um livro ao cliente.
    id: int  # id do livro no banco de dados
    author: Optional[AuthorRead] = None
    # o livro pode conter informações do autor ou não,
    # por isso usamos Optional[AuthorRead]

    model_config = {
        "from_attributes": True
    }


class LoanBase(BaseModel):
    # Campos básicos para um empréstimo de livro
    user_name: str       # nome da pessoa que pegou o livro
    loan_date: datetime  # data em que o livro foi emprestado
    return_date: datetime  # data prevista para devolver o livro


class LoanCreate(LoanBase):
    # Schema para criar um empréstimo. Precisamos saber qual livro está sendo emprestado.
    book_id: int  # id do livro emprestado


class LoanRead(LoanBase):
    # Schema para retornar um empréstimo ao cliente.
    id: int  # id do empréstimo no banco de dados
    book: Optional[BookRead] = None
    # o empréstimo pode incluir os dados do livro relacionado

    model_config = {
        "from_attributes": True
    }