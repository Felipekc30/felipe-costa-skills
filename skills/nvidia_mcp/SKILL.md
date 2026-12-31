---
name: nvidia_mcp
title: "NVIDIA MCP — modelos grátis da NVIDIA (Cosmos vídeo/imagem, texto) via build.nvidia.com"
description: "MCP local que conecta na API trial gratuita da NVIDIA (build.nvidia.com/NIM) com a chave do usuário só no cofre seguro/ambiente NVIDIA_API_KEY: status/limites, listar modelos, gerar vídeo e imagem Cosmos3-Nano (até 720p 9:16, MP4/JPG salvos em ~/workspace/<seu-projeto>/) e texto via modelos de chat. Limites honestos: tier grátis é protótipo/teste, até ~40 req/min na maioria dos modelos, sem cobrança por token, NÃO ilimitado; termos do trial vedam produção/uso comercial sem licença NVIDIA AI Enterprise. Endpoint de vídeo anunciado grátis, mas fórum oficial relata HTTP 404 em muitas contas (playground funciona, API nem sempre) — nunca simular sucesso, devolver erro exato. Pesquisa e construção em 2026-12-24 a pedido do usuário."
category: "Work and knowledge"
include_in_prompt: true
---

# NVIDIA MCP

Pedido do usuário (2026-12-24): "A Nvidia libero varios modelos de IA gratis
vamos criar uma mcp que ser conecter a NVidia disponibilzer as criaçoes gratis".

## O que é grátis de verdade (fontes oficiais, 2026-12-24)

- **build.nvidia.com / NIM**: conta de desenvolvedor grátis, sem cartão.
  FAQ oficial: "All models on build.nvidia.com are free to prototype with",
  tier grátis por rate limit — **até 40 requisições/minuto na maioria dos
  modelos, sem cobrança por token**; limite pessoal aparece no topo do
  dashboard. Créditos antigos acabaram (substituídos por rate limit em
  set/2025). **Não é ilimitado.**
- **Uso comercial/publicação**: os termos do trial permitem teste/avaliação
  interna, **não produção**. Produção pede licença NVIDIA AI Enterprise
  (ou rodar o modelo com pesos abertos em GPU própria/alugada — Cosmos 3 é
  OpenMDW-1.1, uso comercial permitido dos pesos). Publicar vídeo gerado no
  trial nas séries = zona cinzenta dos termos; avisar o o usuário, não prometer.
- **Vídeo**: `cosmos3-nano` — gera imagem e vídeo de texto/imagem, até 720p
  incluindo **720_9_16** (vertical), MP4 em base64, marca SynthID. Endpoint
  oficial: `POST https://ai.api.nvidia.com/v1/cosmos/nvidia/cosmos3-nano`
  com `model_mode: text2video|image2video|text2image`, `num_frames`
  (121 ≈ 5s, 189 ≈ 7,9s a 24fps). **Ressalva grave**: relatos no fórum
  oficial da NVIDIA (nov–dez/2026) mostram **HTTP 404** nesse endpoint para
  muitas contas com chave válida — o playground no site gera, a API não
  responde. Pode ser provisionamento por conta. Só o teste com a chave dele
  diz se a conta dele está liberada.
- **Texto/visão**: 33 modelos listados ao vivo em 2026-12-24 via
  `GET integrate.api.nvidia.com/v1/models` (sem chave), incl.
  `nvidia/cosmos-reason2-8b` (raciocina sobre vídeo, não gera vídeo),
  Nemotron, Gemma, Kimi, MiniMax. Chat OpenAI-compatível em
  `https://integrate.api.nvidia.com/v1/chat/completions`.

## O MCP

Servidor: `mcp/nvidia_mcp.py` (stdio JSON-RPC 2.0, zero dependências,
padrão video_imovel_pro/seu-sistema-juridico). Chave **só** via ambiente
`NVIDIA_API_KEY` (cofre seguro injeta) — nunca no chat nem no código.
Saídas em `~/workspace/<seu-projeto>/` (ou `NVIDIA_MCP_OUT`).

Ferramentas: `nvidia_status`, `nvidia_listar_modelos` (filtro opcional),
`nvidia_gerar_video`, `nvidia_gerar_imagem`, `nvidia_gerar_texto`
(todas com `dry_run` para validar sem chamar).

Testado em 2026-12-24 sem chave: initialize/tools/list, status, dry-run de
vídeo (payload 720_9_16/121 frames), erro limpo sem chave, e listagem real
de modelos (33, ao vivo). Geração real depende da chave dele.

## Passo único do usuário

1. Criar conta grátis em build.nvidia.com (pode pedir verificação por SMS).
2. Gerar a chave de API (`nvapi-...`) num modelo qualquer.
3. Colar a chave na **página segura** do Muse (nunca no chat/print).
Depois disso: testar 1 vídeo curto; se voltar 404, é o provisionamento
conhecido — aí o caminho é playground manual, pedir ativação no fórum, ou
vídeo pago barato (Wan/Replicate, agente WAN já pronto).

## Regras

- Nunca chamar de ilimitado/grátis para sempre; rate limit e termos acima.
- Nunca simular geração: erro HTTP vai exato para o o usuário.
- Prompt de vídeo em inglês rende melhor; descrever cena + movimento.
- Conferir o MP4 final (duração/frames) antes de entregar, como nas séries.
