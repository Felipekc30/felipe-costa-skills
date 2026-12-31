---
name: publicador_webapp
title: "PUBLICADOR Webapp — nosso hub de publicação gratuito (tipo WoopSocial, custo R$ 0)"
description: "Webapp próprio do usuário em ~/workspace/<seu-projeto>/ (Node zero dependências): UI tipo app.woopsocial.com, API REST, upload de mídia, posts/agendamento com worker, calendário, analytics e OAuth gratuito de YouTube (Google) e TikTok com tokens cifrados. Nasceu porque o WoopSocial pediu pagamento p/ ligar as contas. FB/IG/Threads por despacho ao conector do Muse. Publicar só com confirmação explícita; vindo do chat, approved:true no PUBLICADOR MCP."
category: "Work and knowledge"
include_in_prompt: true
---

# PUBLICADOR Webapp — hub de publicação nosso, custo R$ 0

Versão nossa do WoopSocial (que pediu pagamento pra ligar YouTube/TikTok em
2026-12-21 — rota abandonada). Mesmo sistema do `publicador_mcp`: o MCP é a
porta do chat, o webapp é a porta visual. Código em
`~/workspace/<seu-projeto>/` (`webapp/server.js` + `webapp/index.html`,
reaproveita `lib/store.js`, `lib/platforms.js`, `lib/tools.js`,
`lib/oauth.js`). Node ≥ 18, **zero dependências**.

## Como rodar

```bash
cd ~/workspace/<seu-projeto>/
PUBLICADOR_ADMIN_PASSWORD='<senha-do-dono>' PUBLICADOR_SECRET='<segredo-longo>' \
  node webapp/server.js        # http://localhost:4173  (ou: npm run webapp)
```

- `PUBLICADOR_ADMIN_PASSWORD` — login do dono (cookie de sessão assinado, 7 dias).
  **Sem ela = modo local declarado**: só na própria máquina, nunca expor na
  internet sem senha.
- `PUBLICADOR_SECRET` — cifra os tokens OAuth (AES-256-GCM em
  `data/tokens.enc.json`) e assina a sessão. Sem ela, conectar conta é
  recusado: token nunca fica em arquivo puro.
- `PUBLICADOR_BASE_URL` — URL pública quando houver (define os redirect URIs).
- `PUBLICADOR_PORT` (padrão 4173), `PUBLICADOR_DATA_DIR` (padrão `data/`).
- Testes: `npm test` (45 testes em 2026-12-22, incl. multicanal YouTube; nenhum publica de verdade).

## Publicado (2026-12-22, com o sim do usuário)

**URL pública: https://seu-app.vercel.app** (projeto Vercel novo
`seu-publicador-usuario`, produção; nada existente foi tocado). Arquitetura com
persistência real, custo R$ 0:

- **Vercel** roda UI + API (`api/index.js` sincroniza estado a cada request).
- **Supabase principal** (`seu-projeto-supabase`): tabela `publicador_state`
  (store/tokens/config em jsonb) + bucket privado `seu-publicador-media`, RLS
  ligado com policy que só aceita o header `x-seu-publicador-key` cuja hash
  SHA-256 está na policy — anon/publishable sozinha lê `[]` (provado ao vivo).
  Chave bruta e `PUBLICADOR_SECRET` vivem só no ambiente da Vercel (sensitive).
- **Login obrigatório**: na primeira abertura o o usuário define a senha do dono
  (setup; guardada como hash scrypt no banco). Sem login, API responde 401.
- **Credenciais Google/TikTok**: ele cola na tela Connect Accounts → gravadas
  cifradas (AES-256-GCM) no banco; nunca no chat, nunca voltam pra tela.
- **Mídia**: upload do navegador direto ao Storage por URL assinada (não
  passa pela função), com barra de progresso; download só na hora de
  publicar (só a mídia do post). Limites grátis: Storage 1 GB no plano
  free do Supabase; função Vercel com maxDuration 60s.
