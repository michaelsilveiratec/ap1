import pytest
from datetime import datetime


class TesteEndpointRaiz:
    def test_ler_raiz(self, client):
        response = client.get("/")
        assert response.status_code == 200
        assert response.json() == {"message": "API funcionando"}


class TesteConsumidorEndpoints:
    @pytest.fixture
    def dados_consumidor(self):
        return {
            "nome": "João Silva",
            "email": "joao@example.com",
            "senha": "senha123",
            "contato": {
                "email": "joao@example.com",
                "telefone": "1199999999"
            }
        }

    def test_criar_consumidor(self, client, dados_consumidor):
        response = client.post("/consumidores/", json=dados_consumidor)
        assert response.status_code == 201
        data = response.json()
        assert data["nome"] == dados_consumidor["nome"]
        assert data["email"] == dados_consumidor["email"]
        assert data["id_consumidor"] is not None

    def test_criar_consumidor_email_duplicado(self, client, dados_consumidor):
        client.post("/consumidores/", json=dados_consumidor)
        response = client.post("/consumidores/", json=dados_consumidor)
        assert response.status_code == 400
        assert "Email já cadastrado" in response.json()["detail"]

    def test_listar_consumidores(self, client, dados_consumidor):
        client.post("/consumidores/", json=dados_consumidor)
        response = client.get("/consumidores/")
        assert response.status_code == 200
        data = response.json()
        assert len(data["consumidores"]) == 1
        assert data["consumidores"][0]["nome"] == dados_consumidor["nome"]

    def test_listar_consumidores_vazio(self, client):
        response = client.get("/consumidores/")
        assert response.status_code == 200
        data = response.json()
        assert data["consumidores"] == []

    def test_atualizar_consumidor(self, client, dados_consumidor):
        create_response = client.post("/consumidores/", json=dados_consumidor)
        consumidor_id = create_response.json()["id_consumidor"]
        
        dados_atualizados = {
            "nome": "João Silva Atualizado",
            "email": "joao_novo@example.com",
            "senha": "novaSenha123",
            "contato": {
                "email": "joao_novo@example.com",
                "telefone": "1188888888"
            }
        }
        
        response = client.put(f"/consumidores/{consumidor_id}", json=dados_atualizados)
        assert response.status_code == 200
        data = response.json()
        assert data["nome"] == dados_atualizados["nome"]
        assert data["email"] == dados_atualizados["email"]

    def test_atualizar_consumidor_nao_encontrado(self, client, dados_consumidor):
        response = client.put("/consumidores/999", json=dados_consumidor)
        assert response.status_code == 404
        assert "não encontrado" in response.json()["detail"]

    def test_editar_consumidor(self, client, dados_consumidor):
        create_response = client.post("/consumidores/", json=dados_consumidor)
        consumidor_id = create_response.json()["id_consumidor"]
        
        dados_patch = {"nome": "João Alterado"}
        response = client.patch(f"/consumidores/{consumidor_id}", json=dados_patch)
        assert response.status_code == 200
        data = response.json()
        assert data["nome"] == "João Alterado"
        assert data["email"] == dados_consumidor["email"]

    def test_editar_consumidor_nao_encontrado(self, client):
        response = client.patch("/consumidores/999", json={"nome": "Novo Nome"})
        assert response.status_code == 404

    def test_deletar_consumidor(self, client, dados_consumidor):
        create_response = client.post("/consumidores/", json=dados_consumidor)
        consumidor_id = create_response.json()["id_consumidor"]
        
        response = client.delete(f"/consumidores/{consumidor_id}")
        assert response.status_code == 200
        assert "removido com sucesso" in response.json()["message"]
        
        # Verifica deleção
        get_response = client.get("/consumidores/")
        assert len(get_response.json()["consumidores"]) == 0

    def test_deletar_consumidor_nao_encontrado(self, client):
        response = client.delete("/consumidores/999")
        assert response.status_code == 404


