# OCR_PIPELINE

Pipeline modular em Python para **extração, análise e validação de dados a partir de documentos**, com foco em **processamento OCR, parsing estruturado, validação de dados e verificação de conformidade com LGPD**.

O projeto foi desenvolvido seguindo boas práticas de engenharia de software, incluindo **arquitetura modular, testes automatizados, cobertura de código, linting e separação clara de responsabilidades**.

---

## Objetivo do Projeto

Construir uma **pipeline de processamento documental** capaz de:

1. Extrair texto de documentos via OCR
2. Identificar e estruturar dados relevantes
3. Validar informações extraídas
4. Detectar dados sensíveis conforme requisitos de privacidade (LGPD)
5. Executar o fluxo completo de forma automatizada

---

## Arquitetura da Pipeline

Fluxo de processamento:

Documento (PDF / Imagem)
        │
        ▼
    OCR Engine
        │
        ▼
Parser (extração de campos)
        │
        ▼
Validator (validação de dados)
        │
        ▼
LGPD Guard (detecção de dados sensíveis)
        │
        ▼
Resultado estruturado

---

## Estrutura do Projeto

OCR_PIPELINE
│
├── src
│   │
│   ├── lgpd_guard
│   │   └── lgpd_guard.py
│   │
│   ├── models
│   │   └── document_data.py
│   │
│   ├── ocr
│   │   └── ocr_engine.py
│   │
│   ├── parser
│   │   └── parser_engine.py
│   │
│   ├── validator
│   │   └── validator_engine.py
│   │
│   └── pipeline
│       └── run_pipeline.py
│
├── tests
│   ├── test_lgpd_guard.py
│   ├── test_ocr.py
│   ├── test_parser.py
│   ├── test_pipeline_integration.py
│   └── test_validator.py
│
├── scripts
│   └── generate_sample_pdf.py
│
├── data
│   ├── samples
│   │   └── sample_document.pdf
│   └── processed
│
├── pytest.ini
├── pyproject.toml
├── requirements.txt
├── .gitignore
└── README.md

---

## Gerenciamento de Dependências

O projeto utiliza o arquivo `requirements.txt` para controle de dependências Python.

Instalar dependências:

pip install -r requirements.txt

---

## Execução da Pipeline

A execução ocorre através do módulo:

src/pipeline/run_pipeline.py

Executar a partir da raiz do projeto:

python -m src.pipeline.run_pipeline <arquivo_pdf>

Exemplo:

python -m src.pipeline.run_pipeline data/samples/sample_document.pdf

Caso o arquivo não exista, a pipeline retorna:

FileNotFoundError

---

## Geração de Documento de Teste

Para permitir execução da pipeline sem dados reais, o projeto inclui um **gerador de documento sintético**.

Executar:

python scripts/generate_sample_pdf.py

Isso criará automaticamente:

data/samples/sample_document.pdf

O documento contém **dados fictícios utilizados apenas para testes da pipeline**.

---

## Testes Automatizados

O projeto utiliza **pytest** para testes unitários e de integração.

Executar todos os testes:

pytest -v

Resultado esperado:

10 passed

---

## Cobertura de Testes

A análise de cobertura utiliza **pytest-cov**.

Executar:

pytest --cov=src --cov-report=term-missing

Cobertura aproximada atual:

~74%

Os testes cobrem:

* OCR Engine
* Parser
* Validator
* LGPD Guard
* Pipeline completa (integração)

---

## Qualidade de Código

O projeto utiliza ferramentas modernas de linting e formatação.

Verificação de código:

ruff check .

Formatação automática:

black .

---

## Modelos de Dados

Para evitar inconsistências entre módulos, a pipeline utiliza **modelos tipados com dataclasses**.

Arquivo:

src/models/document_data.py

---

### DocumentData

Estrutura de dados extraídos do documento.

DocumentData
├── nome
└── cpf

---

### ValidationResult

Resultado da validação dos dados.

ValidationResult
├── cpf_valido
└── nome_valido

---

### PrivacyReport

Resultado da análise de dados sensíveis.

---

PrivacyReport
├── cpf_detectado
├── email_detectado
└── telefone_detectado

---

## Conformidade LGPD

O projeto inclui um módulo dedicado à **detecção de dados pessoais** em documentos.

Exemplos de dados identificados:

* CPF
* e-mail
* telefone

O objetivo é demonstrar **mecanismos automatizados de verificação de compliance**.

**Importante:**
Este repositório contém **apenas dados sintéticos para demonstração**.
Nenhum dado pessoal real está armazenado no projeto.

---

## Principais Tecnologias

* Python 3.10+
* pytest
* pytest-cov
* ruff
* black
* dataclasses
* regex
* arquitetura modular

---

## Boas Práticas Aplicadas

* Arquitetura modular
* Separação de responsabilidades
* Testes unitários
* Testes de integração
* Tipagem de dados com dataclasses
* Pipeline executável via módulo Python
* Linting e formatação automática
* Estrutura preparada para expansão futura

---

## Possíveis Evoluções do Projeto

Melhorias planejadas para evolução da pipeline:

* integração com OCR real (Tesseract ou PaddleOCR)
* suporte a múltiplos tipos de documentos
* classificação automática de documentos
* mascaramento automático de dados sensíveis
* logging estruturado
* integração com APIs
* deploy como serviço

---

## Status do Projeto

Projeto funcional com:

* pipeline executável
* testes automatizados
* cobertura de código
* validação de dados
* detecção de informações sensíveis
* arquitetura extensível

Pronto para evoluir para **processamento documental em escala ou integração com sistemas de IA**.
