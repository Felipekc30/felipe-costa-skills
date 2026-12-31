---
name: youtube-upload
description: Envia, agenda e publica vídeos no YouTube (um ou vários canais) pela API oficial. Use sempre que o usuário pedir para postar, subir, agendar ou publicar um vídeo ou Short no YouTube.
compatibility: Python 3, acesso à internet. Instalada no Muse em 2026-12-24 a pedido do usuário (arquivo youtube-upload.skill enviado por ele).
---

# Enviar vídeos ao YouTube

## Estado no Muse do usuário (2026-12-24)

- Skill instalada em `~/workspace/<seu-projeto>/`, com
  ambiente próprio `.venv/` já com `google-api-python-client` e
  `google-auth-oauthlib` instalados e testados (`--verificar` roda).
- Pasta de credenciais `~/.youtube-upload/` criada com permissão 700.
  **Falta só o `client_secret.json`** e a autorização de cada canal.
- Correções feitas na instalação: o script cria a pasta sozinho, avisa
  claro quando falta a credencial (sem enviar nada), valida o nome do
  canal e ganhou `--verificar` (confere a configuração sem enviar).
- **O o usuário já tem o Seu Publicador configurado e provado** (projeto Google
  `seu-publicador-usuario`, YouTube Data API v3 ativa, consentimento e usuários
  de teste prontos; canais Seu Canal, Seu Canal de Curiosidades e Seu Canal de Vídeos).
  Esta skill é uma rota reserva/duplicada: mesma cota da API
  (≈6 uploads/dia no total do projeto) e, com o app em modo teste, o
  token de cada canal expira em 7 dias. Não trocar o Seu Publicador por ela
  sem o o usuário pedir.

## Preparação (só na primeira vez)

Reaproveitar o projeto Google `seu-publicador-usuario` que já existe — não
criar projeto novo nem reativar API:

1. Abrir https://console.cloud.google.com/apis/credentials e selecionar
   o projeto `seu-publicador-usuario`.
2. **Criar credenciais → ID do cliente OAuth → Tipo de aplicativo:
   App para computador** → nome `youtube-upload` → Criar → baixar o JSON.
   (É uma credencial nova, separada da "Seu Publicador web"; não apagar nem
   mexer na do Seu Publicador.)
3. Salvar o JSON como `~/.youtube-upload/client_secret.json` (600).
   Nunca mostrar, colar no chat nem fotografar o conteúdo dele ou dos
   tokens; se o o usuário enviar o arquivo, instalar e apagar a cópia
   enviada.
4. Bibliotecas: já instaladas no `.venv/` desta skill.

## Verificar (não envia nada)

    ~/workspace/<seu-projeto>/ ~/workspace/<seu-projeto>/ --verificar

## Enviar

    ~/workspace/<seu-projeto>/ ~/workspace/<seu-projeto>/ video.mp4 --canal ncat --titulo "..." --descricao "..." --tags "a,b"

- Canais do usuário: `--canal ncat` (Seu Canal), `--canal word-universy`
  (Seu Canal de Curiosidades), `--canal tubegenfc` (Seu Canal de Vídeos). Cada canal novo abre
  o navegador para autorizar; escolher a conta/canal certo na tela do
  Google. Conta de outro e-mail precisa ser usuário de teste no projeto.
- Padrão: privado. Use `--privacidade public` ou `unlisted` só se o usuário pedir.
- Agendar: `--agendar 2027-01-05T18:00:00-05:00`
- Miniatura: `--miniatura capa.jpg`
- Conteúdo infantil: `--infantil`. Imagens ou voz realistas feitas por IA: `--sintetico`.

## Antes de enviar

Mostre título, descrição, canal e privacidade e peça confirmação.
Autonomia por série e limites de upload do dia valem como no Seu Publicador
(ver `publicador_webapp` e `narrated_short_video_production`); rótulo de
IA no app é do usuário.
