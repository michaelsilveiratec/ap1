from fastapi import FastAPI, HTTPException, Depends
from sqlalchemy.orm import Session

from . import models
from .database import get_db
from .schemas import (
    ConsumidorSchema,
    ConsumidorPublic,
    ConsumidorList,
    ConsumidorUpdate,
    Message,
    EntregaSchema,
    EntregaPublic,
    EntregaList,
    EntregaUpdate,
    ProdutoSchema,
    ProdutoPublic,
    ProdutoList,
    ProdutoUpdate,
    EmpresaSchema,
    EmpresaPublic,
    EmpresaList,
    EmpresaUpdate,
)

app = FastAPI()


@app.get("/", summary="Endpoint raiz")
def read_root():
    return {"message": "API funcionando"}



@app.post("/consumidores/", response_model=ConsumidorPublic, status_code=201)
def create_consumidor(consumidor: ConsumidorSchema, db: Session = Depends(get_db)):
    if db.query(models.Consumidor).filter_by(email=consumidor.email).first():
        raise HTTPException(status_code=400, detail="Email já cadastrado")

    obj = models.Consumidor(
        nome=consumidor.nome,
        email=consumidor.email,
        senha=consumidor.senha,
        contato=consumidor.contato.model_dump() if hasattr(consumidor.contato, "model_dump") else consumidor.contato,
    )
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj


@app.get("/consumidores/", response_model=ConsumidorList)
def read_consumidores(db: Session = Depends(get_db)):
    return {"consumidores": db.query(models.Consumidor).all()}


@app.put("/consumidores/{consumidor_id}", response_model=ConsumidorPublic)
def update_consumidor(consumidor_id: int, consumidor: ConsumidorSchema, db: Session = Depends(get_db)):
    obj = db.query(models.Consumidor).filter_by(id_consumidor=consumidor_id).first()
    if not obj:
        raise HTTPException(status_code=404, detail="Consumidor não encontrado")

    obj.nome = consumidor.nome
    obj.email = consumidor.email
    obj.senha = consumidor.senha
    obj.contato = consumidor.contato.model_dump() if hasattr(consumidor.contato, "model_dump") else consumidor.contato
    db.commit()
    db.refresh(obj)
    return obj


@app.patch("/consumidores/{consumidor_id}", response_model=ConsumidorPublic)
def patch_consumidor(consumidor_id: int, consumidor: ConsumidorUpdate, db: Session = Depends(get_db)):
    obj = db.query(models.Consumidor).filter_by(id_consumidor=consumidor_id).first()
    if not obj:
        raise HTTPException(status_code=404, detail="Consumidor não encontrado")

    for k, v in consumidor.model_dump(exclude_unset=True).items():
        setattr(obj, k, v.model_dump() if k == "contato" and hasattr(v, "model_dump") else v)

    db.commit()
    db.refresh(obj)
    return obj


@app.delete("/consumidores/{consumidor_id}", response_model=Message)
def delete_consumidor(consumidor_id: int, db: Session = Depends(get_db)):
    obj = db.query(models.Consumidor).filter_by(id_consumidor=consumidor_id).first()
    if not obj:
        raise HTTPException(status_code=404, detail="Consumidor não encontrado")
    db.delete(obj)
    db.commit()
    return {"message": "Consumidor removido com sucesso"}



@app.post("/empresas/", response_model=EmpresaPublic, status_code=201)
def create_empresa(empresa: EmpresaSchema, db: Session = Depends(get_db)):
    if db.query(models.Empresa).filter_by(email=empresa.email).first():
        raise HTTPException(status_code=400, detail="Email já cadastrado")
    if db.query(models.Empresa).filter_by(cnpj=empresa.cnpj).first():
        raise HTTPException(status_code=400, detail="CNPJ já cadastrado")

    obj = models.Empresa(
        nome_empresa=empresa.nome_empresa,
        email=empresa.email,
        cnpj=empresa.cnpj,
        telefone=empresa.telefone,
        senha=empresa.senha,
    )
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj


