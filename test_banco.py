"""Testes do banco. O ":memory:" cria um banco temporário, que some no final."""

import pytest

from banco import Cadastro


def criar_exemplo() -> Cadastro:
    cadastro = Cadastro(":memory:")
    cadastro.adicionar("Ana Souza", 30, "Recife")
    cadastro.adicionar("Bruno", 20, "Recife")
    cadastro.adicionar("Érica", 40, "Brasília")
    return cadastro


def test_listar_da_mais_nova_para_a_mais_velha():
    nomes = [pessoa[1] for pessoa in criar_exemplo().listar()]
    assert nomes == ["Bruno", "Ana Souza", "Érica"]


def test_buscar_parte_do_nome_sem_diferenciar_maiusculas():
    cadastro = criar_exemplo()
    assert cadastro.buscar("SOUZA") == [(1, "Ana Souza", 30, "Recife")]
    assert cadastro.buscar("éri")[0][1] == "Érica"
    assert cadastro.buscar("Zeca") == []


def test_editar_muda_so_a_pessoa_escolhida():
    cadastro = criar_exemplo()
    cadastro.editar(2, "Bruno Lima", 21, "Natal")
    assert cadastro.pegar(2) == (2, "Bruno Lima", 21, "Natal")
    assert cadastro.pegar(1) == (1, "Ana Souza", 30, "Recife")


def test_apagar_remove_so_a_pessoa_escolhida():
    cadastro = criar_exemplo()
    cadastro.apagar(1)
    assert cadastro.pegar(1) is None
    assert len(cadastro.listar()) == 2


def test_resumo_por_cidade():
    assert criar_exemplo().resumo_por_cidade() == [("Recife", 2, 25.0), ("Brasília", 1, 40.0)]


@pytest.mark.parametrize("dados", [("", 20, "Recife"), ("Ana", -1, "Recife"), ("Ana", 20, "")])
def test_recusa_dados_invalidos(dados):
    cadastro = Cadastro(":memory:")
    with pytest.raises(ValueError):
        cadastro.adicionar(*dados)
    assert cadastro.listar() == []


def test_dados_continuam_depois_de_fechar(tmp_path):
    arquivo = str(tmp_path / "teste.db")
    cadastro = Cadastro(arquivo)
    cadastro.adicionar("Ana", 30, "Recife")
    cadastro.fechar()
    assert Cadastro(arquivo).listar() == [(1, "Ana", 30, "Recife")]


def test_exportar(tmp_path):
    arquivo = tmp_path / "pessoas.csv"
    assert criar_exemplo().exportar(str(arquivo)) == 3
    linhas = arquivo.read_text(encoding="utf-8-sig").splitlines()
    assert linhas[0] == "id,nome,idade,cidade"
    assert linhas[1] == "2,Bruno,20,Recife"
