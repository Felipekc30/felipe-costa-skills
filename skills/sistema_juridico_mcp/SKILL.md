---
name: sistema_juridico_mcp
title: "Seu Sistema Jurídico MCP — documentos, contrato, nota fiscal, cancelamento e LGPD dos pedidos do Web Builder"
description: "Sistema Seu Sistema Jurídico do Sua Agência Web: servidor MCP (stdio, 15 ferramentas) + painel admin + área do cliente sobre a Edge Function webbuilder-pedidos (rotas /seu-sistema-juridico-*). Consulta pedidos, documentos da compra, contrato, aceites, nota fiscal, reembolso, alertas de compliance e solicitações de dados; ações sensíveis só com approved:true. Limites honestos: não é advogado, modelos exigem revisão jurídica, NF depende de credencial/provedor."
category: "Work and knowledge"
include_in_prompt: true
---

# Seu Sistema Jurídico MCP — Sua Agência Web

Camada jurídica/administrativa dos pedidos do **Sua Agência Web**
(seu-dominio.com.br): documentos da compra, contrato e aceites,
nota fiscal, cancelamento/reembolso, alertas de compliance e solicitações
de dados do cliente (LGPD). Três portas para o mesmo backend
(Edge Function `webbuilder-pedidos`, rotas `/seu-sistema-juridico-*`):

1. **Servidor MCP** — `~/workspace/<seu-projeto>/`
   (Node ≥ 18, sem dependências, JSON-RPC 2.0 via stdio). Para o Muse/agentes
   consultarem e, com aprovação explícita, executarem ações sensíveis.
2. **Painel admin** (seu painel, mesmo login do usuário) — onde acontecem as
   **decisões humanas**: aprovar/recusar solicitação, resolver alerta,
   atualizar status da nota fiscal. Decisão não é exposta no MCP de propósito.
3. **Área do cliente** (código do pedido + e-mail) — o cliente vê os próprios
   documentos/contrato/nota e registra cancelamento e solicitação de dados.

## Limites honestos (obrigatório, sem exceção)

- **Não é advogado.** O Seu Sistema Jurídico organiza documentos e registros; não presta
  consultoria jurídica, não interpreta lei para o caso concreto e não substitui
  revisão profissional. Nunca apresentar documento gerado como "juridicamente
  garantido".
- **Modelos exigem revisão jurídica.** Contrato/termos gerados pelo sistema são
  modelos de trabalho até um advogado revisar. Se o o usuário perguntar se pode
  confiar 100%, a resposta honesta é: organizar sim, valer como instrumento
  definitivo só após revisão.
- **Nota fiscal depende de credencial/provedor.** Solicitar emissão
  (`request_invoice_issuance`) registra a solicitação no backend; emitir de
  verdade exige credencial/provedor de NF configurado. Sem isso, o status é
  "solicitada/pendente" — nunca dizer "nota emitida" sem o backend confirmar
  com número/chave.
- **Registrar não é aprovar.** Cancelamento e solicitação de dados registrados
  pelo cliente/MCP aguardam decisão humana do usuário no painel. Reembolso só
  existe quando o pagamento for de fato estornado — status no sistema não é
  dinheiro de volta.
- **Nada de dado inventado.** Se o backend não retornar um campo (contrato,
  aceite, nota...), a ferramenta devolve `null` + nota. Repassar isso como está;
  não preencher lacuna com suposição.
- **Segredo só em env.** JWT admin nunca vai para chat, print, arquivo ou
  argumento de ferramenta. Se aparecer, tratar como exposto e mandar trocar.

## Como usar o MCP

Configuração (cliente MCP genérico, formato `mcpServers`):

```json
{
  "mcpServers": {
    "seu-sistema-juridico": {
      "command": "node",
      "args": ["~/<seu-caminho>/"],
      "env": { "SISTEMA_JURIDICO_ADMIN_JWT": "<jwt-admin-fora-do-chat-e-fora-do-git>" }
    }
  }
}
```

- **Modo admin:** `SISTEMA_JURIDICO_ADMIN_JWT` no ambiente do servidor.
- **Modo cliente:** `SISTEMA_JURIDICO_CUSTOMER_CODE` + `SISTEMA_JURIDICO_CUSTOMER_EMAIL`
  (só os próprios dados; código/e-mail divergentes são recusados antes do backend).
- **Sem credencial:** toda ferramenta responde erro claro (`AUTH_MISSING`) e
  nenhum dado. Não tentar contornar pedindo o token no chat — o caminho é o
  ambiente/cofre do cliente MCP.
- Base padrão: `https://seu-projeto.supabase.co/functions/v1/webbuilder-pedidos`
  (sobrescrevível por `SISTEMA_JURIDICO_BASE_URL`, https obrigatório fora de localhost).
- Testes: `cd ~/workspace/<seu-projeto>/ && npm test`
  (backend falso local; não chama produção).

### As 15 ferramentas

Leitura: `get_customer_orders`, `get_order_details`, `get_purchase_documents`
(com `documento_id` baixa o PDF em base64 + sha256), `get_contract_status`,
`get_acceptance_history`, `get_invoice_status`, `get_refund_status`,
`get_compliance_alerts` (admin), `get_customer_data_request`,
`get_sistema_juridico_dashboard` (admin).

