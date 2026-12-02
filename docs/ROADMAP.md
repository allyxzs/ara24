# Roadmap

## Fase 0 — Fundação (entregue neste starter)
- FastAPI, dashboard inicial e contratos de dados.
- PostgreSQL, Redis, Celery worker e scheduler no Compose.
- Modo demo que nunca contata plataformas.
- Separação de conectores e documentação de APIs.

## Fase 1 — MVP de publicação
- OAuth seguro por workspace e armazenamento de segredo com KMS.
- Publicação Instagram profissional + X, com status e retentativas idempotentes.
- Upload seguro de mídia, validação de formatos e tela de revisão humana.
- Webhooks e trilha de auditoria.

## Fase 2 — Atendimento
- WhatsApp Cloud API com templates, opt-in, webhooks e janela de atendimento.
- Respostas a comentários/DMs conforme permissões e janelas da Meta.
- Inbox com handoff humano, regras de contenção e bloqueio de respostas automáticas de alto risco.

## Fase 3 — Vídeo e IA
- TikTok Content Posting API com consentimento explícito, status de upload e fluxo de publicação aprovado.
- Geração de variações de legenda, checagem de marca e aprovação.
- Medição de desempenho sem contornar limites da plataforma.

## Fase 4 — Escala
- Multi-tenant com isolamento, RBAC, quotas e billing.
- Filas particionadas por canal, controle de taxa e circuit breaker.
- Observabilidade (OpenTelemetry, métricas e alertas), backups e recuperação.
- Deploy multi-região conforme requisitos de residência e latência.
