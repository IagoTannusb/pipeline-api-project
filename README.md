# 📊 Pipeline de Dados
> **Extração, Validação e Carga (ETL) para PostgreSQL, MySQL e Oracle.**

[![Python](https://img.shields.io/badge/python-3.12+-blue.svg)](https://www.python.org/)
[![SQLAlchemy](https://img.shields.io/badge/ORM-SQLAlchemy-red.svg)](https://www.sqlalchemy.org/)
[![Pydantic](https://img.shields.io/badge/Validation-Pydantic-orange.svg)](https://docs.pydantic.dev/)
[![Docker](https://img.shields.io/badge/Infrastructure-Docker-blue.svg)](https://www.docker.com/)

Este projeto implementa um pipeline de dados que extrai dados de mercado da **Binance API**, valida a integridade via **Pydantic** (garantindo precisão decimal financeira) e os carrega simultaneamente em três bancos de dados distintos. 

Inspirado pelo desafio técnico de [Raul Pontello](https://www.linkedin.com/posts/raulpontello_vejam-como-uma-simples-ideia-pode-virar-um-activity-7442555947786436609-2wP6).

---

## 🏗️ Arquitetura e Fluxo

1.  **Extração:** Coleta de candles (Candlesticks) via API REST da Binance.
2.  **Validação:** Contrato de dados com `Pydantic`, utilizando `Decimal` para evitar erros de arredondamento em preços.
3.  **Transformação:** Conversão de Timestamps Unix para objetos `datetime` e normalização para o modelo relacional.
4.  **Carga (Multi-DB):** Inserção paralela em **PostgreSQL**, **MySQL** e **Oracle Free**, utilizando `SQLAlchemy` para abstração de dialetos.

---

## 📂 Estrutura do Projeto

```text
├── src/
│   ├── main.py        # Orquestrador do pipeline (Ponto de entrada)
│   ├── controller.py  # Lógica de negócio (API e DB Ops)
│   ├── database.py    # Configuração de conexões e engines
│   ├── models.py      # Definição das tabelas (SQLAlchemy)
│   └── schema.py      # Contrato de validação (Pydantic)
├── docker-compose.yml # Infraestrutura local (Bancos de dados)
└── pyproject.toml     # Gerenciamento de dependências (uv)
```

---

## 🚀 Como Executar

### 1. Subir a Infraestrutura (Docker)
Este comando inicia os três bancos de dados simultaneamente:
```bash
docker compose up -d
```
> **Atenção:** O container do **Oracle** é mais pesado e pode levar até 5 minutos para ficar pronto para conexões no primeiro boot.

### 2. Configurar o Ambiente
Recomendamos o uso do `uv` para performance, mas o `pip` também funciona:
```bash
uv sync  # Instala dependências e cria o venv
# ou: pip install -r requirements.txt
```

### 3. Executar o Pipeline
```bash
uv run python -m src.main
```

---

## 🔍 Visualização dos Dados

Para conectar via **DBeaver** ou ferramenta similar (as credenciais devem ser configuradas no arquivo `.env`):

| Banco | Host | Porta | Usuário | Senha | Database/Service |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **PostgreSQL** | `localhost` | `5432` | `user` | `password` | `my_database` |
| **MySQL** | `localhost` | `3306` | `user` | `password` | `my_database` |
| **Oracle** | `localhost` | `1521` | `system` | `oracle_password` | `FREE` (Service Name) |

---

## ✅ Roadmap de Evolução

- [x] Extração de API pública (Binance).
- [x] Persistência em múltiplos formatos locais (.csv, .parquet).
- [x] Persistência Multi-DB (PostgreSQL, MySQL, Oracle).
- [x] Validação de tipos e precisão financeira (Pydantic).
- [ ] **Próximo Passo:** Migração para nuvem (AWS S3 Bucket).
- [ ] Criação de bancos na nuvem via AWS RDS.
- [ ] Infraestrutura como Código (IaC) com Terraform.
---