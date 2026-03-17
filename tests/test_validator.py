import os
import sys

sys.path.append(os.path.abspath("src"))

from src.validator.validator_engine import DataValidator


def test_validador_cpf_valido():
    validator = DataValidator()
    dados = {"cpf": "123.456.789-00"}
    result = validator.validate(dados)
    assert result["cpf_valido"] is True

    def test_validator_cpf_invalido():
        validator = DataValidator()
        dados = {"cpf": "111.111.111-11"}  # inválido
        result = validator.validate(dados)
        assert result["cpf_valido"] is False