class TesteEmpresaEndpoints:
    @pytest.fixture
    def dados_empresa(self):
        return {
            "nome_empresa": "Tech Corp",
            "email": "tech@example.com",
            "cnpj": "12.345.678/0001-90",
            "telefone": "1133333333",
            "senha": "senha123"
        }

    def test_criar_empresa(self, client, dados_empresa):
        response = client.post("/empresas/", json=dados_empresa)
        assert response.status_code == 201
        data = response.json()
        assert data["nome_empresa"] == dados_empresa["nome_empresa"]
        assert data["email"] == dados_empresa["email"]
        assert data["id_empresa"] is not None

    def test_criar_empresa_email_duplicado(self, client, dados_empresa):
        client.post("/empresas/", json=dados_empresa)
        response = client.post("/empresas/", json=dados_empresa)
        assert response.status_code == 400
        assert "Email já cadastrado" in response.json()["detail"]

    def test_criar_empresa_cnpj_duplicado(self, client, dados_empresa):
        client.post("/empresas/", json=dados_empresa)
        dados_empresa_2 = dados_empresa.copy()
        dados_empresa_2["email"] = "outra@example.com"
        response = client.post("/empresas/", json=dados_empresa_2)
        assert response.status_code == 400
        assert "CNPJ já cadastrado" in response.json()["detail"]

    def test_listar_empresas(self, client, dados_empresa):
        client.post("/empresas/", json=dados_empresa)
        response = client.get("/empresas/")
        assert response.status_code == 200
        data = response.json()
        assert len(data["empresas"]) == 1
        assert data["empresas"][0]["nome_empresa"] == dados_empresa["nome_empresa"]

    def test_listar_empresas_vazio(self, client):
        response = client.get("/empresas/")
        assert response.status_code == 200
        data = response.json()
        assert data["empresas"] == []

    def test_atualizar_empresa(self, client, dados_empresa):
        create_response = client.post("/empresas/", json=dados_empresa)
        empresa_id = create_response.json()["id_empresa"]
        
        dados_atualizados = {
            "nome_empresa": "Tech Corp Updated",
            "email": "tech_updated@example.com",
            "cnpj": "98.765.432/0001-01",
            "telefone": "1144444444",
            "senha": "novaSenha"
        }
        
        response = client.put(f"/empresas/{empresa_id}", json=dados_atualizados)
        assert response.status_code == 200
        data = response.json()
        assert data["nome_empresa"] == dados_atualizados["nome_empresa"]

    def test_atualizar_empresa_nao_encontrada(self, client, dados_empresa):
        response = client.put("/empresas/999", json=dados_empresa)
        assert response.status_code == 404

    def test_editar_empresa(self, client, dados_empresa):
        create_response = client.post("/empresas/", json=dados_empresa)
        empresa_id = create_response.json()["id_empresa"]
        
        dados_patch = {"nome_empresa": "Tech Corp Atualizada"}
        response = client.patch(f"/empresas/{empresa_id}", json=dados_patch)
        assert response.status_code == 200
        data = response.json()
        assert data["nome_empresa"] == "Tech Corp Atualizada"

    def test_deletar_empresa(self, client, dados_empresa):
        create_response = client.post("/empresas/", json=dados_empresa)
        empresa_id = create_response.json()["id_empresa"]
        
        response = client.delete(f"/empresas/{empresa_id}")
        assert response.status_code == 200
        assert "removida com sucesso" in response.json()["message"]


