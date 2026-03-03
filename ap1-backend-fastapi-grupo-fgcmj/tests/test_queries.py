import datetime

from fast_zero.models import Consumidor, Produto, Entrega, Empresa


def test_insert_and_query_consumidor(db_session):
    c = Consumidor(
        nome="Ana",
        email="ana@example.com",
        senha="secret",
        contato={"email": "ana@example.com", "telefone": "1111"},
    )
    db_session.add(c)
    db_session.commit()
    db_session.refresh(c)

    q = db_session.query(Consumidor).filter_by(email="ana@example.com").one()
    assert q.nome == "Ana"
    assert q.contato["telefone"] == "1111"


def test_update_consumidor(db_session):
    c = Consumidor(
        nome="Beto",
        email="beto@example.com",
        senha="x",
        contato={"email": "beto@example.com", "telefone": "2222"},
    )
    db_session.add(c)
    db_session.commit()
    db_session.refresh(c)

    c.nome = "Beto Silva"
    db_session.commit()

    q = db_session.query(Consumidor).filter_by(email="beto@example.com").one()
    assert q.nome == "Beto Silva"


def test_delete_consumidor(db_session):
    c = Consumidor(
        nome="C",
        email="c@example.com",
        senha="x",
        contato={"email": "c@example.com", "telefone": "333"},
    )
    db_session.add(c)
    db_session.commit()
    db_session.refresh(c)

    db_session.delete(c)
    db_session.commit()

    count = db_session.query(Consumidor).filter_by(email="c@example.com").count()
    assert count == 0


def test_filter_produto_by_categoria(db_session):
    # Criar consumidor, empresa e entrega necessários
    consumidor = Consumidor(
        nome="Teste",
        email="teste@example.com",
        senha="secret",
        contato={"email": "teste@example.com", "telefone": "1111"},
    )
    db_session.add(consumidor)
    db_session.flush()
    
    empresa = Empresa(
        nome_empresa="Empresa Teste",
        email="empresa@example.com",
        cnpj="12.345.678/0001-90",
        telefone="1133333333",
        senha="secret",
    )
    db_session.add(empresa)
    db_session.flush()
    
    entrega = Entrega(
        datahorainicio=datetime.datetime.now(datetime.UTC),
        status="pendente",
        id_empresa=empresa.id_empresa,
    )
    db_session.add(entrega)
    db_session.flush()
    
    p1 = Produto(
        peso=1.0,
        categoria="A",
        nome_produto="Prod A",
        id_consumidor=consumidor.id_consumidor,
        id_entrega=entrega.id_entrega,
        id_empresa=empresa.id_empresa,
    )
    p2 = Produto(
        peso=2.0,
        categoria="B",
        nome_produto="Prod B",
        id_consumidor=consumidor.id_consumidor,
        id_entrega=entrega.id_entrega,
        id_empresa=empresa.id_empresa,
    )
    db_session.add_all([p1, p2])
    db_session.commit()

    results = db_session.query(Produto).filter_by(categoria="A").all()
    assert len(results) == 1
    assert results[0].nome_produto == "Prod A"


def test_entrega_status_update(db_session):
    # Criar empresa necessária para entrega
    empresa = Empresa(
        nome_empresa="Empresa Teste",
        email="empresa_entrega@example.com",
        cnpj="98.765.432/0001-01",
        telefone="1144444444",
        senha="secret",
    )
    db_session.add(empresa)
    db_session.flush()
    
    e = Entrega(
        datahorainicio=datetime.datetime.now(datetime.UTC),
        status="pendente",
        id_empresa=empresa.id_empresa,
    )
    db_session.add(e)
    db_session.commit()
    db_session.refresh(e)

    e.status = "concluida"
    e.datahoraconclusao = datetime.datetime.now(datetime.UTC)
    db_session.commit()

    q = db_session.query(Entrega).filter_by(id_entrega=e.id_entrega).one()
    assert q.status == "concluida"
    assert q.datahoraconclusao is not None
