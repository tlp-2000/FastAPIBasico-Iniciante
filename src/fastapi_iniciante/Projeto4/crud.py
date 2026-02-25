
from sqlalchemy.orm import Session
from . import models
from .schemas import CategoriaCreate, ProdutoCreate


def get_categoria(db: Session):
    """
    Retorna todas as categorias cadastradas no banco de dados.
    """
    return db.query(models.Categoria).all()


def create_categoria(db: Session, category: CategoriaCreate):
    """
    Cria uma nova categoria no banco de dados.
    Recebe os dados da categoria, adiciona e retorna a categoria criada.
    """
    db_category = models.Categoria(name=category.name)
    db.add(db_category)
    db.commit()
    db.refresh(db_category)
    return db_category


def get_produtos(db: Session, category_id: int):
    """
    Retorna todos os produtos. Se um category_id for informado, retorna apenas os produtos daquela categoria.
    """
    if category_id:
        return db.query(models.Produto).filter(models.Produto.category_id == category_id).all()
    else:
        return db.query(models.Produto).all()


def create_produtos(db: Session, produtos: ProdutoCreate):
    """
    Cria um novo produto no banco de dados.
    Recebe os dados do produto, adiciona e retorna o produto criado.
    """
    db_produtos = models.Produto(**produtos.model_dump()) # type: ignore
    db.add(db_produtos)
    db.commit()
    db.refresh(db_produtos)
    return db_produtos