class TesteEntregaEndpoints:
    @pytest.fixture
    def dados_empresa(self):
        return {
            "nome_empresa": "Tech Corp",
            "email": "tech@example.com",
            "cnpj": "12.345.678/0001-90",
            "telefone": "1133333333",
            "senha": "senha123"
        }

    @pytest.fixture
    def dados_entrega(self):
        return {
            "datahorainicio": datetime.now().isoformat(),
            "status": "em_transito",
            "id_empresa": 1
        }

    def test_criar_entrega(self, client, dados_empresa, dados_entrega):
        # Cria empresa primeiro
        empresa_response = client.post("/empresas/", json=dados_empresa)
        empresa_id = empresa_response.json()["id_empresa"]
        dados_entrega["id_empresa"] = empresa_id
        
        response = client.post("/entregas/", json=dados_entrega)
        assert response.status_code == 201
        data = response.json()
        assert data["status"] == dados_entrega["status"]
        assert data["id_entrega"] is not None

    def test_criar_entrega_empresa_nao_encontrada(self, client, dados_entrega):
        response = client.post("/entregas/", json=dados_entrega)
        assert response.status_code == 404
        assert "Empresa não encontrada" in response.json()["detail"]

    def test_listar_entregas(self, client, dados_empresa, dados_entrega):
        empresa_response = client.post("/empresas/", json=dados_empresa)
        empresa_id = empresa_response.json()["id_empresa"]
        dados_entrega["id_empresa"] = empresa_id
        
        client.post("/entregas/", json=dados_entrega)
        response = client.get("/entregas/")
        assert response.status_code == 200
        data = response.json()
        assert len(data["entregas"]) == 1

    def test_listar_entregas_vazio(self, client):
        response = client.get("/entregas/")
        assert response.status_code == 200
        data = response.json()
        assert data["entregas"] == []

    def test_editar_entrega(self, client, dados_empresa, dados_entrega):
        empresa_response = client.post("/empresas/", json=dados_empresa)
        empresa_id = empresa_response.json()["id_empresa"]
        dados_entrega["id_empresa"] = empresa_id
        
        create_response = client.post("/entregas/", json=dados_entrega)
        entrega_id = create_response.json()["id_entrega"]
        
        dados_patch = {"status": "entregue"}
        response = client.patch(f"/entregas/{entrega_id}", json=dados_patch)
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "entregue"

    def test_editar_entrega_nao_encontrada(self, client):
        response = client.patch("/entregas/999", json={"status": "entregue"})
        assert response.status_code == 404

    def test_deletar_entrega(self, client, dados_empresa, dados_entrega):
        empresa_response = client.post("/empresas/", json=dados_empresa)
        empresa_id = empresa_response.json()["id_empresa"]
        dados_entrega["id_empresa"] = empresa_id
        
        create_response = client.post("/entregas/", json=dados_entrega)
        entrega_id = create_response.json()["id_entrega"]
        
        response = client.delete(f"/entregas/{entrega_id}")
        assert response.status_code == 200
        assert "removida com sucesso" in response.json()["message"]


