from typing import Annotated, List, Optional
from datetime import datetime
from fastapi import Depends, FastAPI, HTTPException, Query
from sqlmodel import Field, Session, SQLModel, create_engine, select 
from pydantic import BaseModel


class Tarefa(SQLModel, table=True):
    id : int = Field(default=None, primary_key=True)
    name: str = Field(index=True)
    hora: datetime = Field(index = True,default_factory=datetime.now)


class TarefaCreate(BaseModel):
    name: str
    hora: Optional[datetime] = None


class UpdateTarefa(BaseModel):
    name: Optional[str] = None
    hora: Optional[datetime] = None
    



sqlite_file_name = "database.db"
sqlite_url = f'sqlite:///{sqlite_file_name}'

connect_args = {"check_same_thread":False}
engine = create_engine(sqlite_url, echo=True, connect_args=connect_args)

def create_db_and_tables():
    SQLModel.metadata.create_all(engine)


def get_session():
    with Session(engine) as session:
        yield session

SessionDep = Annotated[Session,Depends(get_session)]

app = FastAPI()

@app.on_event("startup")
def on_startup():
    create_db_and_tables()


@app.post("/tarefa/")
def create_tarefa(tarefa_in: TarefaCreate, session:SessionDep) -> Tarefa:
    tarefa_db = Tarefa.model_validate(tarefa_in)
    session.add(tarefa_db)
    session.commit()
    session.refresh(tarefa_db)
    return tarefa_db


@app.patch("/tarefa/{tarefa_id}")
def update_tarefa(tarefa_id: int, tarefa_in: UpdateTarefa, session:SessionDep) -> Tarefa:
    tarefa_db = session.get(Tarefa, tarefa_id)
    if not tarefa_db:
        raise HTTPException(status_code=404, detail="Tarefa não encontrada")
    
    tarefa_update = tarefa_db.model_copy(update=tarefa_in.model_dump(exclude_unset=True))
    session.add(tarefa_update)
    session.commit()
    session.refresh(tarefa_update)
    return tarefa_update


@app.get("/tarefa/")
def read_tarefa(session: SessionDep,offset : int = 0, limit : Annotated[int, Query(le=100)] = 100) -> List[Tarefa]: 
    tarefa = session.exec(select(Tarefa).offset(offset).limit(limit)).all()
    return tarefa # pyright: ignore[reportReturnType]


@app.delete("/tarefa/{tarefa_id}")
def delete_tarefa(tarefa_id: int, session: SessionDep):
    tarefa_in = session.get(Tarefa, tarefa_id)
    if  not tarefa_in:
        raise HTTPException(status_code=404, detail="Tarefa não encontrada")
    
    session.delete(tarefa_in)
    session.commit()
    return{"ok":True
    }
    
 