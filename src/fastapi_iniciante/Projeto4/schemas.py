"""
Schemas Pydantic para validação e serialização de dados.

Enquanto o 'models.py' define como os dados são salvos no banco,
o 'schemas.py' define como os dados trafegam na API (entrada e saída).
Eles funcionam como um contrato, garantindo que os tipos (texto, número) estejam corretos.
"""
from pydantic import BaseModel
from typing import List, Optional

# ==========================================
# SCHEMAS DE PRODUTO
# ==========================================

class ProdutoBase(BaseModel):
    """
    Base comum para os schemas de Produto.
    Contém os campos que são compartilhados tanto na criação quanto na leitura.
    """
    name: str  # Nome do produto (Obrigatório, deve ser texto)
    price: float  # Preço do produto (Obrigatório, deve ser número decimal)
    description: str

class ProdutoCreate(ProdutoBase):
    """
    Schema usado para receber dados ao CRIAR um novo produto (Input).
    
    Além do nome e preço (herdados de ProdutoBase), precisamos do ID da categoria
    para saber a qual grupo este produto pertence.
    """
    category_id: int

class ProdutoRead(ProdutoBase):
    """
    Schema usado para RETORNAR dados de um produto ao usuário (Output).
    
    Herda nome e preço, e adiciona o ID gerado pelo banco de dados.
    """
    id: int
    category_id: int

    # A classe Config é necessária para que o Pydantic consiga ler dados
    # diretamente dos objetos do SQLAlchemy (ORM).
    # Sem isso, teríamos que converter o objeto do banco para dicionário manualmente.
    class Config:
        from_attributes = True

# ==========================================
# SCHEMAS DE CATEGORIA
# ==========================================

class CategoriaBase(BaseModel):
    """
    Base comum para os schemas de Categoria.
    """
    name: str  # Nome da categoria (Obrigatório)

class CategoriaCreate(CategoriaBase):
    """
    Schema usado para CRIAR uma nova categoria.
    Não adiciona campos novos, apenas herda o nome.
    """
    pass

class CategoriaRead(CategoriaBase):
    """
    Schema usado para RETORNAR uma categoria.
    Inclui o ID e a lista de produtos dessa categoria.
    """
    id: int
    
    # Retorna uma lista de produtos usando o schema ProdutoRead definido acima.
    # Se não houver produtos, retorna uma lista vazia [].
    products: List[ProdutoRead] = []

    class Config:
        from_attributes = True