class TesteProdutoEndpoints:
    @pytest.fixture
    def dados_configuracao(self, client):
        """Cria consumidor, empresa e entrega para testes de produto"""
        dados_consumidor = {
            "nome": "João Silva",
            "email": "joao@example.com",
            "senha": "senha123",
            "contato": {
                "email": "joao@example.com",
                "telefone": "1199999999"
            }
        }
        dados_empresa = {
            "nome_empresa": "Tech Corp",
            "email": "tech@example.com",
            "cnpj": "12.345.678/0001-90",
            "telefone": "1133333333",
            "senha": "senha123"
        }
        dados_entrega = {
            "datahorainicio": datetime.now().isoformat(),
            "status": "em_transito",
        }
        
        consumidor_response = client.post("/consumidores/", json=dados_consumidor)
        empresa_response = client.post("/empresas/", json=dados_empresa)
        
        dados_entrega["id_empresa"] = empresa_response.json()["id_empresa"]
        entrega_response = client.post("/entregas/", json=dados_entrega)
        
        return {
            "id_consumidor": consumidor_response.json()["id_consumidor"],
            "id_empresa": empresa_response.json()["id_empresa"],
            "id_entrega": entrega_response.json()["id_entrega"]
        }

    @pytest.fixture
    def dados_produto(self, dados_configuracao):
        return {
            "peso": 5.5,
            "categoria": "eletrônicos",
            "nome_produto": "Laptop",
            "id_consumidor": dados_configuracao["id_consumidor"],
            "id_entrega": dados_configuracao["id_entrega"],
            "id_empresa": dados_configuracao["id_empresa"]
        }

    def test_criar_produto(self, client, dados_produto):
        response = client.post("/produtos/", json=dados_produto)
        assert response.status_code == 201
        data = response.json()
        assert data["nome_produto"] == dados_produto["nome_produto"]
        assert data["peso"] == dados_produto["peso"]
        assert data["id_produto"] is not None

    def test_criar_produto_consumidor_nao_encontrado(self, client, dados_produto):
        dados_produto["id_consumidor"] = 999
        response = client.post("/produtos/", json=dados_produto)
        assert response.status_code == 404
        assert "Consumidor não encontrado" in response.json()["detail"]

    def test_criar_produto_entrega_nao_encontrada(self, client, dados_produto):
        dados_produto["id_entrega"] = 999
        response = client.post("/produtos/", json=dados_produto)
        assert response.status_code == 404
        assert "Entrega não encontrada" in response.json()["detail"]

    def test_criar_produto_empresa_nao_encontrada(self, client, dados_produto):
        dados_produto["id_empresa"] = 999
        response = client.post("/produtos/", json=dados_produto)
        assert response.status_code == 404
        assert "Empresa não encontrada" in response.json()["detail"]

    def test_listar_produtos(self, client, dados_produto):
        client.post("/produtos/", json=dados_produto)
        response = client.get("/produtos/")
        assert response.status_code == 200
        data = response.json()
        assert len(data["Produtos"]) == 1
        assert data["Produtos"][0]["nome_produto"] == dados_produto["nome_produto"]

    def test_listar_produtos_vazio(self, client):
        response = client.get("/produtos/")
        assert response.status_code == 200
        data = response.json()
        assert data["Produtos"] == []

    def test_atualizar_produto(self, client, dados_produto):
        create_response = client.post("/produtos/", json=dados_produto)
        produto_id = create_response.json()["id_produto"]
        
        dados_atualizados = dados_produto.copy()
        dados_atualizados["nome_produto"] = "Laptop Gamer"
        dados_atualizados["peso"] = 2.5
        
        response = client.put(f"/produtos/{produto_id}", json=dados_atualizados)
        assert response.status_code == 200
        data = response.json()
        assert data["nome_produto"] == "Laptop Gamer"
        assert data["peso"] == 2.5

    def test_atualizar_produto_nao_encontrado(self, client, dados_produto):
        response = client.put("/produtos/999", json=dados_produto)
        assert response.status_code == 404

    def test_editar_produto(self, client, dados_produto):
        create_response = client.post("/produtos/", json=dados_produto)
        produto_id = create_response.json()["id_produto"]
        
        dados_patch = {"categoria": "informática"}
        response = client.patch(f"/produtos/{produto_id}", json=dados_patch)
        assert response.status_code == 200
        data = response.json()
        assert data["categoria"] == "informática"
        assert data["nome_produto"] == dados_produto["nome_produto"]

    def test_editar_produto_nao_encontrado(self, client):
        response = client.patch("/produtos/999", json={"categoria": "novo"})
        assert response.status_code == 404

    def test_deletar_produto(self, client, dados_produto):
        create_response = client.post("/produtos/", json=dados_produto)
        produto_id = create_response.json()["id_produto"]
        
        response = client.delete(f"/produtos/{produto_id}")
        assert response.status_code == 200
        assert "removido com sucesso" in response.json()["message"]
        
        # Verifica deleção
        get_response = client.get("/produtos/")
        assert len(get_response.json()["Produtos"]) == 0

    def test_deletar_produto_nao_encontrado(self, client):
        response = client.delete("/produtos/999")
        assert response.status_code == 404
