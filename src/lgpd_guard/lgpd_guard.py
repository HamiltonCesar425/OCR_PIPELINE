import re


class LGPDGuard:

    def __init__(self):

        self.regex_cpf = re.compile(r"\b\d{3}\.?\d{3}\.?\d{3}-?\d{2}\b")

        self.regex_email = re.compile(r"\b[\w\.-]+@[\w\.-]+\.\w+\b")

        self.regex_telefone = re.compile(r"\(?\d{2}\)?\s?\d{4,5}-?\d{4}")

    def scan(self, text: str) -> dict:

        cpf = bool(self.regex_cpf.search(text))
        email = bool(self.regex_email.search(text))
        telefone = bool(self.regex_telefone.search(text))

        return {
            "cpf_detectado": cpf,
            "email_detectado": email,
            "telefone_detectado": telefone,
        }
