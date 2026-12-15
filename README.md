
@'
# DevOps Tasks API

API REST desenvolvida em Python com FastAPI para gerenciamento de tarefas. O projeto demonstra práticas de DevOps, incluindo versionamento com Git/GitHub, testes automatizados, auditoria de dependências, integração contínua e publicação de imagens Docker.

## 1. Identificação

- **Projeto:** DevOps Tasks API
- **Autor:** Luiz Eduardo dos Santos Soares
- **RA:** 22511331
- **Repositório:** https://github.com/luizsoares-pixel/Devops-api
- **Imagem Docker:** `ghcr.io/luizsoares-pixel/devops-api`
- **Registro:** GitHub Container Registry (GHCR)

## 2. Tecnologias utilizadas

- Python 3.12
- FastAPI
- Pytest
- HTTPX
- Docker
- Docker Compose
- Git e GitHub
- GitHub Actions
- pip-audit
- GitHub Container Registry

## 3. Estrutura do projeto

```text
Devops-api/
├── .github/
│   └── workflows/
│       └── ci-cd.yml
├── app/
│   ├── __init__.py
│   ├── main.py
│   └── tasks_service.py
├── tests/
│   ├── __init__.py
│   └── test_api.py
├── .env.exemple
├── .gitignore
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
└── README.md
```

## 4. Endpoints da API

| Método | Endpoint | Descrição |
|---|---|---|
| GET | `/health` | Verifica a saúde da aplicação |
| GET | `/tasks` | Lista as tarefas |
| POST | `/tasks` | Cria uma tarefa |
| PATCH | `/tasks/{task_id}/complete` | Marca uma tarefa como concluída |
| DELETE | `/tasks/{task_id}` | Remove uma tarefa |

A documentação interativa da API fica disponível em `/docs`.

**Observação:** os dados das tarefas são armazenados em memória. Eles não são persistidos após o encerramento ou reinício da aplicação.

## 5. Execução local

### Pré-requisitos

- Python instalado
- Git
- Docker Desktop com Docker Compose (para execução em contêiner)

### Instalação das dependências

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

### Executar os testes

```powershell
python -m pytest -v
```

### Executar a API

```powershell
python -m uvicorn app.main:app --host 0.0.0.0 --port 8000
```

Acessos:

- API: http://localhost:8000
- Documentação: http://localhost:8000/docs
- Saúde: http://localhost:8000/health

## 6. Testes automatizados

O projeto utiliza Pytest e TestClient para validar o funcionamento dos endpoints.

Os cinco testes implementados verificam:

1. Retorno correto do endpoint de saúde.
2. Criação de tarefa com resposta HTTP 201.
3. Listagem das tarefas criadas.
4. Rejeição de título vazio com resposta HTTP 400.
5. Exclusão de tarefa inexistente com resposta HTTP 404.

Execução:

```powershell
python -m pytest -v
```

**Resultado validado localmente:** 5 testes aprovados.

## 7. Integração contínua — GitHub Actions

O workflow está localizado em:

`.github/workflows/ci-cd.yml`

Ele é executado em:

- Push na branch `main`.
- Pull Requests direcionados à branch `main`.

O pipeline possui dois jobs:

### test-and-security

1. Obtém o código do repositório.
2. Configura o Python.
3. Instala as dependências.
4. Executa a auditoria de segurança com `pip-audit`.
5. Executa os testes automatizados com Pytest.
6. Gera e disponibiliza o relatório de testes como artefato.

### build-and-publish-image

Executado após a aprovação do job anterior e em atualizações na branch `main`.

1. Realiza a autenticação no GHCR.
2. Constrói a imagem Docker.
3. Publica a imagem com a tag `latest`.
4. Publica outra imagem identificada pelo SHA do commit.

A publicação utiliza o `GITHUB_TOKEN` disponibilizado pelo GitHub Actions.

## 8. Evidências do pipeline

