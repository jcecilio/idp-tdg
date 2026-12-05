# Exercício 4.1 — API REST de uma aplicação de TODO list (POST, GET e PUT)

**Aluno:** Jonas Cecilio

API REST mínima, feita em [FastAPI](https://fastapi.tiangolo.com/), que serve de backend para uma lista de tarefas. As tarefas ficam guardadas **em memória**, num `dict` que zera quando o servidor reinicia.

## Contrato da API

URL base: `http://localhost:8000`

Recurso `tarefa`:

```json
{ "id": 1, "titulo": "estudar APIs", "concluida": false }
```

| Método | Rota            | Corpo de entrada                            | Resposta |
|--------|-----------------|---------------------------------------------|----------|
| GET    | `/health`       | —                                           | `200` `{"status":"ok"}` |
| POST   | `/tarefas`      | `{"titulo": "<str>"}`                       | `201` tarefa criada (`concluida: false`) |
| GET    | `/tarefas/{id}` | —                                           | `200` a tarefa · `404` se não existe |
| GET    | `/tarefas`      | —                                           | `200` lista de tarefas |
| PUT    | `/tarefas/{id}` | `{"titulo": "<str>", "concluida": <bool>}`  | `200` tarefa atualizada · `404` se não existe |

Regras:

- O `id` é incrementado automaticamente, começando em `1`.
- O POST sempre cria a tarefa com `concluida: false`.
- O PUT substitui `titulo` e `concluida` e devolve a tarefa atualizada. O `id` não muda.
- Uma entrada inválida (por exemplo, sem `titulo` ou com `concluida` que não seja booleano) recebe `422`, porque o Pydantic valida o corpo antes de a função rodar.

## Estrutura

```
exercicio-4.1/
├── app/
│   ├── __init__.py
│   └── main.py            # a API
├── requirements.txt       # fastapi, uvicorn
├── README.md
└── .autograde-exercise    # 4.1
```

## Como rodar

Dentro de `exercicio-4.1/`:

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/uvicorn app.main:app --port 8000
```

Deixe esse terminal aberto. A documentação interativa gerada pelo FastAPI fica em <http://localhost:8000/docs>.

## Como testar à mão

Em outro terminal:

```bash
curl -s localhost:8000/health
curl -s -X POST localhost:8000/tarefas \
  -H "Content-Type: application/json" -d '{"titulo":"estudar APIs"}'
curl -s localhost:8000/tarefas/1
curl -s -X PUT localhost:8000/tarefas/1 \
  -H "Content-Type: application/json" -d '{"titulo":"estudar APIs REST","concluida":true}'
curl -s localhost:8000/tarefas
curl -s -i localhost:8000/tarefas/99      # 404
```

## Como validar

1. **Reinicie a API** (Ctrl-C e suba de novo) para o store voltar vazio. Assim o POST de avaliação cria a tarefa de `id=1`.
2. Em outro terminal, dentro de `exercicio-4.1/`, rode:

```bash
autograde validar 4.1
```

## Histórico de desenvolvimento

1. Estrutura e esqueleto da API (`/health` e `POST /tarefas`).
2. `GET /tarefas/{id}` (com 404) e `GET /tarefas`.
3. `PUT /tarefas/{id}` (com 404).
4. README.
