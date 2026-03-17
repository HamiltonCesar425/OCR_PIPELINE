import pytest

from src.lgpd_guard.lgpd_guard import LGPDGuard


@pytest.fixture
def guard():
    """Instância reutilizável do LGPD Guard."""
    return LGPDGuard()


def test_detecta_cpf(guard):
    """
    Deve identificar CPF presente no texto.
    """
    texto = "Paciente: João Silva CPF: 123.456.789-00"

    resultado = guard.scan(texto)

    assert resultado["cpf_detectado"] is True


def test_detecta_email(guard):
    """
    Deve identificar e-mail presente no texto.
    """
    texto = "Contato: joao@email.com"

    resultado = guard.scan(texto)

    assert resultado["email_detectado"] is True


def test_detecta_telefone(guard):
    """
    Deve identificar telefone brasileiro.
    """
    texto = "Telefone: (11) 98888-7777"

    resultado = guard.scan(texto)

    assert resultado["telefone_detectado"] is True


def test_texto_sem_dados_sensiveis(guard):
    """
    Texto comum não deve gerar detecção de dados sensíveis.
    """
    texto = "Relatório médico sem dados pessoais."

    resultado = guard.scan(texto)

    assert resultado["cpf_detectado"] is False
    assert resultado["email_detectado"] is False
    assert resultado["telefone_detectado"] is False
