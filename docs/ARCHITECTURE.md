# Arquitetura do ARA 24

```mermaid
flowchart LR
  UI[Dashboard] --> API[FastAPI Core]
  API --> DB[(PostgreSQL)]
  API --> Q[Redis Queue]
  Q --> W[Celery Workers]
  W --> R[Policy and Review Gate]
  R --> IG[Instagram Connector]
  R --> X[X Connector]
  R --> WA[WhatsApp Connector]
  R --> TT[TikTok Connector]
  W --> L[Audit Logs]
```

## Componentes

- **Core API:** valida payloads, autentica chamadas, grava conteúdo e oferece rascunhos.
- **Scheduler/worker:** localiza tarefas vencidas, aplica retentativas e delega ao conector do canal.
- **Policy gate:** deve validar consentimento, janela de atendimento, limites, revisão humana e regras específicas antes de habilitar publicação real.
- **Conectores:** implementam a mesma interface e escondem OAuth, uploads, webhooks, limites e formatos do provedor.
- **LLM:** provider seam isolado; rascunhos nunca são publicados diretamente.
- **Audit trail:** manter autor, aprovação, conteúdo, identificador externo, tentativas e resultado sem guardar tokens ou dados sensíveis em logs.

## Ciclo de uma publicação

1. Usuário cria conteúdo e agenda com fuso explícito.
2. API persiste status `scheduled`; revisão e política de canal são aplicadas antes da janela.
3. Worker busca tarefas vencidas e executa o conector em chave idempotente.
4. Resultado é salvo como `sent`, `simulated`, `blocked` ou `failed`; webhooks reconciliam estados do provedor.

O MVP atual inclui API, armazenamento, dashboard, modo demonstração e um worker periódico. Conectores reais, autenticação OAuth, revisão humana persistida, webhooks e migrações são etapas posteriores.
