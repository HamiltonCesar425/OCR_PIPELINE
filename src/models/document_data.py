# document_data.py

from dataclasses import dataclass


@dataclass
class DocumentData:
    nome: str = ""
    cpf: str = ""


@dataclass
class ValidationResult:
    cpf_valido: bool
    nome_valido: bool


@dataclass
class PrivacyReport:
    cpf_detectado: bool
    email_detectado: bool
    telefone_detectado: bool
