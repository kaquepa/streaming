# 🚀 CI/CD Data Pipeline — Streaming & ETL

Pipeline automatizado de Engenharia de Dados construído com **Python**, **PostgreSQL** e **GitHub Actions**, seguindo boas práticas de integração e entrega contínua (CI/CD).

## 🏗️ Arquitetura do Pipeline

```text
[Pull Request / Push]
        │
        ▼
┌─────────────────────────────┐
│ 1. Qualidade & Testes (CI)  │ ──▶ Ruff (Linter) + Pytest (Testes Unitários)
└──────────────┬──────────────┘
               ▼
┌─────────────────────────────┐
│ 2. Extração & Transformação │ ──▶ src/extract.py + src/transform.py ──▶ [Artifact CSV]
└──────────────┬──────────────┘
               │
       ┌───────┴───────┐
       ▼ (PR)          ▼ (Merge na main + Aprovação Manual)
┌─────────────┐ ┌─────────────────┐
│ 3A. Staging │ │ 3B. Production  │ ──▶ Carga Idempotente (UPSERT) no PostgreSQL
└─────────────┘ └─────────────────┘
```

## 📂 Estrutura do Projeto

- `src/extract.py`: Simulação e extração de dados de vendas.
- `src/transform.py`: Validação de regras de negócio e agregação de métricas por cidade.
- `src/load.py`: Carga assíncrona (`asyncpg`) no PostgreSQL com suporte a **UPSERT** (`ON CONFLICT DO UPDATE`).
- `tests/test_transform.py`: Testes automatizados com `pytest`.
- `.github/workflows/streaming-runner.yml`: Orquestração completa de CI/CD em runner `self-hosted`.
