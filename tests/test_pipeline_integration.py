from src.lgpd_guard.lgpd_guard import LGPDGuard
from src.ocr.ocr_engine import OCREngine
from src.parser.parser_engine import DocumentParser
from src.validator.validator_engine import DataValidator


def test_pipeline_fluxo_completo():

    _ = OCREngine()
    parser = DocumentParser()
    validator = DataValidator()
    lgpd = LGPDGuard()

    texto = """
    Nome: João Silva
    CPF: 123.456.789-00
    Email: joao@email.com
    """

    dados = parser.extract(texto)

    validacao = validator.validate(dados)

    privacidade = lgpd.scan(texto)

    assert dados["nome"] == "João Silva"
    assert dados["cpf"] != ""
    assert validacao["cpf_valido"] is True
    assert privacidade["cpf_detectado"] is True
    
