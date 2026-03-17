import re
import unicodedata


class DocumentParser:
    def __init__(self):
        # Regex genérico para CPF (aceita com ou sem pontuação)
        self.regex_cpf = re.compile(r"\b\d{3}\.?\d{3}\.?\d{3}-?\d{2}\b")

    def normalize(self, text: str) -> str:
        """
        Normaliza texto para facilitar buscas:
        - remove acentuação
        - converte para ASCII
        - converte para minúsculas
        """
        text = unicodedata.normalize("NFKD", text)
        text = text.encode("ascii", "ignore").decode("ascii")
        return text.lower()

    def extract_cpf(self, text: str) -> str | None:
        """
        Extrai CPF e retorna no formato padronizado:
        000.000.000-00
        """
        match = self.regex_cpf.search(text)

        if match:
            cpf = match.group().replace(".", "").replace("-", "")
            return f"{cpf[:3]}.{cpf[3:6]}.{cpf[6:9]}-{cpf[9:]}"

        return None

    def extract_name(self, text: str) -> str | None:
        """
        Heurística simples para identificar nomes:
        - linha com 2+ palavras
        - sem números
        - ignora linhas com ':' (rótulos de campo)
        """

        lines = text.splitlines()

        for line in lines:
            clean = line.strip()

            if not clean:
                continue

            if ":" in clean:
                continue

            if any(c.isdigit() for c in clean):
                continue

            words = clean.split()

            if len(words) < 2:
                continue

            if all(w[0].isalpha() for w in words):
                return clean.title()

        return None

    def extract(self, text: str) -> dict:
        text = self.normalize(text)

        cpf = self.extract_cpf(text)
        nome = self.extract_name(text)

        # Sanitização final
        cpf = (cpf or "").strip()
        nome = (nome or " ").strip()

        if not nome:
            nome = " "

        return {"cpf": cpf, "nome": nome}
