from sqlmodel import Field, Relationship
from .models import UserBase, TransactionBase

# Schemas (modelos) para o banco de dados, usando SQLModel

class User(UserBase, table=True):
    """
    Modelo de usuário para o banco de dados.
    Herda os campos de UserBase (username).
    id: identificador único do usuário (chave primária).
    hashed_password: senha do usuário já criptografada.
    transactions: lista de transações associadas a este usuário.
    """
    id: int = Field(default=None, primary_key=True)
    hashed_password: str
    transactions: list["Transaction"] = Relationship(back_populates="user")


class Transaction(TransactionBase, table=True):
    """
    Modelo de transação financeira para o banco de dados.
    Herda os campos de TransactionBase (title, amount, category, is_expense).
    id: identificador único da transação (chave primária).
    user_id: referência ao usuário dono da transação (chave estrangeira).
    user: objeto usuário relacionado a esta transação.
    """
    id: int = Field(default=None, primary_key=True)
    user_id: int = Field(default=None, foreign_key="user.id")
    user: User = Relationship(back_populates="transactions")