- **Vídeo longo no YouTube (2026-12-22)**: só YouTube marcado + arquivo
  escolhido + "Criar e publicar agora" = envio em chunks de 8MB do
  navegador DIRETO pra sessão resumable do Google (servidor autenticado
  cria a sessão via `/api/youtube/direct/start` com confirm:true; token
  nunca vai pro navegador, só a URL da sessão daquele upload). Progresso
  visível, retomada do byte confirmado (308+Range), complete confirma no
  YouTube antes de marcar publicado. Sem Storage e sem função de 60s no
  caminho: 21min/centenas de MB cabem; o limite vira a rede do aparelho e
  a cota da API (~6 uploads/dia). Agendar/multi-plataforma segue o fluxo
  Storage. Provado com mocks/testes (34/34) e deploy ao vivo; vídeo real
  longo ainda não publicado por essa rota.
- **Redirect URI público do YouTube:**
  `https://seu-app.vercel.app/auth/youtube/callback`
  (adicionar no cliente OAuth "Seu Publicador web" do projeto Google
  `seu-publicador-usuario`, além do localhost já cadastrado). TikTok:
  `https://seu-app.vercel.app/auth/tiktok/callback`.
- **Worker de agendamento**: sem cron na versão publicada — agendado só
  publica quando alguém chama `/api/worker/tick` logado ou publica manual;
  não prometer automático no horário até ligar um cron.
- Provado ao vivo em 2026-12-22: UI/health 200 (`cloud:true`,
  `setup_needed:true`), API sem login 401, login errado 401, persistência
  banco+Storage (gravar/ler/upload assinado/download, com limpeza) e RLS
  negando anon. NÃO provado: upload YouTube (só depois que ele colar as
  credenciais, adicionar o redirect e autorizar o canal).

## Telas (espírito do app.woopsocial.com, identidade nossa)

Posts (Create com upload + texto por plataforma / Scheduled / Sent) ·
Connect Accounts · Calendar · Media · Analytics · API & MCP · Team ·
Billing ("Custo: R$ 0"). API REST: `/api/health`, `/api/login`,
`/api/accounts`, `/api/media/upload`, `/api/posts` (+`/:id/publish`),
`/api/calendar`, `/api/analytics` (+`/fetch`), `/api/worker/tick`;
OAuth: `/auth/youtube`, `/auth/youtube/callback`, `/auth/tiktok`,
`/auth/tiktok/callback`.

## Conectar as contas — grátis, passo a passo

A tela **Connect Accounts** mostra o estado real e o passo a passo com o
redirect URI exato pra colar. Resumo:

**YouTube (Google, grátis):** projeto no Google Cloud → ativar YouTube Data
API v3 → tela de consentimento OAuth (Externo; usuário de teste = e-mail do
canal) → credencial OAuth "Aplicativo da Web" com redirect
`<base>/auth/youtube/callback` → `GOOGLE_CLIENT_ID`/`GOOGLE_CLIENT_SECRET`
no ambiente/cofre → botão Conectar (escopos `youtube.upload` +
`youtube.readonly`, refresh token guardado cifrado).

**TikTok (grátis):** app no TikTok for Developers → produtos Login Kit +
Content Posting API → redirect `<base>/auth/tiktok/callback`, escopos
`user.info.basic,video.upload,video.publish` →
`TIKTOK_CLIENT_KEY`/`TIKTOK_CLIENT_SECRET` no ambiente/cofre → botão
Conectar.

**Facebook/Instagram/Threads:** já conectados via Muse (despacho). O webapp
prepara o pacote `pronto_para_conector`; quem publica é o conector, após o
cartão. Nunca fingir OAuth próprio nem "publicado" sem conferir no destino.

Credencial **nunca** no chat, arquivo ou print — só ambiente/cofre. Se
aparecer, tratar como exposta e mandar trocar.

## Regras de publicação (sensível)

- Botão publicar exige confirmação explícita na tela (`confirm:true` na API);
  sem ela, recusa e nada muda.
- Agendamento só publica sozinho no horário se o o usuário marcou "autorizo
  publicar automaticamente" na criação; sem isso, o worker devolve pra
  rascunho aguardando confirmação.
- Vindo do chat: `posts_publish_approved` do PUBLICADOR MCP só com
  `approved:true` após o cartão — mesma regra, duas portas.
