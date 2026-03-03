from datetime import datetime
from sqlalchemy.orm import Session
from fast_zero import models


class TestConsumidorModel:
    """Testes unitários para o modelo Consumidor"""

    def test_criar_consumidor(self, db_session: Session):
        """Deve criar um consumidor com dados válidos"""
        consumidor = models.Consumidor(
            nome="João Silva",
            email="joao@teste.com",
            senha="senha123",
            contato="João Silva - (11) 98765-4321"
        )
        db_session.add(consumidor)
        db_session.commit()
        db_session.refresh(consumidor)

        assert consumidor.id_consumidor is not None
        assert consumidor.nome == "João Silva"
        assert consumidor.email == "joao@teste.com"

    def test_consumidor_email_valido(self, db_session: Session):
        """Email de consumidor deve ser válido"""
        consumidor = models.Consumidor(
            nome="Consumidor 1",
            email="valido@teste.com",
            senha="senha123",
            contato="Contato Válido - (11) 91234-5678"
        )
        db_session.add(consumidor)
        db_session.commit()
        db_session.refresh(consumidor)

        assert "@" in consumidor.email


class TestEmpresaModel:
    """Testes unitários para o modelo Empresa"""

    def test_criar_empresa(self, db_session: Session):
        """Deve criar uma empresa com dados válidos"""
        empresa = models.Empresa(
            nome_empresa="DroneExpress",
            email="empresa@teste.com",
            cnpj="12.345.678/0001-90",
            telefone="1133333333",
            senha="senha123"
        )
        db_session.add(empresa)
        db_session.commit()
        db_session.refresh(empresa)

        assert empresa.id_empresa is not None
        assert empresa.nome_empresa == "DroneExpress"
        assert empresa.cnpj == "12.345.678/0001-90"

    def test_empresa_campos_obrigatorios(self, db_session: Session):
        """Empresa deve ter todos os campos obrigatórios"""
        empresa = models.Empresa(
            nome_empresa="Transportadora XYZ",
            email="transp@teste.com",
            cnpj="99.999.999/0001-99",
            telefone="1155555555",
            senha="senha123"
        )
        db_session.add(empresa)
        db_session.commit()
        db_session.refresh(empresa)

        assert empresa.nome_empresa is not None
        assert empresa.email is not None
        assert empresa.cnpj is not None


class TestEntregaModel:
    """Testes unitários para o modelo Entrega"""

    def test_criar_entrega(self, db_session: Session):
        """Deve criar uma entrega com dados válidos"""
        empresa = models.Empresa(
            nome_empresa="Transportadora",
            email="transp@teste.com",
            cnpj="99.999.999/0001-99",
            telefone="1155555555",
            senha="senha123"
        )
        db_session.add(empresa)
        db_session.commit()
        db_session.refresh(empresa)

        entrega = models.Entrega(
            datahorainicio=datetime(2026, 3, 3, 10, 0, 0),
            status="em_transito",
            id_empresa=empresa.id_empresa
        )
        db_session.add(entrega)
        db_session.commit()
        db_session.refresh(entrega)

        assert entrega.id_entrega is not None
        assert entrega.status == "em_transito"
        assert entrega.id_empresa == empresa.id_empresa

    def test_entrega_status_valido(self, db_session: Session):
        """Status de entrega deve ser válido"""
        empresa = models.Empresa(
            nome_empresa="Transportadora",
            email="transp@teste.com",
            cnpj="88.888.888/0001-88",
            telefone="1166666666",
            senha="senha123"
        )
        db_session.add(empresa)
        db_session.commit()
        db_session.refresh(empresa)

        entrega = models.Entrega(
            datahorainicio=datetime(2026, 3, 3, 10, 0, 0),
            status="entregue",
            id_empresa=empresa.id_empresa
        )
        db_session.add(entrega)
        db_session.commit()
        db_session.refresh(entrega)

        assert entrega.status in ["pendente", "em_transito", "entregue", "cancelada"]


class TestProdutoModel:
    """Testes unitários para o modelo Produto"""

    def test_criar_produto(self, db_session: Session):
        """Deve criar um produto com dados válidos"""
        consumidor = models.Consumidor(
            nome="Cliente",
            email="cliente@teste.com",
            senha="senha123",
            contato="Cliente Teste - (11) 99999-9999"
        )
        empresa = models.Empresa(
            nome_empresa="Transportadora",
            email="transp@teste.com",
            cnpj="77.777.777/0001-77",
            telefone="1177777777",
            senha="senha123"
        )
        entrega = models.Entrega(
            datahorainicio=datetime(2026, 3, 3, 10, 0, 0),
            status="em_transito",
            id_empresa=None
        )

        db_session.add(consumidor)
        db_session.add(empresa)
        db_session.commit()
        db_session.refresh(consumidor)
        db_session.refresh(empresa)

        entrega.id_empresa = empresa.id_empresa
        db_session.add(entrega)
        db_session.commit()
        db_session.refresh(entrega)

        produto = models.Produto(
            nome_produto="Laptop",
            peso=2.5,
            categoria="eletrônicos",
            id_consumidor=consumidor.id_consumidor,
            id_entrega=entrega.id_entrega,
            id_empresa=empresa.id_empresa
        )
        db_session.add(produto)
        db_session.commit()
        db_session.refresh(produto)

        assert produto.id_produto is not None
        assert produto.nome_produto == "Laptop"
        assert produto.peso == 2.5
        assert produto.categoria == "eletrônicos"

    def test_produto_peso_positivo(self, db_session: Session):
        """Peso do produto deve ser positivo"""
        consumidor = models.Consumidor(
            nome="Cliente",
            email="cliente@teste.com",
            senha="senha123",
            contato="Cliente Teste - (11) 99999-9999"
        )
        empresa = models.Empresa(
            nome_empresa="Transportadora",
            email="transp@teste.com",
            cnpj="66.666.666/0001-66",
            telefone="1166666666",
            senha="senha123"
        )
        entrega = models.Entrega(
            datahorainicio=datetime(2026, 3, 3, 10, 0, 0),
            status="em_transito",
            id_empresa=None
        )

        db_session.add(consumidor)
        db_session.add(empresa)
        db_session.commit()
        db_session.refresh(consumidor)
        db_session.refresh(empresa)

        entrega.id_empresa = empresa.id_empresa
        db_session.add(entrega)
        db_session.commit()
        db_session.refresh(entrega)

        produto = models.Produto(
            nome_produto="Produto",
            peso=5.0,
            categoria="teste",
            id_consumidor=consumidor.id_consumidor,
            id_entrega=entrega.id_entrega,
            id_empresa=empresa.id_empresa
        )
        db_session.add(produto)
        db_session.commit()
        db_session.refresh(produto)

        assert produto.peso > 0