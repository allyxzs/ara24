<div align="center">
  <img src="assets/ara24-logo.png" width="520" alt="ARA 24">
  <h1>ARA 24 · Social Operations Agent</h1>
  <p>Um núcleo modular para planejar, agendar e orquestrar conteúdo em múltiplas redes.</p>
  <img src="https://img.shields.io/badge/status-starter-orange?style=for-the-badge" alt="Starter">
  <img src="https://img.shields.io/badge/Python-3.12-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python 3.12">
  <img src="https://img.shields.io/badge/FastAPI-Core-009688?style=for-the-badge&logo=fastapi&logoColor=white" alt="FastAPI">
  <img src="https://img.shields.io/badge/Mode-Demo-6957D5?style=for-the-badge" alt="Demo mode">
</div>

<br>

<div align="center">
  <img src="assets/dashboard.png" width="900" alt="Prévia do painel ARA 24">
  <br><em>Painel inicial — agenda, canais e criação de conteúdo.</em>
</div>

## Visão geral

O ARA 24 organiza conteúdo em um **Core Agent** e conectores independentes para Instagram, X, WhatsApp e TikTok. O starter inclui API, dashboard, armazenamento, agendamento periódico e um modo demonstração seguro.

> **Estado atual:** a infraestrutura e o fluxo de demonstração estão implementados. Publicação real e atendimento por DM dependem de OAuth, permissões, análise dos aplicativos e adaptadores específicos ainda não configurados. No modo demo, nenhum conteúdo sai do sistema.

## Prévia animada

<div align="center"><img src="assets/ara24-demo.gif" width="850" alt="Demonstração animada do painel ARA 24"></div>

## O que já existe

- API FastAPI com health check, criação/listagem de posts e geração de rascunhos.
- Scheduler Celery com Redis e persistência SQLAlchemy/PostgreSQL.
- Conectores com contrato comum e implementação demo que nunca acessa redes sociais.
- Dashboard responsivo para agendar conteúdo e visualizar status.
- Fuso horário explícito, estados de envio e tratamento de conector indisponível.
- Docker Compose para API, worker, beat, PostgreSQL e Redis.

## Stack proposta

| Camada | Tecnologia | Responsabilidade |
|---|---|---|
| Core/API | Python 3.12 + FastAPI + Pydantic | Contratos, validação, autenticação e serviços |
| Persistência | PostgreSQL + SQLAlchemy | Workspaces, posts, aprovações e auditoria |
| Filas | Redis + Celery | Agendamento, retentativas e execução assíncrona |
| Conteúdo IA | Provider adapter isolado | Rascunhos sujeitos a revisão humana |
| Interface | HTML/CSS/JS inicial | Painel operacional responsivo |
| Execução | Docker Compose | Ambiente local replicável |

## Arquitetura

```mermaid
flowchart LR
  UI[Dashboard] --> API[FastAPI Core]
  API --> DB[(PostgreSQL)]
  API --> Q[Redis Queue]
  Q --> W[Celery Workers]
  W --> G[Policy and Review Gate]
  G --> C[Independent Connectors]
  C --> P[Social Platforms]
```

Cada canal implementa uma interface própria para publicação, ingestão de webhooks, status e limites. O Core não deve conter detalhes de OAuth ou payloads específicos das plataformas.

## Início local

```bash
cp .env.example .env
docker compose up --build
```

Abra `http://localhost:8000` para o painel e `http://localhost:8000/docs` para a API OpenAPI. O arquivo `.env` inicia com `DEMO_MODE=true`; agendamentos terminam como simulados.

## Endpoints disponíveis

| Método | Rota | Uso |
|---|---|---|
| `GET` | `/api/health` | Saúde da API e modo atual |
| `GET` | `/api/posts` | Listar agendamentos |
| `POST` | `/api/posts` | Criar agendamento com data ISO e fuso |
| `POST` | `/api/drafts` | Criar rascunho revisável |

## APIs de cada plataforma

O mapa de APIs, escopos e opções de integração está em [`docs/PLATFORM_APIS.md`](docs/PLATFORM_APIS.md). Use APIs oficiais ou provedores autorizados. A Evolution API é listada como não oficial e não é recomendada como atalho de produção.

## Estrutura

```text
ara24/
├── connectors/       # Interface comum e adaptadores por rede
├── services/         # Conteúdo, políticas e casos de uso
├── config.py         # Configuração tipada
├── db.py             # Sessões e engine SQLAlchemy
├── main.py           # API HTTP e dashboard
├── models.py         # Modelos persistidos
├── schemas.py        # Contratos de entrada/saída
└── worker.py         # Worker e despacho de tarefas
assets/               # Logo, preview e GIF de demonstração
docs/                 # Arquitetura, APIs e roadmap
static/               # Dashboard web
```

## Segurança e operação

- Mantenha tokens em secret manager; nunca os inclua em commits ou logs.
- Ative autenticação forte, isolamento por workspace e criptografia antes de produção.
- Exija aprovação humana para conteúdo gerado e para o primeiro envio de cada fluxo.
- Mensagens ativas de WhatsApp exigem opt-in e seguem regras de templates/janelas da plataforma.
- Não use scraping, automação de navegador ou API não oficial para contornar limites ou permissões.
- Configure rate limits, idempotência, opt-out, auditoria e handoff humano antes de respostas automáticas.

## Testes

```bash
python3 -m unittest discover -s tests -v
```

A suíte (`tests/test_limits.py`, somente biblioteca padrão, sem importar configurações nem segredos) confere: conector demo simulado que não contata nenhuma rede, modo demo como padrão, conectores de produção fechados até a configuração OAuth (`NotConfigured`), exigência de API key real em produção, agendamento obrigatoriamente com fuso horário, listagem limitada a 100 posts, tetos dos schemas e rascunhos sempre com revisão humana. CI: o workflow ainda precisa ser adicionado manualmente pela interface do GitHub.

## Roadmap

Veja [`docs/ROADMAP.md`](docs/ROADMAP.md) para o plano da fundação ao ambiente multi-tenant.

## Licença

MIT — consulte [`LICENSE`](LICENSE).
