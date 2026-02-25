from sqlmodel import Field, SQLModel

# Modelos de dados para o projeto usando SQLModel

class UserBase(SQLModel):
    """
    Modelo base para o usuário.
    username: nome de usuário único no sistema.
    """
    username: str = Field(index=True, unique=True)



class UserCreate(UserBase):
    """
    Modelo para criação de usuário.
    password: senha do usuário.
    """
    password: str


class UserRead(UserBase):
    """
    Modelo para leitura de usuário (retorno de dados).
    id: identificador único do usuário.
    """
    id: int


class TransactionBase(SQLModel):
    """
    Modelo base para transações financeiras.
    title: título/descritivo da transação.
    amount: valor da transação.
    category: categoria da transação (exemplo: 'Deposito').
    is_expense: indica se é uma despesa (True) ou receita (False).
    """
    title: str
    amount: float
    category: str 
    is_expense: bool = True


class TransactionCreate(TransactionBase):
    """
    Modelo para criação de transação.
    Herda todos os campos de TransactionBase.
    """
    pass


class TransactionRead(TransactionBase):
    """
    Modelo para leitura de transação (retorno de dados).
    id: identificador único da transação.
    """
    id: int

