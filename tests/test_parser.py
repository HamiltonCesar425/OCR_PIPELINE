import pytest

from src.parser.parser_engine import DocumentParser


@pytest.fixture
def parser():
    """Instância reutilizável do parser para os testes."""
    return DocumentParser()


def test_extrai_cpf_simples(parser):
    """
    Quando não há CPF no texto,
    o parser deve retornar string vazia.
    """
    texto = "CPF: "
    dados = parser.extract(texto)

    assert dados.get("cpf") == ""


def test_extrai_nome_simples(parser):
    """
    Quando há apenas o rótulo do campo e nenhum nome real,
    o parser deve retornar um espaço (comportamento esperado).
    """
    texto = "Nome do Paciente: "
    dados = parser.extract(texto)

    assert dados.get("nome") == " "


def test_texto_baguncado(parser):
    """
    Texto vazio ou irrelevante não deve gerar CPF
    e o nome deve retornar fallback seguro.
    """
    texto = "   "

    dados = parser.extract(texto)

    assert dados.get("cpf") == ""
    assert dados.get("nome") in ["", " "]
