from typing import List
from fastapi import FastAPI, Depends, status, HTTPException
from sqlalchemy.orm import Session
from . import models, schemas, crud, database

#poetry run uvicorn src.fastapi_iniciante.Projeto6.main:app --reload

# Cria as tabelas no banco de dados SQLite se elas não existirem.
# Esse comando deve rodar antes da primeira requisição.
models.Base.metadata.create_all(bind=database.engine)

# A aplicação FastAPI principal.
app = FastAPI(title="Biblioteca Simples")


# -----------------------------
# Rotas da API
# -----------------------------
# Cada rota é associada a uma função que processa a requisição.
# As rotas usam as funções CRUD para interagir com o banco de dados.
@app.get("/authors/", response_model=List[schemas.AuthorRead])
def list_authors(db: Session = Depends(database.get_session)):
    return crud.get_authors(db)

@app.get("/authors/{author_id}", response_model=schemas.AuthorRead)
def get_author(author_id: int, db: Session = Depends(database.get_session)):
    db_author = crud.get_authors(db, author_id=author_id)
    if db_author is None:
        raise HTTPException(status_code=404, detail="Autor não encontrado")
    return db_author

@app.post("/authors/", response_model = schemas.AuthorRead, status_code = status.HTTP_201_CREATED)
def create_author(author: schemas.AuthorCreate, db: Session = Depends(database.get_session)):
    return crud.create_author(db, author)

@app.get("/books/", response_model=List[schemas.BookRead])
def list_books(db: Session = Depends(database.get_session)):
    return crud.get_books(db)

@app.get("/books/{book_id}", response_model=schemas.BookRead)
def get_book(book_id: int, db: Session = Depends(database.get_session)):
    db_book = crud.get_books(db, book_id=book_id)
    if db_book is None:
        raise HTTPException(status_code=404, detail="Livro não encontrado")
    return db_book

@app.post("/books/", response_model= schemas.BookRead, status_code = status.HTTP_201_CREATED)
def create_book(book: schemas.BookCreate, db: Session = Depends(database.get_session)):
    return crud.create_book(db, book)

# -----------------------------
# Rotas de Empréstimos (Loans)
# -----------------------------

@app.post("/loans/", response_model=schemas.LoanRead, status_code=status.HTTP_201_CREATED)
def create_loan(loan: schemas.LoanCreate, db: Session = Depends(database.get_session)):
    """
    Registra o empréstimo de um livro.
    Lança erro 400 se o livro não existir ou já estiver emprestado.
    """
    try:
        return crud.create_loan(db, loan)
    except ValueError as e:
        # Transforma o erro de valor do Python em um erro HTTP para o cliente
        raise HTTPException(status_code=400, detail=str(e))

@app.get("/loans/", response_model=List[schemas.LoanRead])
def list_loans(db: Session = Depends(database.get_session)):
    return crud.get_loans(db)
    