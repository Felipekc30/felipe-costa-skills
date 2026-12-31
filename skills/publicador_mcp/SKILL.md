---
name: publicador_mcp
title: "PUBLICADOR MCP — publicação multiplataforma do Social Team"
description: "Servidor MCP nosso (stdio, 14 ferramentas, zero dependências) tipo WoopSocial: contas, mídia, posts multi-plataforma, agendamento, calendário e analytics em ~/workspace/<seu-projeto>/, com webapp próprio gratuito (skill publicador_webapp). FB/IG/Threads por despacho ao conector do Muse; YouTube/TikTok por OAuth gratuito no webapp (app Google/TikTok do usuário, tokens cifrados). Publicar só com approved:true."
category: "Work and knowledge"
include_in_prompt: true
---

# PUBLICADOR MCP — Muse Social Team

O funcionário **PUBLICADOR** (nº 6 do `muse_social_team`) como sistema: nossa
versão do hub de publicação. O WoopSocial pediu pagamento pra ligar
YouTube/TikTok (2026-12-21) e foi abandonado; a rota é o **PUBLICADOR Webapp**
próprio e gratuito (skill `publicador_webapp`, `webapp/server.js`). Servidor
MCP em `~/workspace/<seu-projeto>/` — Node ≥ 18, sem dependências, JSON-RPC
2.0 via stdio, padrão do Seu Sistema Jurídico MCP. Store local `data/store.json`
(fora do git), compartilhado entre MCP e webapp.

## Como conectar no Muse

```json
{
  "mcpServers": {
    "seu-publicador": {
      "command": "node",
      "args": ["~/<seu-caminho>/"],
      "env": { "TIKTOK_ACCESS_TOKEN": "<do-cofre-nunca-do-chat>" }
    }
  }
}
```

Credenciais só por ambiente/cofre: `YOUTUBE_ACCESS_TOKEN` ou
`YOUTUBE_CLIENT_ID`+`YOUTUBE_CLIENT_SECRET`+`YOUTUBE_REFRESH_TOKEN`;
`TIKTOK_ACCESS_TOKEN`. Nunca pedir nem aceitar credencial no chat.

## Ferramentas (14)

`health_get` · `accounts_list` · `accounts_connect_info` (o que falta p/
conectar cada plataforma e onde) · `media_register` (hash/tamanho/duração
ffprobe) · `media_list` · `posts_validate` · `posts_create`
(rascunho/agendado, texto por plataforma) · `posts_list` · `posts_get` ·
`posts_delete` (só rascunho/agendado) · `calendar_list` ·
`analytics_record` · `analytics_list` · **`posts_publish_approved`**.

## Regra de ouro (sensível)

`posts_publish_approved` só executa com **`approved: true` explícito do
o usuário** (cartão de aprovação); sem isso recusa antes de qualquer ação
(`APPROVAL_REQUIRED`). Nunca passar `approved: true` por conta própria:
mostrar destino/lote, esperar o sim/cartão, só então chamar. Autonomia por
frente e checklist do PORTEIRO valem antes — ver `muse_social_team` e
`narrated_short_video_production`.

## Rotas e limites honestos

- **Facebook/Instagram/Threads:** despacho. O MCP prepara o pacote e marca
  `pronto_para_conector`; quem publica é o conector já ligado ao Muse.
  Nunca dizer "publicado" pelo MCP — publicado só conferido no destino.
- **YouTube:** código real da API oficial (upload resumable), **multicanal**
  desde 2026-12-22: vários canais conectados no webapp (token único antigo
  migra p/ canal padrão), conectar adiciona sem apagar, `accounts_list`
  lista `canais` (id/nome/handle, sem token), target aceita `channel_id` e
  `posts_publish_approved` aceita `youtube_channel_id` (registrado no post).
  Canal não conectado = `CHANNEL_NOT_FOUND`, nunca publica no canal errado.
  Sem credencial: `AUTH_MISSING`. Cota ≈ 6 uploads/dia **compartilhada**
  entre os canais do mesmo projeto Google.
- **TikTok:** código real da Content Posting API. Sem credencial:
  `AUTH_MISSING`. **Sem auditoria do app pelo TikTok, post via API sai
  privado** — post público exige auditoria.
- **Hoje:** YouTube/TikTok conectam grátis no **PUBLICADOR Webapp** (OAuth com
  app gratuito do usuário no Google/TikTok; tokens cifrados, ver skill
  `publicador_webapp`). Sem conectar, `AUTH_MISSING` honesto.
- Rótulo de IA continua do usuário no app; exclusão de publicado é manual.
- Testes: `cd ~/workspace/<seu-projeto>/ && npm test` (45 testes em 2026-12-22,
  incl. `test/youtube-multicanal.test.js`; nenhum publica de verdade). Provado localmente ≠ provado na plataforma: só
  chamar de funcionando ponta a ponta após publicação real aprovada
  retornar link conferido.
