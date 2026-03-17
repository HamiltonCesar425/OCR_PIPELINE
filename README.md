# OCR_PIPELINE

Pipeline modular em Python para **extração, análise e validação de dados a partir de documentos**, com foco em **processamento OCR, parsing estruturado, validação de dados e verificação de conformidade com LGPD**.

O projeto foi desenvolvido seguindo boas práticas de engenharia de software, incluindo **arquitetura modular, testes automatizados, cobertura de código e separação clara de responsabilidades**.

---

---

## Objetivo do Projeto

Construir uma **pipeline de processamento documental** capaz de:

1. Extrair texto de documentos via OCR  
2. Identificar e estruturar dados relevantes  
3. Validar informações extraídas  
4. Detectar dados sensíveis conforme requisitos de privacidade (LGPD)  
5. Executar o fluxo completo de forma automatizada  

---

---

## Arquitetura da Pipeline

---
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

---

## Gerenciamento de Dependências

O projeto utiliza o arquivo `requirements.txt` para controle de dependências Python.

**Instale todas as bibliotecas necessárias com:**

`pip install -r requirements.txt`

---

---

## Estrutura do Projeto

---
OCR_PIPELINE
│
├── src
│ │
│ ├── lgpd_guard
│ │ └── lgpd_guard.py
│ │
│ ├── models
│ │ └── document_data.py
│ │
│ ├── ocr
│ │ └── ocr_engine.py
│ │
│ ├── parser
│ │ └── parser_engine.py
│ │
│ ├── validator
│ │ └── validator_engine.py
│ │
│ └── pipeline
│ └── run_pipeline.py
│
├── tests
│ ├── test_lgpd_guard.py
│ ├── test_ocr.py
│ ├── test_parser.py
│ ├── test_pipeline_integration.py
│ └── test_validator.py
│
├── pytest.ini
├── requirements.txt
└── README.md

---

---

## Modelos de Dados

Para evitar inconsistências entre módulos, a pipeline utiliza **modelos de dados tipados** com `dataclass`.

Arquivo:

src/models/document_data.py

Modelos definidos:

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

PrivacyReport
├── cpf_detectado
├── email_detectado
└── telefone_detectado

---

## Execução da Pipeline

---
A execução ocorre através do módulo:

src/pipeline/run_pipeline.py

Executar a partir da raiz do projeto:

---
python -m src.pipeline.run_pipeline <arquivo_pdf>

---
Exemplo:

python -m src.pipeline.run_pipeline data/sample.pdf

---

Se o arquivo não existir, a pipeline retorna erro:

FileNotFoundError

---

---

## Testes Automatizados

---
O projeto utiliza **pytest** para testes unitários e de integração.

---
Executar todos os testes:

pytest -v

---

Resultado esperado:

10 passed

---

---

## Cobertura de Testes

---
O projeto utiliza **pytest-cov** para análise de cobertura.

Executar:

---
pytest --cov=src --cov-report=term-missing

---

Resultado esperado:

Cobertura atual aproximada:

~74%

---

Os testes cobrem:

- OCR Engine
- Parser
- Validator
- LGPD Guard
- Pipeline de integração

---

---

## Principais Tecnologias

- Python 3.10+
- pytest
- pytest-cov
- dataclasses
- regex
- arquitetura modular

---

---

## Boas Práticas Aplicadas

---

- Arquitetura modular
- Separação de responsabilidades
- Testes unitários
- Testes de integração
- Tipagem de dados com dataclasses
- Pipeline executável via módulo Python
- Estrutura organizada para expansão futura

---

---

## Possíveis Evoluções do Projeto

---
Melhorias planejadas para evolução da pipeline:

- integração com OCR real (Tesseract ou PaddleOCR)
- suporte a múltiplos tipos de documentos
- classificação automática de documentos
- mascaramento automático de dados sensíveis
- logging estruturado
- integração com APIs
- deploy como serviço

---

## Status do Projeto

---
Projeto funcional com:

- pipeline executável
- testes automatizados
- cobertura de código
- arquitetura extensível

Pronto para evoluir para **processamento documental em escala ou integração com sistemas de IA**.
