# APIs e opções de integração

| Canal | Integração principal | O que cobre | Observações e alternativas |
|---|---|---|---|
| Instagram | [Instagram Graph API / Instagram Platform](https://developers.facebook.com/docs/instagram-platform/) | Publicação para contas profissionais, comentários, menções e mensagens conforme permissões. | Conta profissional e permissões/revisão do app são necessárias. Para operação terceirizada, considerar parceiro aprovado pela Meta; evitar automação por navegador/scraping. |
| X | [X API v2](https://docs.x.com/x-api/posts/manage-tweets/introduction) | Criar posts, threads, mídia e responder menções com OAuth e endpoints autorizados. | Acesso, preço e limites dependem do plano vigente. Provedores de gestão social podem ser alternativa operacional, não um bypass da API oficial. |
| WhatsApp | [WhatsApp Business Platform — Cloud API](https://developers.facebook.com/documentation/business-messaging/whatsapp/overview/) | Mensagens, templates, mídia e webhooks de entrada/entrega. | Ativo iniciado pela empresa exige consentimento e regras/templates aplicáveis. BSPs oficiais como Twilio podem simplificar provisionamento. Evolution API é não oficial; não é recomendada para produção ou para contornar políticas. |
| TikTok | [Content Posting API](https://developers.tiktok.com/products/content-posting-api/) | Direct Post ou upload para revisão/publicação pelo usuário, sujeito a escopos e aprovação do app. | Requer autorização explícita do criador, escopo `video.publish` e configuração de app; respeitar quotas e UX exigida. Share Kit é alternativa de compartilhamento assistido. |

## Regras de produto

- Nunca comprar listas nem iniciar disparos sem opt-in.
- Para WhatsApp, diferenciar mensagens dentro da janela de atendimento de mensagens iniciadas pela empresa, que usam templates aprovados quando exigido.
- O app deve respeitar janelas, scopes, rate limits, quotas, exclusões e consentimentos do provedor.
- Automatizar respostas com limites claros, detecção de opt-out e encaminhamento rápido para atendente.
- Este repositório documenta os pontos de integração; credenciais, revisão e implementação final dos adaptadores ainda precisam ser providenciadas.
