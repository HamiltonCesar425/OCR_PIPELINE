import sys
from pathlib import Path

from src.lgpd_guard.lgpd_guard import LGPDGuard
from src.ocr.ocr_engine import OCREngine
from src.parser.parser_engine import DocumentParser
from src.validator.validator_engine import DataValidator


def run_pipeline(file_path: str):

    if not Path(file_path).exists():
        raise FileNotFoundError(f"Arquivo não encontrado: {file_path}")

    ocr = OCREngine()
    parser = DocumentParser()
    validator = DataValidator()
    lgpd = LGPDGuard()

    texto = ocr.extract_text(file_path)

    dados = parser.extract(texto)
    validacao = validator.validate(dados)
    privacidade = lgpd.scan(texto)

    return {"dados_extraidos": dados, "validacao": validacao, "lgpd": privacidade}


if __name__ == "__main__":

    if len(sys.argv) < 2:
        print("Uso: python -m src.pipeline.run_pipeline <arquivo_pdf>")
        sys.exit(1)

    arquivo = sys.argv[1]

    resultado = run_pipeline(arquivo)

    print(resultado)
