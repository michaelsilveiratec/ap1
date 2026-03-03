from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey
from sqlalchemy.types import JSON
from sqlalchemy.orm import relationship
from datetime import datetime
from .database import Base


class Consumidor(Base):
    __tablename__ = "consumidores"

    id_consumidor = Column(Integer, primary_key=True, index=True)
    nome = Column(String, nullable=False)
    email = Column(String, unique=True, nullable=False, index=True)
    senha = Column(String, nullable=False)
    contato = Column(JSON, nullable=False)

    produtos = relationship("Produto", back_populates="consumidor", cascade="all, delete-orphan")


class Empresa(Base):
    __tablename__ = "empresa"

    id_empresa = Column(Integer, primary_key=True, index=True)
    nome_empresa = Column(String, nullable=False)
    email = Column(String, unique=True, nullable=False, index=True)
    cnpj = Column(String, unique=True, nullable=False)
    telefone = Column(String, nullable=False)
    senha = Column(String, nullable=False)

    produtos = relationship("Produto", back_populates="empresa", cascade="all, delete-orphan")
    entregas = relationship("Entrega", back_populates="empresa", cascade="all, delete-orphan")


class Entrega(Base):
    __tablename__ = "entregas"

    id_entrega = Column(Integer, primary_key=True, index=True)
    datahorainicio = Column(DateTime, default=datetime.utcnow, nullable=False)
    datahoraconclusao = Column(DateTime, nullable=True)
    status = Column(String, nullable=False)

    id_empresa = Column(Integer, ForeignKey("empresa.id_empresa"), nullable=False)
    empresa = relationship("Empresa", back_populates="entregas")

    produtos = relationship("Produto", back_populates="entrega", cascade="all, delete-orphan")


class Produto(Base):
    __tablename__ = "produtos"

    id_produto = Column(Integer, primary_key=True, index=True)
    peso = Column(Float, nullable=False)
    categoria = Column(String, nullable=False)
    nome_produto = Column(String, nullable=False)

    id_consumidor = Column(Integer, ForeignKey("consumidores.id_consumidor"), nullable=False)
    consumidor = relationship("Consumidor", back_populates="produtos")

    id_entrega = Column(Integer, ForeignKey("entregas.id_entrega"), nullable=False)
    entrega = relationship("Entrega", back_populates="produtos")

    id_empresa = Column(Integer, ForeignKey("empresa.id_empresa"), nullable=False)
    empresa = relationship("Empresa", back_populates="produtos")