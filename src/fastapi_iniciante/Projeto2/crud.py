from sqlalchemy.orm import Session
from . import models
from .schemas import PostCreate, PostUpdate, UserCreate

def get_posts(db: Session, skip: int = 0, limit: int = 100) -> list[models.Post]:
    """
    Busca todos os posts no banco de dados com paginação.

    Args:
        db (Session): A sessão do banco de dados.
        skip (int): O número de registros a pular.
        limit (int): O número máximo de registros a retornar.

    Returns:
        List[models.Post]: Uma lista de posts.
    """
    return db.query(models.Post).offset(skip).limit(limit).all()


def create_post(db: Session, post: PostCreate, user_id: int) -> models.Post:
    """
    Cria um novo post no banco de dados.

    Args:
        db (Session): A sessão do banco de dados.
        post (PostCreate): Os dados do post a ser criado.
        user_id (int): O ID do usuário dono do post.

    Returns:
        models.Post: O post que foi criado.
    """
    db_post = models.Post(title=post.title, content=post.content, owner_id=user_id) # type: ignore
    db.add(db_post)
    db.commit()
    db.refresh(db_post)
    return db_post

    
def get_post_by_id(db: Session, post_id: int) -> models.Post | None:
    """
    Busca um único post pelo seu ID.

    Args:
        db (Session): A sessão do banco de dados.
        post_id (int): O ID do post a ser buscado.

    Returns:
        models.Post | None: O objeto do post se encontrado, caso contrário None.
    """
    db_post = db.query(models.Post).filter(models.Post.id == post_id).first()
    return db_post


def update_post(db: Session, post_id: int, post: PostUpdate) -> models.Post | None:
    """
    Atualiza um post existente no banco de dados.

    Args:
        db (Session): A sessão do banco de dados.
        post_id (int): O ID do post a ser atualizado.
        post (PostUpdate): Os novos dados do post.

    Returns:
        models.Post | None: O post atualizado se encontrado, caso contrário None.
    """
    db_post = db.query(models.Post).filter(models.Post.id == post_id).first()
    if db_post:
        update_data = post.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            setattr(db_post, key, value)
        
        db.commit()
        db.refresh(db_post)
    return db_post
       

def delete_post(db: Session, post_id: int) -> models.Post | None:
    """
    Deleta um post do banco de dados pelo seu ID.
    """
    db_post = db.query(models.Post).filter(models.Post.id == post_id).first()
    if db_post:
        db.delete(db_post)
        db.commit()

    return db_post


def get_user(db: Session, user_id: int) -> models.User | None:
    """Busca um usuário pelo ID."""
    return db.query(models.User).filter(models.User.id == user_id).first()


def get_user_by_email(db: Session, email: str) -> models.User | None:
    """Busca um usuário pelo email."""
    return db.query(models.User).filter(models.User.email == email).first()

def get_users(db: Session, skip: int = 0, limit: int = 100) -> list[models.User]:
    """Busca lista de usuários."""
    return db.query(models.User).offset(skip).limit(limit).all()


def create_user(db: Session, user: UserCreate) -> models.User:
    """
    Cria um novo usuário.
    Nota: Em uma aplicação real, devemos hashear a senha antes de salvar!
    """
    fake_hashed_password = user.password + "notreallyhashed"
    db_user = models.User(email=user.email, password=fake_hashed_password)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user 