- [Histórico de execuções do GitHub Actions](https://github.com/luizsoares-pixel/Devops-api/actions)
- [Execução com falha — auditoria de dependências](https://github.com/luizsoares-pixel/Devops-api/actions/runs/47967186770)
- [Execução bem-sucedida — publicação da imagem](https://github.com/luizsoares-pixel/Devops-api/actions/runs/47969419360)
- [Arquivo do workflow](https://github.com/luizsoares-pixel/Devops-api/blob/main/.github/workflows/ci-cd.yml)

A execução com falha identificou vulnerabilidades conhecidas em dependências. Após a atualização das versões, a auditoria e os testes foram executados com sucesso.

## 9. Segurança — DevSecOps

O projeto utiliza `pip-audit` para verificar vulnerabilidades conhecidas nas dependências Python.

Também são adotadas as seguintes práticas:

- Arquivos `.env` são ignorados pelo Git.
- Não são armazenados segredos reais no código.
- O workflow utiliza o `GITHUB_TOKEN` para autenticação no GHCR.
- As permissões do workflow são declaradas explicitamente.

Para executar a auditoria localmente:

```powershell
python -m pip_audit
```

## 10. Docker e publicação do artefato

O Dockerfile define a imagem da aplicação utilizando Python 3.12 slim.

A imagem utiliza um usuário não privilegiado para executar a aplicação.

O artefato publicado fica disponível no GitHub Container Registry:

https://github.com/users/luizsoares-pixel/packages

Tags utilizadas:

- `latest`: versão mais recente publicada.
- SHA do commit: identifica uma versão específica do código.

Exemplo:

```text
ghcr.io/luizsoares-pixel/devops-api:latest
ghcr.io/luizsoares-pixel/devops-api:<commit-sha>
```

## 11. Deploy local com Docker Compose

O arquivo `docker-compose.yml` configura:

- Imagem Docker da API.
- Porta de acesso.
- Variáveis de ambiente.
- Health check da aplicação.

Para construir e iniciar a aplicação:

```powershell
docker compose up -d --build
```

Para consultar os containers:

```powershell
docker compose ps
```

Para consultar os logs:

```powershell
docker compose logs --tail 50 api
```

Para verificar a saúde da aplicação:

```powershell
Invoke-RestMethod -Uri http://localhost:8000/health
```

## 12. Atualização e rollback

O Compose permite selecionar a tag da imagem por meio da variável `IMAGE_TAG`.

### Atualizar para a versão mais recente

```powershell
$env:IMAGE_TAG="latest"
docker compose pull
docker compose up -d --no-build
```

### Retornar para uma versão anterior

```powershell
$env:IMAGE_TAG="8fb1ac9122ee9df357bbba181a0fba82ceed4dd6"
docker compose pull
docker compose up -d --no-build
```

Para restaurar a versão mais recente:

```powershell
$env:IMAGE_TAG="latest"
docker compose pull
docker compose up -d --no-build
```

O rollback foi testado na porta 8000. A imagem anterior foi iniciada, a API respondeu ao endpoint `/health` e a imagem utilizada foi confirmada pelo comando `docker inspect`. Em seguida, a imagem `latest` foi restaurada.

## 13. Observabilidade

A aplicação disponibiliza o endpoint:

`GET /health`

Esse endpoint permite verificar se a API está respondendo.

Também são utilizados logs da aplicação e do servidor Uvicorn, que podem ser consultados pelo Docker Compose:

```powershell
docker compose logs -f api
```

O Docker Compose possui um health check que consulta o endpoint `/health` periodicamente.

## 14. Versionamento

O projeto utiliza Git e GitHub para controle de versão.

A branch principal utilizada é `main`, com commits descritivos para registrar as alterações.

Repositório:

https://github.com/luizsoares-pixel/Devops-api

## 15. Considerações finais

O projeto demonstra um fluxo de entrega de software com automação de testes, verificação de dependências, construção de imagem Docker, publicação de artefatos e execução em contêiner.

Também foi demonstrada a recuperação de uma versão anterior da aplicação por meio de uma imagem identificada pelo SHA do commit.

O objetivo é demonstrar como as práticas de DevOps contribuem para tornar o processo de desenvolvimento, validação e entrega de software mais automatizado, rastreável e reproduzível.