- Autonomia por frente e checklist do PORTEIRO valem antes
  (`muse_social_team`, `narrated_short_video_production`). Rótulo de IA é do
  o usuário no app.

## Limites honestos

- **TikTok sem auditoria do app:** post via API sai **privado** (ou
  rascunho). Público direto exige enviar o app p/ auditoria do TikTok.
- **YouTube:** cota padrão ≈ **6 uploads/dia** (1.600 unid./upload, 10.000/dia).
  App OAuth em **modo teste**: refresh token **expira em 7 dias** — reconectar
  ou publicar o app (Google pode pedir verificação p/ escopo sensível).
- Analytics via API só com conta conectada; sem ela, registro manual.
  Número nunca é inventado.
- Provado localmente (testes + HTTP 200) ≠ provado na plataforma: só chamar
  de funcionando ponta a ponta após publicação real aprovada retornar link
  conferido no destino.
- **Erro de publicação visível (2026-12-22, bug EP04):** o YouTube barrou o
  11º upload do dia e o aviso era um toast de 4,2s sem registro. Agora:
  post+mídia gravados ANTES de pedir a sessão em `/api/youtube/direct/start`
  (recusa vira post `falhou` com erro em Sent), banner fixo na UI até fechar,
  `uploadLimitExceeded`→"limite diário do canal, tenta amanhã" e
  `quotaExceeded`→"reseta 03:00 sua cidade", `console.error` no servidor.
  Testes 36/36; backup `seu-publicador-mcp-backup-antes-erro-visivel-2026-12-22`.

## Múltiplos canais YouTube (2026-12-22)

- O Seu Publicador guarda **vários canais YouTube** (tokens cifrados AES-256-GCM no
  estado `publicador_state`, formato `{canais:[...], padrao}`; o token único
  antigo migra sozinho na leitura e vira o canal 1/padrão — Seu Canal —
  sem perder a conexão).
- **Conectar de novo ADICIONA canal**, nunca apaga os existentes; reconectar
  o mesmo canal (mesmo `canal_id`) só atualiza o token dele. Se o Google
  autorizar mas não devolver qual canal é, nada é alterado (erro honesto).
- **Connect Accounts** lista os canais conectados (nome/handle, selo
  "padrão"), botão **"➕ Adicionar outro canal"** e desconectar por canal
  (desconectar um mantém os outros). Na tela do Google ele escolhe a outra
  conta/canal ("Usar outra conta" se abrir na já conectada); conta de outro
  e-mail precisa ser **usuário de teste** no projeto Google (app em teste).
- **Create**: com mais de um canal, seletor "Canal do YouTube (destino)";
  com um só, mostra o canal. Vale p/ upload direto em chunks, fluxo
  Storage/agendado e publicação manual — o post registra `channel_id`/
  `channel_nome` e aparece em Sent. Canal pedido e não conectado =
  `CHANNEL_NOT_FOUND`, nunca cai em silêncio no canal errado.
- API: `/api/accounts` traz `canais` no YouTube; `/api/youtube/direct/start`
  aceita `channel_id`; `/api/posts/:id/publish` aceita `youtube_channel_id`;
  `/api/accounts/youtube/disconnect` com `{channel_id}` remove só aquele;
  `/api/analytics/fetch` aceita `channel_id`.
- Limite honesto: a **cota da API é compartilhada** entre todos os canais do
  mesmo projeto Google (≈6 uploads/dia no total, não por canal); o limite
  diário de uploads de cada canal é separado. Refresh token em modo teste
  segue expirando em 7 dias por canal.
- Provado: testes 45/45 (migração, adicionar 2º sem apagar o 1º, reconectar,
  publicar/direto escolhendo canal com mock) + deploy produção
  `dpl_AbmA2sXCgSnvAUJaZj9XWUePGXmx` (READY), health 200, API sem login 401,
  UI 200 com seletor. NÃO provado: conectar o 2º canal de verdade (o usuário faz
  guiado) nem upload real no canal novo. Backup:
  `~/workspace/<seu-projeto>/`.
