from typing import Optional
from pydantic import BaseModel, EmailStr
from enum import Enum
from datetime import datetime

class ContatoSchema(BaseModel):
    email: EmailStr
    telefone: str

class ConsumidorSchema(BaseModel):
    nome: str
    email: EmailStr
    senha: str
    contato: ContatoSchema

class ConsumidorDB(ConsumidorSchema):
    id_consumidor: int
    class Config:
        orm_mode = True

class ConsumidorPublic(BaseModel):
    id_consumidor: int
    nome: str
    email: EmailStr
    contato: ContatoSchema
    class Config:
        orm_mode = True

class ConsumidorList(BaseModel):
    consumidores: list[ConsumidorPublic]

class ConsumidorUpdate(BaseModel):
    nome: Optional[str] = None
    email: Optional[EmailStr] = None
    senha: Optional[str] = None
    contato: Optional[ContatoSchema] = None

class Message(BaseModel):
    message: str

#SCHEMA DA ENTREGA

class EntregaSchema(BaseModel):
    datahorainicio: datetime
    status: str
    id_empresa: int

class EntregaCreate(EntregaSchema):
    datahoraconclusao: Optional[datetime] = None


class EntregaDB(EntregaCreate):
    id_entrega: int
    class Config:
        orm_mode = True


class EntregaPublic(BaseModel):
    id_entrega: int
    datahorainicio: datetime
    datahoraconclusao: Optional[datetime]
    status: str
    id_empresa: int
    class Config:
        orm_mode = True


class EntregaList(BaseModel):
    entregas: list[EntregaPublic]


class EntregaUpdate(BaseModel):
    datahorainicio: Optional[datetime] = None
    datahoraconclusao: Optional[datetime] = None
    status: Optional[str] = None

#SCHEMA DO PRODUTO

class ProdutoSchema(BaseModel):
    peso: float
    categoria: str       
    nome_produto: str
    id_consumidor: int
    id_entrega: int
    id_empresa: int

class ProdutoDB(ProdutoSchema):
    id_produto: int
    class Config:
        orm_mode = True

class ProdutoPublic(BaseModel):
    id_produto: int
    peso: float
    categoria: str
    nome_produto: str
    id_consumidor: int
    id_entrega: int
    id_empresa: int
    class Config:
        orm_mode = True

class ProdutoList(BaseModel):
    Produtos: list[ProdutoPublic]

class ProdutoUpdate(BaseModel):
    nome_produto: Optional[str] = None
    peso: Optional[float] = None
    categoria: Optional[str] = None
    id_consumidor: Optional[int] = None
    id_entrega: Optional[int] = None
    id_empresa: Optional[int] = None

#SCHEMA DA EMPRESA

class EmpresaSchema(BaseModel):
    nome_empresa: str
    email: EmailStr
    cnpj: str
    telefone: str
    senha: str


class EmpresaCreate(EmpresaSchema):
    pass


class EmpresaDB(EmpresaSchema):
    id_empresa: int

    class Config:
        orm_mode = True


class EmpresaPublic(BaseModel):
    id_empresa: int
    nome_empresa: str
    email: EmailStr
    cnpj: str
    telefone: str

    class Config:
        orm_mode = True


class EmpresaList(BaseModel):
    empresas: list[EmpresaPublic]


class EmpresaUpdate(BaseModel):
    nome_empresa: Optional[str] = None
    email: Optional[EmailStr] = None
    cnpj: Optional[str] = None
    telefone: Optional[str] = None
    senha: Optional[str] = None