Escrita comum: `create_compliance_alert` (admin; severidade
`baixa`/`media`/`alta`/`critica`).

**Sensíveis — só com `approved: true` explícito do usuário, senão recusadas
antes de qualquer chamada ao backend:**

- `generate_purchase_document` (admin) — gerar contrato/termo/recibo do pedido.
- `request_invoice_issuance` (admin) — solicitar emissão da NF (não garante emissão).
- `register_cancellation_request` — registrar cancelamento do cliente
  (código+e-mail+motivo; registrar ≠ aprovar).
- `export_customer_documents` — exportar documentos/dados (cliente: só os próprios).

Regra de uso: **nunca** passar `approved: true` por conta própria. Primeiro
mostrar ao usuário o que será feito (pedido, tipo, consequência), esperar o sim
dele, e só então chamar com `approved: true`. Sem o sim, a ferramenta recusa —
e isso é o comportamento certo, não um bug para contornar.

## Painel e área do cliente (quando usar cada um)

- **Decidir** (aprovar/recusar solicitação de cancelamento ou de dados, resolver
  alerta, marcar status da nota): painel admin, pelo usuário. O MCP só consulta
  e registra; não decide.
- **Cliente pedindo documento/contrato/nota:** área do cliente com código+e-mail,
  ou consulta via MCP em modo cliente. Nunca mandar documento de um cliente para
  outro, nem expor dado de pedido sem conferir código+e-mail.
- **Solicitação LGPD nova** (acesso, correção, exclusão): entra pela área do
  cliente (`/seu-sistema-juridico-dados`); pelo MCP, só consultar com
  `get_customer_data_request` e levar a decisão ao usuário no painel.
- **Termos públicos:** rota pública do site (`/seu-sistema-juridico-termos`), fora do MCP.

## Contrato do backend (referência rápida)

Base: `https://seu-projeto.supabase.co/functions/v1/webbuilder-pedidos`

- Admin (`Authorization: Bearer <JWT admin>`): `POST /seu-sistema-juridico-dashboard {filtros}`,
  `/seu-sistema-juridico-pedido {id|codigo}`, `/seu-sistema-juridico-gerar-documento {id|codigo,tipo}`,
  `/seu-sistema-juridico-nota-solicitar {id|codigo,aprovado:true}`,
  `/seu-sistema-juridico-nota-status {id|codigo,status,motivo,external_id}`,
  `/seu-sistema-juridico-alerta {id|codigo,tipo,mensagem,severidade}`,
  `/seu-sistema-juridico-alerta-resolver {alerta_id}`,
  `/seu-sistema-juridico-solicitacao-decidir {solicitacao_id,status}`,
  `/seu-sistema-juridico-exportar {id|codigo}`, `/seu-sistema-juridico-documento {documento_id}` (PDF).
- Cliente (código+e-mail no corpo): `POST /seu-sistema-juridico-cliente {codigo,email}`,
  `/seu-sistema-juridico-cancelamento {codigo,email,motivo}`,
  `/seu-sistema-juridico-dados {codigo,email,tipo,mensagem}`,
  `/seu-sistema-juridico-documento {codigo,email,documento_id}`.
- Público: `POST /seu-sistema-juridico-termos {}`.

As rotas `nota-status`, `alerta-resolver` e `solicitacao-decidir` são do painel
(decisão humana) e **não** têm ferramenta MCP correspondente — de propósito.

## Estado e honestidade operacional

- Servidor MCP implementado e testado localmente (testes automatizados com
  backend falso). Isso prova o servidor; **não** prova as rotas `/seu-sistema-juridico-*`
  em produção — só chamar de funcionando de ponta a ponta depois de uma
  consulta real aprovada pelo usuário retornar dado real.
- Documento gerado ≠ documento juridicamente revisado; NF solicitada ≠ NF
  emitida; cancelamento registrado ≠ reembolso feito. Reportar sempre o
  estágio exato, com o status que o backend devolveu.

## Publicação e migração de domínio (decisão do usuário, 2026-12-21)

- Hoje o webapp Seu Sistema Jurídico vive dentro do seu-dominio.com.br
  (`/seu-sistema-juridico.html`), com botão ⚖️ Seu Sistema Jurídico MCP no seu painel (painel
  intocado além do botão).
- Em breve o o usuário comprará um domínio próprio para o Seu Sistema Jurídico MCP.
  Migração sem refazer: publicar os mesmos arquivos do webapp
  (seu-sistema-juridico.html/js/css) no domínio novo, apontar DNS, manter backend
  Supabase/Edge Function e banco como estão (URLs relativas no front,
  nada amarrado ao domínio atual), atualizar o botão do painel para o
  domínio novo e só então aposentar a página antiga.
- Arquitetura multiempresa (`sistema_juridico_companies` + `company_slug`) é
  desenho para prestar o serviço a terceiros no futuro; hoje há 1 empresa
  e isso não é serviço pronto nem oferecido.
