# src/validator/validator_engine.py

import re


class DataValidator:

    def validate_cpf(self, cpf: str) -> bool:
        """
        Validação estrutural de CPF.
        Aceita CPF com ou sem pontuação.
        """

        cpf = re.sub(r"\D", "", cpf)

        if len(cpf) != 11:
            return False

        if cpf == cpf[0] * 11:
            return False

        return True

    def validate_email(self, email: str) -> bool:
        pattern = r"^[\w\.-]+@[\w\.-]+\.\w+$"
        return bool(re.fullmatch(pattern, email))

    def validate_telefone(self, telefone: str) -> bool:
        pattern = r"^\(?\d{2}\)?\s?\d{4,5}-?\d{4}$"
        return bool(re.fullmatch(pattern, telefone))

    def validate_nome(self, nome: str) -> bool:
        return len(nome.strip()) >= 3

    def validate(self, data: dict) -> dict:
        """Valida todos os campos extraídos."""

        results = {}

        if "cpf" in data:
            results["cpf_valido"] = self.validate_cpf(data["cpf"])

        if "email" in data:
            results["email_valido"] = self.validate_email(data["email"])

        if "telefone" in data:
            results["telefone_valido"] = self.validate_telefone(data["telefone"])

        if "nome" in data:
            results["nome_valido"] = self.validate_nome(data["nome"])

        return results
