# DevOps Tasks API (`devops-api`)

API REST desenvolvida em Python com **FastAPI** para gerenciamento de tarefas, integrada a um fluxo completo de versionamento com Git/GitHub, automação de testes, auditoria de dependências e entrega contínua via **GitHub Actions** e **GitHub Container Registry (GHCR)**.

---

## 1. Identificação do Projeto
* **Repositório:** `https://github.com/luizsoares-pixel/Devops-api`
* **Imagem Docker (GHCR):** `ghcr.io/luizsoares-pixel/devops-api:latest` e `ghcr.io/luizsoares-pixel/devops-api:<commit-sha>`
* **Autor / Apresentação:** `[Luiz Eduardo dos Santos Soares]` — `[22511331 / luiz.soares@sempreceub.com]`

---

## 2. Arquitetura e Estrutura do Projeto

* `app/main.py`: define as rotas HTTP da aplicação (`/health`, `GET /tasks`, `POST /tasks`, `PATCH /tasks/{task_id}/complete` e `DELETE /tasks/{task_id}`), validação de entrada, tratamento de erros e logs.
* `app/tasks_service.py`: contém a lógica de negócio de criação, listagem, conclusão e remoção de tarefas.
* `tests/test_api.py`: suíte com 5 testes automatizados usando `pytest` e `TestClient` (FastAPI/HTTPX), cobrindo saúde da API, criação (`201`), listagem, validação de título vazio (`400`) e exclusão de item inexistente (`404`).
* `.github/workflows/ci-cd.yml`: pipeline automatizado no GitHub Actions com os jobs `test-and-security` e `build-and-publish-image`.
* `Dockerfile`: define a imagem da aplicação para execução em contêiner.
* `docker-compose.yml`: orquestra a execução local/em contêiner da API e o mapeamento de portas/variáveis de ambiente.
* `.env.exemple`: modelo de variáveis de ambiente sem segredos reais hardcoded.

---

## 3. Como Executar Localmente e com Docker

### Pré-requisitos
* Python 3.11+ (ambiente testado localmente com Python 3.14 e no CI)
* Docker Desktop (com Docker Compose)

### Executando os testes automatizados localmente
```powershell
pytest -v