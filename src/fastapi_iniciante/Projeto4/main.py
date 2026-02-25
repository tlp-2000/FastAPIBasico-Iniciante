from typing import List
from fastapi import FastAPI, Depends, status, HTTPException
from sqlalchemy.orm import Session
from . import models, database, schemas, crud
#uvicorn src.fastapi_iniciante.Projeto4.main:app --reload

# Cria todas as tabelas do banco de dados definidas em models.py
models.Base.metadata.create_all(bind=database.engine)

# Instancia a aplicação FastAPI
app = FastAPI(title="TechStore Catalog API")

# =========================
# Rotas de Categoria
# =========================

@app.post("/categorias/", response_model=schemas.CategoriaRead, status_code=201)
def create_categoria(Categoria: schemas.CategoriaCreate, db: Session = Depends(database.get_session)):
    """
    Cria uma nova categoria no banco de dados.
    - Categoria: dados da categoria a ser criada (validados pelo schema CategoriaCreate)
    - db: sessão do banco de dados (injeção de dependência)
    Retorna a categoria criada.
    """
    return crud.create_categoria(db, Categoria)

@app.get("/categorias/", response_model=List[schemas.CategoriaRead], status_code=200)
def list_categoria(db: Session = Depends(database.get_session)):
    """
    Lista todas as categorias cadastradas no banco de dados.
    - db: sessão do banco de dados (injeção de dependência)
    Retorna uma lista de categorias.
    """
    return crud.get_categoria(db)

# =========================
# Rotas de Produto
# =========================

@app.get("/produtos", response_model=List[schemas.CategoriaRead], status_code=200)
def list_produtos(categoria_id: int, db: Session = Depends(database.get_session)):
    """
    Lista todos os produtos de uma categoria específica.
    - categoria_id: ID da categoria para filtrar os produtos
    - db: sessão do banco de dados (injeção de dependência)
    Retorna uma lista de produtos da categoria informada.
    """
    return crud.get_produtos(db, categoria_id)

@app.post("/produtos/", response_model=schemas.ProdutoRead, status_code=201)
def create_produtos(produto: schemas.ProdutoCreate, db: Session = Depends(database.get_session)):
    """
    Cria um novo produto vinculado a uma categoria existente.
    - produto: dados do produto a ser criado (validados pelo schema ProdutoCreate)
    - db: sessão do banco de dados (injeção de dependência)
    Se a categoria não existir, retorna erro 404.
    Retorna o produto criado.
    """
    db_cate = db.query(models.Categoria).filter(models.Categoria.id == produto.category_id).first()
    if not db_cate:
        raise HTTPException(status_code=404, detail="Categoria Nao Encontrada, Nao E Possivel Cria O Produto")
    return crud.create_produtos(db, produto)