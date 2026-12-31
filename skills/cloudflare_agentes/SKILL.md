---
name: cloudflare_agentes
title: "Cloudflare Agentes — base 24/7 dos agentes do usuário (Worker + D1 interligados)"
description: "Base dos agentes do usuário na Cloudflare (decisão dele em 2026-12-26: Cloudflare só para agentes, tudo interligado, 24/7): Worker agentes-exemplo em https://seu-worker.workers.dev com registro de agentes e memória compartilhada no D1 'agentes', heartbeat a cada 15 min via cron trigger. 12 agentes registrados (base, engenharia, web-builder, motion-3d, sua-fabrica, seu-sistema-juridico, seu-servico-de-video, sua-plataforma, seu-jogo, series, seu-publicador, seu-auditor), cada um ligado à sua skill. Escrita exige header x-chave (segredo no Worker, cópia local 600 em ~/workspace/<seu-projeto>/, nunca no chat). Limite honesto: Workers free tem 10ms de CPU por pedido e 100 mil pedidos/dia — a Cloudflare é o sistema nervoso sempre ligado (registro, memória, cron, webhook, API leve); trabalho pesado (build, vídeo, render) continua no Muse/Vercel/Supabase."
category: "Work and knowledge"
include_in_prompt: true
---

# Cloudflare Agentes

Pedido do usuário (2026-12-26): "Deixa isso só para agentes criar várias
skills e deixar isso só para agentes. Funcional." Depois: "Todas as skills
de infraestrutura de desenvolvimento de sites tudo que estiver pesando aí tu
coloca para lá, entendeu? Deixa tudo interligado. vinte e quatro por sete."
E: "Elas têm que ficar cem por cento funcional hein."

## O que está no ar (provado em 2026-12-26)

- Conta Cloudflare do usuário, token no cofre seguro, conector
  `seu-conector-cloudflare` (doc em
  `~/workspace/<seu-projeto>/`).
- D1 `agentes` (id <uuid>), tabelas
  `agentes` e `memoria`, criadas via API com sucesso.
- Worker `agentes-exemplo` publicado com binding D1 e segredo CHAVE,
  rota pública ativa:
  https://seu-worker.workers.dev
- Cron trigger `*/15 * * * *`: heartbeat grava
  `memoria(base, ultimo_heartbeat)` a cada 15 min — prova de vida 24/7.
- 12 agentes registrados e conferidos por SELECT: base, engenharia,
  web-builder, motion-3d, sua-fabrica, seu-sistema-juridico, seu-servico-de-video, sua-plataforma,
  seu-jogo, series, seu-publicador, seu-auditor.

## Rotas

- `GET /` — status e lista de rotas.
- `GET /agentes` — lista os agentes registrados.
- `GET /memoria?agente=NOME` — memória de um agente.
- `POST /agentes` {nome, funcao} — registra/atualiza agente. Exige
  header `x-chave`.
- `POST /memoria` {agente, chave, valor} — grava memória. Exige
  header `x-chave`. Sem chave: 401.

## Comandos

```text
python3 ~/workspace/<seu-projeto>/ status
python3 ~/workspace/<seu-projeto>/ criar-base
```

`criar-base` é idempotente: reaproveita o D1, recria tabelas se faltarem
e republica o Worker com o código atual do helper.

## Regras

- Cloudflare é só para agentes (decisão do usuário). Site de cliente e
  projeto principal continuam onde estão (Vercel/Supabase).
- Nunca imprimir a chave dos agentes nem o token da Cloudflare.
- Agente novo: registrar no D1 com nome curto e função ligada à skill
  dele, e anotar aqui.
- Trabalho pesado não roda no Worker free (10ms de CPU). O Worker
  registra, lembra, agenda e recebe webhook; quem executa pesado é o
  Muse com as skills.
- Antes de dizer "funcional", provar: status da API, SELECT no D1 e
  GET no endereço público.

## Available connectors

- [Cloudflare](~/workspace/<seu-projeto>/)

## Agente vigia (gerado em 2026-12-26 a pedido do usuário)

- Checa a cada 15 min (mesmo cron do heartbeat): Web Builder, Seu Jogo,
  Sua Plataforma e Seu Publicador. Grava status e tempo em
  `memoria(vigia, ultima_checagem)`.
- `GET /vigia` mostra a última checagem. `GET /vigia/checar` força
  uma checagem, com trava de 60s entre checagens.
- Primeira checagem provada em 2026-12-26 18:17 America/Sao_Paulo:
  os 4 sites responderam 200 (Web Builder 620ms, Seu Jogo 630ms,
  Sua Plataforma 148ms, Seu Publicador 2459ms) e o resultado foi lido de volta
  em `/vigia`.
- **Correção do cron (2026-12-26 à noite):** a leitura das 18:58 achou a
  última checagem às 18:17 e nenhum heartbeat — o cron nunca disparou.
  Causa real: o `triggers.crons` no metadata do upload do Worker foi
  ignorado pela Cloudflare (`GET .../schedules` voltou `[]`); o handler
  `scheduled` e o código estavam certos. Correção: registrar o cron no
  endpoint próprio `PUT /accounts/{id}/workers/scripts/agentes-exemplo/schedules`
  com `[{"cron":"*/15 * * * *"}]` (200, schedule criado 2026-12-27T00:00:58Z).
  O helper `criar-base` passou a fazer esse PUT após o deploy, pra
  reconstrução não perder o cron de novo. Prova: no disparo seguinte
  (2026-12-26 19:15 America/Sao_Paulo) o D1 gravou sozinho
  `base.ultimo_heartbeat` 00:15:38Z e `vigia.ultima_checagem` 00:15:41Z.
  Lição: depois de deployar
  Worker com cron, conferir `GET .../schedules` — metadata não basta.
- Conserto automático ligado em 2026-12-26 a pedido do usuário: a cada
  30 min uma tarefa lê a última checagem do vigia; site fora do ar e
  confirmado gera redeploy na Vercel da última versão boa, com trava
  de 1 redeploy por site a cada 2h e aviso no chat. Tudo no ar =
  silêncio. Projetos Vercel não são ligados ao Git, por isso o
  redeploy é pela API do conector Vercel, não por deploy hook.