@app.get("/empresas/", response_model=EmpresaList)
def read_empresas(db: Session = Depends(get_db)):
    return {"empresas": db.query(models.Empresa).all()}


@app.put("/empresas/{empresa_id}", response_model=EmpresaPublic)
def update_empresa(empresa_id: int, empresa: EmpresaSchema, db: Session = Depends(get_db)):
    obj = db.query(models.Empresa).filter_by(id_empresa=empresa_id).first()
    if not obj:
        raise HTTPException(status_code=404, detail="Empresa não encontrada")

    if db.query(models.Empresa).filter(models.Empresa.email == empresa.email, models.Empresa.id_empresa != empresa_id).first():
        raise HTTPException(status_code=400, detail="Email já cadastrado")
    if db.query(models.Empresa).filter(models.Empresa.cnpj == empresa.cnpj, models.Empresa.id_empresa != empresa_id).first():
        raise HTTPException(status_code=400, detail="CNPJ já cadastrado")

    obj.nome_empresa = empresa.nome_empresa
    obj.email = empresa.email
    obj.cnpj = empresa.cnpj
    obj.telefone = empresa.telefone
    obj.senha = empresa.senha
    db.commit()
    db.refresh(obj)
    return obj


@app.patch("/empresas/{empresa_id}", response_model=EmpresaPublic)
def patch_empresa(empresa_id: int, empresa: EmpresaUpdate, db: Session = Depends(get_db)):
    obj = db.query(models.Empresa).filter_by(id_empresa=empresa_id).first()
    if not obj:
        raise HTTPException(status_code=404, detail="Empresa não encontrada")

    data = empresa.model_dump(exclude_unset=True)

    if "email" in data and db.query(models.Empresa).filter(models.Empresa.email == data["email"], models.Empresa.id_empresa != empresa_id).first():
        raise HTTPException(status_code=400, detail="Email já cadastrado")
    if "cnpj" in data and db.query(models.Empresa).filter(models.Empresa.cnpj == data["cnpj"], models.Empresa.id_empresa != empresa_id).first():
        raise HTTPException(status_code=400, detail="CNPJ já cadastrado")

    for k, v in data.items():
        setattr(obj, k, v)

    db.commit()
    db.refresh(obj)
    return obj


@app.delete("/empresas/{empresa_id}", response_model=Message)
def delete_empresa(empresa_id: int, db: Session = Depends(get_db)):
    obj = db.query(models.Empresa).filter_by(id_empresa=empresa_id).first()
    if not obj:
        raise HTTPException(status_code=404, detail="Empresa não encontrada")
    db.delete(obj)
    db.commit()
    return {"message": "Empresa removida com sucesso"}



@app.post("/entregas/", response_model=EntregaPublic, status_code=201)
def create_entrega(entrega: EntregaSchema, db: Session = Depends(get_db)):
    # REGISTRA — valida empresa
    if not db.query(models.Empresa).filter_by(id_empresa=entrega.id_empresa).first():
        raise HTTPException(status_code=404, detail="Empresa não encontrada")

    obj = models.Entrega(
        datahorainicio=entrega.datahorainicio,
        datahoraconclusao=getattr(entrega, "datahoraconclusao", None),
        status=entrega.status,
        id_empresa=entrega.id_empresa,
    )
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj


@app.get("/entregas/", response_model=EntregaList)
def read_entregas(db: Session = Depends(get_db)):
    return {"entregas": db.query(models.Entrega).all()}


@app.patch("/entregas/{entrega_id}", response_model=EntregaPublic)
def patch_entrega(entrega_id: int, entrega: EntregaUpdate, db: Session = Depends(get_db)):
    obj = db.query(models.Entrega).filter_by(id_entrega=entrega_id).first()
    if not obj:
        raise HTTPException(status_code=404, detail="Entrega não encontrada")

    for k, v in entrega.model_dump(exclude_unset=True).items():
        setattr(obj, k, v)

    db.commit()
    db.refresh(obj)
    return obj


