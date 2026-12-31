---
name: cloudflare_worker_deploy
title: "Cloudflare Worker Deploy — publicar agente/API leve no Workers free"
description: "Publicar e atualizar Workers dos agentes do usuário na Cloudflare via API com o token do cofre seguro (conector seu-conector-cloudflare): upload multipart com metadata (main_module, compatibility_date, bindings D1/secret_text, triggers crons), rota pública workers.dev no subdomínio seu-subdominio. Provado em 2026-12-26 com o Worker agentes-exemplo (deploy HTTP 200, rota pública ativa, cron de 15 min). Limites do free: 100 mil pedidos/dia, 10ms de CPU por pedido, sem cobrança ao estourar (para até virar o dia UTC). Nunca colocar segredo no código nem no chat: secret_text binding e cópia local 600."
category: "Work and knowledge"
include_in_prompt: true
---

# Cloudflare Worker Deploy

## Rota provada (2026-12-26)

Helper: `~/workspace/<seu-projeto>/`
(comando `criar-base` republica o Worker `agentes-exemplo`).

- `PUT /accounts/{id}/workers/scripts/{nome}` multipart: parte
  `metadata` JSON + parte `worker.js`
  (`application/javascript+module`).
- Metadata: `main_module`, `compatibility_date`, `bindings`
  (`d1`, `secret_text`) e `triggers.crons`.
- Subdomínio da conta: `seu-subdominio` (criado via
  `PUT /accounts/{id}/workers/subdomain`).
- Rota pública por script:
  `POST /accounts/{id}/workers/scripts/{nome}/subdomain`
  {"enabled": true} → https://{nome}seu-worker.workers.dev

## Regras

- Um Worker por agente quando ele precisar de API própria; a base
  comum é o `agentes-exemplo` (skill `cloudflare_agentes`).
- Segredo só em `secret_text` binding. Nunca no código, no chat ou
  em arquivo comum; cópia local com permissão 600 quando o helper
  precisa chamar a rota protegida.
- Cron trigger para tarefa 24/7 leve (heartbeat, checagem, fila).
  Nada pesado: 10ms de CPU por invocação no free.
- Deploy só é "funcional" depois de GET no endereço público
  respondendo o JSON esperado.

## Available connectors

- [Cloudflare](~/workspace/<seu-projeto>/)
