from datetime import datetime
from sqlalchemy.orm import Session

from .models import Event, Ticket
from .schemas import EventCreate, TicketCreate


def get_events(db: Session, events_id: int | None = None):
    """Retorna eventos do banco de dados.

    Se `events_id` for informado, retorna apenas o evento correspondente.
    Caso contrário, retorna todos os eventos.
    """
    if events_id is not None:
        return db.query(Event).filter(Event.id == events_id).first()

    return db.query(Event).all()


def create_event(db: Session, event: EventCreate):
    """Cria um novo evento no banco de dados."""
    new_event = Event(**event.model_dump())
    db.add(new_event)
    db.commit()
    db.refresh(new_event)
    return new_event


def get_tickets(db: Session, ticket_id: int | None = None):
    """Retorna tickets do banco de dados.

    Se `ticket_id` for informado, retorna apenas o ticket correspondente.
    Caso contrário, retorna todos os tickets.
    """
    if ticket_id is not None:
        return db.query(Ticket).filter(Ticket.id == ticket_id).first()

    return db.query(Ticket).all()


def create_tickets(db: Session, ticket: TicketCreate):
    """Cria um novo ticket para um evento existente."""
    # Busca o evento no banco usando o ID enviado pelo cliente.
    event = db.query(Event).filter(Event.id == ticket.evento_id).first()
    if event is None:
        raise ValueError("Evento não encontrado")

    # Conta quantos tickets já existem para esse evento.
    existing_tickets = db.query(Ticket).filter(Ticket.evento_id == ticket.evento_id).count()
    if existing_tickets >= event.max_capacidade:
        raise ValueError("Capacidade máxima do evento atingida")

    # Verifica se o evento já passou. Não faz sentido vender ingresso para evento passado.
    if event.data < datetime.utcnow():
        raise ValueError("Data de criação do ticket fora do período do evento")

    new_ticket = Ticket(**ticket.model_dump())
    db.add(new_ticket)
    db.commit()
    db.refresh(new_ticket)
    return new_ticket