# teste-criacao-ai

API base construída com **FastAPI** (versão síncrona).

## Estrutura do Projeto

```
teste-criacao-ai/
├── pyproject.toml
├── README.md
└── src/
    ├── requirements.txt
    ├── sync_api/
    │   ├── __init__.py
    │   ├── main.py
    │   └── routers/
    │       ├── __init__.py
    │       ├── health_checks.py
    │       ├── items.py
    │       └── perf.py
    └── testes/
        ├── __init__.py
        └── test_routers.py
```

## Requisitos

- Python 3.10+

## Instalação

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r src/requirements.txt
```

## Como Rodar

```bash
uvicorn src.sync_api.main:app --reload --port 8000
```

A documentação interativa estará disponível em:
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## Como Testar

```bash
pytest
```

## Endpoints

| Método | Rota | Descrição |
|--------|------|-----------|
| GET | `/` | Mensagem de boas-vindas |
| GET | `/health` | Status da API (`{"status": "ok", "mode": "sync"}`) |
| GET | `/items/` | Lista todos os itens |
| POST | `/items/` | Cria um novo item (`{"name": str, "description": str}`) |
| GET | `/items/{id}` | Busca item por ID |
| DELETE | `/items/{id}` | Remove item por ID |
| GET | `/slow?ms=N` | Dorme N milissegundos (sync: `time.sleep`) |

## Detalhes Técnicos

- **Armazenamento**: Itens em memória (dict global) — sem banco de dados
- **IDs**: Gerados com `uuid4().hex[:8]`
- **Framework**: FastAPI + Pydantic v2
- **Servidor**: Uvicorn
- **Testes**: pytest + httpx com ASGITransport
