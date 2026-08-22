from typing import List
from fastapi import FastAPI, Depends, status, HTTPException
from sqlalchemy.orm import Session
from . import models, schemas, crud, database

#poetry run uvicorn src.fastapi_iniciante.Projeto7.main:app --reload

# Cria as tabelas no banco de dados SQLite se elas não existirem.
# Esse comando deve rodar antes da primeira requisição.
models.Base.metadata.create_all(bind=database.engine)

# A aplicação FastAPI principal.
app = FastAPI(title="EventPulse")

# Rota para LISTAR TODOS os eventos
@app.get("/events/", response_model=List[schemas.EventRead])
def list_events(db: Session = Depends(database.get_session)):
    return crud.get_events(db)


# Rota para BUSCAR UM evento por ID
@app.get("/events/{event_id}", response_model=schemas.EventRead)
def get_event(event_id: int, db: Session = Depends(database.get_session)):
    db_event = crud.get_events(db, events_id=event_id)
    if db_event is None:
        raise HTTPException(status_code=404, detail="Evento não encontrado")
    return db_event

# Rota para CRIAR um evento (Retorna EventRead para mostrar o ID gerado)
@app.post("/events/", response_model=schemas.EventRead, status_code=status.HTTP_201_CREATED)
def create_event(event: schemas.EventCreate, db: Session = Depends(database.get_session)):
    try:
        return crud.create_event(db, event)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


# -----------------------------
# Rotas de Tickets
# -----------------------------
# Rota para LISTAR TODOS os tickets
@app.get("/tickets/", response_model=List[schemas.TicketRead])
def list_tickets(db: Session = Depends(database.get_session)):
    return crud.get_tickets(db)


# Rota para BUSCAR UM ticket por ID
@app.get("/tickets/{ticket_id}", response_model=schemas.TicketRead)
def get_ticket(ticket_id: int, db: Session = Depends(database.get_session)):
    db_ticket = crud.get_tickets(db, ticket_id=ticket_id)
    if db_ticket is None:
        raise HTTPException(status_code = 404, detail= "Ticket não encontrado")
    return db_ticket


# Rota para CRIAR um ticket (Retorna TicketRead para incluir ID e criado_em)
@app.post("/tickets/", response_model=schemas.TicketRead, status_code=status.HTTP_201_CREATED)
def create_ticket(ticket: schemas.TicketCreate, db: Session = Depends(database.get_session)):
    try:
        return crud.create_tickets(db, ticket)
    except ValueError as e: # Captura especificamente os nossos erros de negócios
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail="Erro interno no servidor")
