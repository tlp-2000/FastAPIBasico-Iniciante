from typing import List,Annotated

from fastapi import Depends, APIRouter, status, HTTPException
from sqlmodel import Session, select
from .models import UserCreate,UserRead, TransactionCreate, TransactionRead
from .database import get_session
from .schemas import User, Transaction
from .auth import get_current_user


# Criação do APIRouter para organizar as rotas relacionadas a transações
router = APIRouter()


# --- Rotas de Transações (CRUD Protegido) ---
@router.post("/transactions/", response_model=TransactionRead, status_code=status.HTTP_201_CREATED)
def create_transaction(
    transaction: TransactionCreate,
    current_user: Annotated[User, Depends(get_current_user)],
    session: Session = Depends(get_session)
):
    """
    Cria uma nova transação para o usuário logado.
    Recebe os dados da transação, associa ao usuário autenticado e salva no banco de dados.
    """
    # Cria a transação associando ao usuário autenticado
    db_transaction = Transaction(
        **transaction.model_dump(),
        user_id=current_user.id
    )
    session.add(db_transaction)
    session.commit()
    session.refresh(db_transaction)
    return db_transaction


@router.get("/transactions/", response_model=List[TransactionRead])
def read_transaction(
    current_user: Annotated[User, Depends(get_current_user)],
    session: Session = Depends(get_session)
):
    """
    Retorna todas as transações do usuário autenticado.
    Busca no banco de dados todas as transações que pertencem ao usuário logado.
    """
    statement = select(Transaction).where(Transaction.user_id == current_user.id)
    results = session.exec(statement).all()
    return results


@router.delete("/transaction/{transaction_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_transaction(
    transaction_id: int,
    current_user: Annotated[User, Depends(get_current_user)],
    session: Session = Depends(get_session)
):
    """
    Deleta uma transação específica do usuário autenticado.
    Procura a transação pelo id e pelo usuário. Se não encontrar, retorna erro 404.
    """
    statement = select(Transaction).where(Transaction.id == transaction_id, Transaction.user_id == current_user.id)
    transaction = session.exec(statement).first()
    if not transaction:
        raise HTTPException(status_code=404, detail="Transaçao Nao Encontrada")
    session.delete(transaction)
    session.commit()
    return {"Ok": True}
