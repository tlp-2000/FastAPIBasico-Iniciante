from sqlalchemy import Column, Integer, String, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from .database import Base
from datetime import datetime

# Esta classe define a tabela de "Eventos" no banco de dados.
# O SQLAlchemy usa classes que herdam de 'Base' para criar as tabelas automaticamente.
class Event(Base):
    """
    Modelo que representa um Evento no sistema.
    
    Atributos:
        id: Identificador único do evento.
        titulo: Nome ou título do evento.
        descricao: Texto explicativo sobre o evento.
        data: Data e hora em que o evento ocorrerá.
        max_capacidade: Limite máximo de participantes.
    """
    __tablename__ = "eventos"

    # primary_key=True: Define que este é o ID único (chave primária).
    # index=True: Cria um índice para tornar as buscas por ID muito mais velozes.
    # autoincrement=True: O banco gera o próximo número (1, 2, 3...) sozinho.
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    
    # nullable=False: Significa que este campo é OBRIGATÓRIO.
    titulo = Column(String(100), index=True, nullable=False)
    
    # nullable=True: Significa que preencher a descrição é opcional.
    descricao = Column(String(255), nullable=True)
    
    data = Column(DateTime, nullable=False)
    
    max_capacidade = Column(Integer, nullable=False)

    # relationship: Cria um atalho no Python para acessar todos os tickets deste evento.
    # back_populates: Faz a ligação com o atributo 'evento' na classe Ticket.
    # cascade="all, delete-orphan": Se o evento for apagado, todos os seus ingressos também serão excluídos.
    tickets = relationship("Ticket", back_populates="evento", cascade="all, delete-orphan")


# Esta classe define a tabela de "Tickets" (Ingressos).
class Ticket(Base):
    """
    Modelo que representa um Ingresso vendido para um evento.
    
    Atributos:
        id: Identificador único do ingresso.
        nome_participante: Nome da pessoa que adquiriu o ingresso.
        criado_em: Momento exato em que o ingresso foi gerado.
        evento_id: O link (Chave Estrangeira) para saber de qual evento é este ingresso.
    """
    __tablename__ = "tickets"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    
    nome_participante = Column(String(100), nullable=False, index=True)
    
    # default=datetime.utcnow: Se não informarmos a data, o Python usa o horário atual (UTC).
    criado_em = Column(DateTime, default=datetime.utcnow, nullable=False)
    
    # ForeignKey: Cria a conexão real no banco de dados com o ID da tabela 'eventos'.
    evento_id = Column(Integer, ForeignKey("eventos.id"), nullable=False)
    
    # Permite que você acesse o objeto Evento direto do Ticket (ex: ticket.evento.titulo).
    evento = relationship("Event", back_populates="tickets")