@app.delete("/entregas/{entrega_id}", response_model=Message)
def delete_entrega(entrega_id: int, db: Session = Depends(get_db)):
    obj = db.query(models.Entrega).filter_by(id_entrega=entrega_id).first()
    if not obj:
        raise HTTPException(status_code=404, detail="Entrega não encontrada")
    db.delete(obj)
    db.commit()
    return {"message": "Entrega removida com sucesso"}



@app.post("/produtos/", response_model=ProdutoPublic, status_code=201)
def create_produto(produto: ProdutoSchema, db: Session = Depends(get_db)):
    if not db.query(models.Consumidor).filter_by(id_consumidor=produto.id_consumidor).first():
        raise HTTPException(status_code=404, detail="Consumidor não encontrado")
    if not db.query(models.Entrega).filter_by(id_entrega=produto.id_entrega).first():
        raise HTTPException(status_code=404, detail="Entrega não encontrada")

    if not db.query(models.Empresa).filter_by(id_empresa=produto.id_empresa).first():
        raise HTTPException(status_code=404, detail="Empresa não encontrada")

    obj = models.Produto(
        peso=produto.peso,
        categoria=produto.categoria,
        nome_produto=produto.nome_produto,
        id_consumidor=produto.id_consumidor,
        id_entrega=produto.id_entrega,
        id_empresa=produto.id_empresa,
    )
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj


@app.get("/produtos/", response_model=ProdutoList)
def read_produtos(db: Session = Depends(get_db)):
    return {"Produtos": db.query(models.Produto).all()}


@app.put("/produtos/{produto_id}", response_model=ProdutoPublic)
def update_produto(produto_id: int, produto: ProdutoSchema, db: Session = Depends(get_db)):
    obj = db.query(models.Produto).filter_by(id_produto=produto_id).first()
    if not obj:
        raise HTTPException(status_code=404, detail="Produto não encontrado")

    if not db.query(models.Consumidor).filter_by(id_consumidor=produto.id_consumidor).first():
        raise HTTPException(status_code=404, detail="Consumidor não encontrado")
    if not db.query(models.Entrega).filter_by(id_entrega=produto.id_entrega).first():
        raise HTTPException(status_code=404, detail="Entrega não encontrada")
    if not db.query(models.Empresa).filter_by(id_empresa=produto.id_empresa).first():
        raise HTTPException(status_code=404, detail="Empresa não encontrada")

    obj.peso = produto.peso
    obj.categoria = produto.categoria
    obj.nome_produto = produto.nome_produto
    obj.id_consumidor = produto.id_consumidor
    obj.id_entrega = produto.id_entrega
    obj.id_empresa = produto.id_empresa
    db.commit()
    db.refresh(obj)
    return obj


@app.patch("/produtos/{produto_id}", response_model=ProdutoPublic)
def patch_produto(produto_id: int, produto: ProdutoUpdate, db: Session = Depends(get_db)):
    obj = db.query(models.Produto).filter_by(id_produto=produto_id).first()
    if not obj:
        raise HTTPException(status_code=404, detail="Produto não encontrado")

    data = produto.model_dump(exclude_unset=True)

    if "id_consumidor" in data and not db.query(models.Consumidor).filter_by(id_consumidor=data["id_consumidor"]).first():
        raise HTTPException(status_code=404, detail="Consumidor não encontrado")
    if "id_entrega" in data and not db.query(models.Entrega).filter_by(id_entrega=data["id_entrega"]).first():
        raise HTTPException(status_code=404, detail="Entrega não encontrada")
    if "id_empresa" in data and not db.query(models.Empresa).filter_by(id_empresa=data["id_empresa"]).first():
        raise HTTPException(status_code=404, detail="Empresa não encontrada")

    for k, v in data.items():
        setattr(obj, k, v)

    db.commit()
    db.refresh(obj)
    return obj


@app.delete("/produtos/{produto_id}", response_model=Message)
def delete_produto(produto_id: int, db: Session = Depends(get_db)):
    obj = db.query(models.Produto).filter_by(id_produto=produto_id).first()
    if not obj:
        raise HTTPException(status_code=404, detail="Produto não encontrado")
    db.delete(obj)
    db.commit()
    return {"message": "Produto removido com sucesso"}