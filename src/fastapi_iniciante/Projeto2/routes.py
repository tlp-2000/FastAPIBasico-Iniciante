"""
Define as rotas (endpoints) da API para o recurso de Posts.

Este módulo utiliza um APIRouter para agrupar todas as rotas relacionadas
a posts, facilitando a organização e inclusão no aplicativo principal.
"""

from fastapi import APIRouter, Depends, HTTPException, status
from typing import List
from sqlalchemy.orm import Session
from .schemas import PostRead, PostCreate, PostUpdate, UserCreate, UserRead
from .database import get_db
from .crud import (
    get_posts, create_post, delete_post as crud_delete_post, update_post as atualizar_post, get_post_by_id,
    create_user, get_user, get_user_by_email, get_users
)

# Cria uma instância de APIRouter. Todas as rotas definidas com este `router`
# serão agrupadas e podem ser incluídas na aplicação principal de uma só vez.
router = APIRouter()

@router.get("/posts/", response_model=List[PostRead])
def read_posts(db: Session = Depends(get_db), skip: int = 0, limit: int = 100):
  """
    Endpoint para ler uma lista de posts.

    - **db**: Sessão do banco de dados injetada pela dependência `get_db`.
    - **skip**: Número de registros a pular (para paginação).
    - **limit**: Número máximo de registros a retornar.
    - **Retorna**: Uma lista de posts no formato `PostRead`.
    """
  posts = get_posts(db=db, skip=skip, limit=limit)
  return posts 

@router.post("/posts/", response_model=PostRead, status_code=status.HTTP_201_CREATED)
def create_new_post(post:PostCreate, user_id: int, db: Session = Depends(get_db)):
    """
    Endpoint para criar um novo post.

    - **post**: Dados do post a ser criado, validados pelo schema `PostCreate`.
    - **user_id**: ID do usuário que está criando o post.
    - **db**: Sessão do banco de dados.
    - **Retorna**: O post recém-criado no formato `PostRead`.
    - **Status Code 201**: Indica que o recurso foi criado com sucesso.
    """
    # Verifica se o usuário existe antes de criar o post
    db_user = get_user(db, user_id=user_id)
    if not db_user:
        raise HTTPException(status_code=404, detail="Usuario Nao Encontrado")
    
    return create_post(db=db, post=post, user_id=user_id)


@router.get("/posts/{post_id}", response_model=PostRead)
def read_post(post_id: int, db: Session = Depends(get_db)):
    """
    Endpoint para ler um post específico pelo seu ID.

    - **post_id**: ID do post a ser buscado (vem da URL).
    - **db**: Sessão do banco de dados.
    - **Retorna**: O post encontrado no formato `PostRead`.
    - **Levanta HTTPException 404**: Se o post com o ID fornecido não for encontrado.
    """
    db_post = get_post_by_id(db, post_id=post_id)
    if db_post is None:
        raise HTTPException(status_code=404, detail="Post Nao Encontrado")
    return db_post 

@router.delete("/posts/{post_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_post(post_id: int, db: Session = Depends(get_db)):
    """
    Endpoint para deletar um post específico.

    - **post_id**: ID do post a ser deletado.
    - **db**: Sessão do banco de dados.
    - **Status Code 204**: Indica sucesso na exclusão, mas sem conteúdo para retornar.
    - **Levanta HTTPException 404**: Se o post a ser deletado não for encontrado.
    """
    post_deletado = crud_delete_post(db = db, post_id = post_id)
    if not post_deletado:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Post Nao Encontrado")
    return post_deletado

@router.patch("/posts/{post_id}",response_model=PostRead, status_code=status.HTTP_200_OK)
def update_post(post_id: int, post:PostUpdate ,db:Session = Depends(get_db)):
    """
    Endpoint para atualizar parcialmente um post existente.

    O método HTTP PATCH é usado para atualizações parciais (apenas os campos fornecidos).

    - **post_id**: ID do post a ser atualizado.
    - **post**: Dados a serem atualizados, validados pelo schema `PostUpdate`.
    - **db**: Sessão do banco de dados.
    - **Retorna**: O post atualizado no formato `PostRead`.
    - **Levanta HTTPException 404**: Se o post a ser atualizado não for encontrado.
    """
    post_atualizado = atualizar_post(db = db, post_id = post_id, post = post)
    if not post_atualizado:
        raise HTTPException(status_code = status.HTTP_404_NOT_FOUND, detail= "Post Nao Encontrado")
    
    return post_atualizado



# --- ROTAS DE USUÁRIOS ---
@router.post("/users", response_model = UserRead, status_code=status.HTTP_201_CREATED)
def create_new_user(user:UserCreate, db:Session = Depends(get_db)):
    """Cria um novo usuário."""
    db_user = get_user_by_email(db, email= user.email)
    if db_user:
        raise HTTPException(status_code=404, detail="Usuario Ja Existe")
    
    return create_user(db=db, user=user)


@router.get("/users/", response_model=List[UserRead], status_code=status.HTTP_200_OK)
def read_users(db:Session = Depends(get_db), skip:int=0, limit:int=100):
    """Lista todos os usuários."""
    db_users = get_users(db, skip=skip, limit=limit)
    return db_users

@router.get("/users/{user_id}", response_model=UserRead, status_code=status.HTTP_200_OK)
def read_user(user_id:int , db:Session= Depends(get_db)):
    """Lê um usuário específico pelo ID."""
    db_user = get_user(db, user_id = user_id)
    if db_user is None:
        return HTTPException(status_code=404, detail = "Usuario Nao Encontrado")
    return db_user
