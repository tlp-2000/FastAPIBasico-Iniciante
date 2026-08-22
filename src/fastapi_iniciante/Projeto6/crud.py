from sqlalchemy.orm import Session
from . import models
from .schemas import AuthorCreate, BookCreate, LoanCreate


# -----------------------------
# Funções CRUD (Create, Read, Update, Delete)
# -----------------------------
# Esfunções fazem a ligação entre os dados que chegam na API e o banco de dados.
# Elas usam o SQLAlchemy para consultar e alterar registros.


def get_authors(db: Session, author_id: int | None = None):
    # Se um id for passado, retorna apenas o autor específico.
    # Caso contrário, retorna todos os autores.
    if author_id is not None:
        return db.query(models.Author).filter(models.Author.id == author_id).first()
    return db.query(models.Author).all()
    

def create_author(db: Session, author: AuthorCreate):
    # Converte o schema recebido em um objeto do modelo Author.
    # model_dump() transforma os dados do Pydantic em um dicionário.
    db_author = models.Author(**author.model_dump())  # type: ignore
    db.add(db_author)
    db.commit()  # salva no banco de dados
    db.refresh(db_author)  # atualiza o objeto com valores gerados pelo banco, como o id
    return db_author


def get_books(db: Session, book_id: int | None = None):
    # Busca um livro pelo id ou todos os livros se não houver id.
    if book_id is not None:
        return db.query(models.Book).filter(models.Book.id == book_id).first()
    return db.query(models.Book).all()


def create_book(db: Session, book: BookCreate):
    # Cria um novo livro usando os dados do schema BookCreate.
    db_book = models.Book(**book.model_dump())  # type: ignore
    db.add(db_book)
    db.commit()
    db.refresh(db_book)
    return db_book


def get_loans(db: Session, loan_id: int | None = None):
    # Busca um empréstimo pelo id ou retorna todos os empréstimos.
    if loan_id is not None:
        return db.query(models.Loan).filter(models.Loan.id == loan_id).first()
    return db.query(models.Loan).all()


def create_loan(db: Session, loan: LoanCreate):
    # Antes de criar o empréstimo, verificamos se o livro existe.
    book = db.query(models.Book).filter(models.Book.id == loan.book_id).first()
    if not book:
        raise ValueError("Livro não encontrado")

    # Também verificamos se o livro está disponível.
    if not book.is_available:  # type: ignore
        raise ValueError("Livro indisponível para empréstimo")

    # Cria o registro de empréstimo no banco de dados.
    db_loan = models.Loan(**loan.model_dump())  # type: ignore
    db.add(db_loan)
    # Marca o livro como indisponível porque foi emprestado.
    book.is_available = False  # type: ignore
    db.commit()
    db.refresh(db_loan)
    return db_loan
