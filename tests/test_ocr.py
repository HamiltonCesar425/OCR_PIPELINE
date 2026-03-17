import os
import sys

sys.path.append(os.path.abspath("src"))

from unittest.mock import patch

from src.ocr.ocr_engine import OCREngine


def test_ocr_retorna_texto_mockado():
    ocr_engine = OCREngine()

    with patch.object(
        ocr_engine, "extract_text", return_value="mock text"
    ) as mock_method:
        texto = ocr_engine.extract_text("arquivo.pdf")
        assert texto == "mock text"
        mock_method.assert_called_once()
