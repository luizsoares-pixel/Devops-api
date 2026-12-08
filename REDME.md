# DevOps Tasks API (`devops-api`)

API REST desenvolvida em Python com **FastAPI** para gerenciamento de tarefas, criada como projeto prático da disciplina **Integração DevOps** com foco em automação (CI/CD), testes automatizados, conteinerização com Docker, boas práticas de DevSecOps e observabilidade.

## Integrantes da Dupla
* **Integrante 1:** `[Luiz Eduardo dos Santos Soares]` — `[22511331 / luiz.soares@sempreceub.com]`


## Visão Geral e Funcionalidades
A aplicação expõe endpoints REST para acompanhamento de saúde da API e gestão de tarefas em memória:
* `GET /health`: verifica se a aplicação está ativa (`UP`), retornando nome e versão do serviço.
* `GET /tasks`: lista todas as tarefas cadastradas.
* `POST /tasks`: cria uma nova tarefa (`title` obrigatório e `priority` com valores `low`, `medium` ou `high`; padrão `medium`).
* `PATCH /tasks/{task_id}/complete`: marca uma tarefa existente como concluída (`completed: true`).
* `DELETE /tasks/{task_id}`: remove uma tarefa existente (`204 No Content`).

## Tecnologias e Ferramentas
* **Linguagem e Framework:** Python (`3.12+` / ambiente local `3.14`), FastAPI, Pydantic, Uvicorn.
* **Testes Automatizados:** `pytest` e `httpx` (`TestClient`).
* **Versionamento e CI/CD:** Git, GitHub e GitHub Actions.
* **Artefato e Ambiente:** Docker, Docker Compose e GitHub Container Registry (`ghcr.io`).
* **Segurança e Observabilidade:** `pip-audit`, variáveis de ambiente (`.env` / `.env.example`), endpoint `/health` e logs estruturados via `logging`.

## Requisitos de Infraestrutura e Configuração
* **Execução local (sem Docker):** Python 3.12+ (ou compatível) e `pip`.
* **Execução conteinerizada:** Docker Engine e Docker Compose.
* **Variáveis de ambiente:** copiadas a partir de `.env.example` (não versionar segredos reais):
  * `APP_NAME` (padrão: `DevOps Tasks API`)
  * `APP_VERSION` (padrão: `1.0.0`)
  * `APP_PORT` (padrão: `8000`)
  * `LOG_LEVEL` (padrão: `INFO`)

## Como Executar e Testar a API

### 1. Executando localmente com Python
```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000