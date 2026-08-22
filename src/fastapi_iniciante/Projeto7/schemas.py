"""
Schemas Pydantic para o Projeto7.

Define os modelos de entrada e saída usados pelas rotas de eventos e tickets.
"""

from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class EventBase(BaseModel):
    """Campos básicos que descrevem um evento."""
    titulo: str
    max_capacidade: int
    data: datetime
    descricao: Optional[str] = None


class EventRead(EventBase):
    """Schema usado para retornar dados de evento ao cliente."""
    id: int

    model_config = {
        # Permite que o Pydantic leia diretamente atributos de objetos ORM
        "from_attributes": True
    }


class EventCreate(EventBase):
    """Schema usado para criar um novo evento."""
    pass


class TicketBase(BaseModel):
    """Campos básicos que descrevem um ingresso."""
    nome_participante: str


class TicketCreate(TicketBase):
    """Schema usado para criar um novo ingresso."""
    evento_id: int


class TicketRead(TicketBase):
    """Schema usado para retornar dados de ingresso ao cliente."""
    id: int
    criado_em: datetime
    evento_id: int

    model_config = {
        # Permite que o Pydantic leia diretamente atributos de objetos ORM
        "from_attributes": True
    }





