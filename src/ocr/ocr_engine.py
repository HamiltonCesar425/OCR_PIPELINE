import os

import pytesseract
from pdf2image import convert_from_path
from PIL import Image


class OCREngine:
    def __init__(
        self,
        tesseract_path="C:\\Program Files\\Tesseract-OCR\\tesseract.exe",
        poppler_path="C:\\Program Files\\poppler-25.11.0\\Library\\bin",
    ):
        pytesseract.pytesseract.tesseract_cmd = tesseract_path
        self.poppler_path = poppler_path

    def extract_text(self, file_path: str) -> str:
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"Arquivo não encontrado: {file_path}")

        # Se for PDF → converte cada página para imagem
        if file_path.lower().endswith(".pdf"):
            pages = convert_from_path(
                file_path, dpi=300, poppler_path=self.poppler_path
            )
            text = ""
            for page in pages:
                text += pytesseract.image_to_string(page, lang="por")
            return text

        # Se for imagem → OCR direto
        img = Image.open(file_path)
        return pytesseract.image_to_string(img, lang="por")
