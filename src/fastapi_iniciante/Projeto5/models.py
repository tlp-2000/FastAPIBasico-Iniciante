"""
Modelos de dados (Tabelas) para o Projeto 5.

Define a estrutura do banco de dados, incluindo a relação muitos-para-muitos
entre Usuários e Grupos.
"""
from sqlalchemy import Column, Integer, String, Table, ForeignKey
from sqlalchemy.orm import relationship
from .database import Base

# Tabela de Associação (Muitos-para-Muitos) entre Users e Groups.
# Não é uma classe modelo completa, mas uma tabela auxiliar gerida pelo SQLAlchemy.
user_table = Table(
    "user_groups",
    Base.metadata,
    Column("user_id", Integer, ForeignKey("users.id"), primary_key=True),
    Column("group_id", Integer, ForeignKey("groups.id"), primary_key=True)
)

class User(Base):
    """
    Modelo que representa a tabela 'users'.
    """
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True)
    hashed_password = Column(String)

    # Relacionamento N:N com Group.
    # back_populates="users" conecta com a propriedade 'users' na classe Group.
    groups = relationship("Group", secondary=user_table, back_populates="users")


class Group(Base):
    """
    Modelo que representa a tabela 'groups'.
    """
    __tablename__ = "groups"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True, index=True)

    # Relacionamento N:N com User.
    # back_populates="groups" conecta com a propriedade 'groups' na classe User.
    users = relationship("User", secondary=user_table, back_populates="groups")