from pathlib import Path

from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas

output_path = Path("data/samples/sample_document.pdf")
output_path.parent.mkdir(parents=True, exist_ok=True)

c = canvas.Canvas(str(output_path), pagesize=letter)

text = c.beginText(50, 700)
text.setFont("Helvetica", 12)

lines = [
    "DOCUMENTO DE EXEMPLO - OCR PIPELINE",
    "",
    "Nome: João da Silva",
    "CPF: 000.000.000-00",
    "Data de Nascimento: 01/01/1990",
    "",
    "Endereço:",
    "Rua Exemplo, 123",
    "Cidade: São Paulo",
    "CEP: 00000-000",
    "",
    "Este documento contém dados fictícios",
    "utilizados apenas para demonstração",
    "de pipeline OCR e processamento de texto.",
]

for line in lines:
    text.textLine(line)

c.drawText(text)
c.save()

print("PDF de exemplo criado em:", output_path)
