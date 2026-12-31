---
name: video_imovel_pro
title: "Seu Serviço de Vídeo de Imóveis MCP — vídeo profissional para anfitriões de Airbnb (prospecção, prévia, proposta e contrato)"
description: "Método do vídeo enviado pelo usuário (Claude + Lupa MCP + Airbnb) adaptado com travas: achar acomodação de diária alta, gerar prévia de vídeo profissional a partir das fotos do anúncio (sempre com marca d'água PRÉVIA), oferecer ao anfitrião por R$ <seu-preço>. Página interna /seu-servico-de-video.html (botão 🏡 Seu Serviço de Vídeo de Imóveis MCP no seu painel, mesmo login) com busca guiada, score 0–100 de chance de compra, funil, geradores de prompt/abordagem/proposta-contrato e link de pagamento colado + servidor MCP local VIDEO IMOVEL PRO — AI VIDEO PRODUCTION ENGINE (seu-servico-de-video-mcp/ v2.0.0, stdio JSON-RPC 2.0, zero dependências, 24 ferramentas: 6 de prospecção + 18 de produção audiovisual real com FFmpeg, 10 categorias criativas e perfil Cinema Emocional). Nada envia sozinho; abordagem 1 a 1 por canal público/comercial. Lupa é paga (tokens) — nunca assinar/gastar sem o sim dele."
category: "Work and knowledge"
include_in_prompt: true
---

# Seu Serviço de Vídeo de Imóveis MCP — Sua Agência Web

Frente de renda do usuário a partir do vídeo que ele enviou em 2026-12-22
(método "Claude + Lupa MCP + Airbnb"): encontrar acomodações caras, produzir
um vídeo profissional do imóvel a partir das fotos do anúncio e oferecer ao
anfitrião. Sistema no ar: **https://seu-dominio.com.br/seu-servico-de-video.html**
(botão **🏡 Seu Serviço de Vídeo de Imóveis MCP** no seu painel, mesmo login admin; CSS inline +
`seu-servico-de-video.js` no site; dados v1 em `localStorage` neste aparelho, com
exportar/importar JSON — sem tabela nova no banco nesta versão). Terceira
porta: **servidor MCP local** em `~/workspace/<seu-projeto>/`
(padrão Seu Sistema Jurídico MCP), reaproveitando as funções puras da página — score e
textos idênticos no webapp e no MCP.

## Chamadas naturais

- "CasaVídeo: acha casas em X" → monte a busca guiada (links da página ou
  equivalentes), explique o que procurar e cadastre/avalie os imóveis que ele
  trouxer com o score. Não faça scraping em massa do Airbnb.
- "CasaVídeo: gera a prévia desse link" → peça/Use as fotos que ele enviar do
  anúncio, gere o vídeo com as ferramentas de mídia do Muse **sempre com
  marca d'água "PRÉVIA"**, confira o arquivo final (áudio/frames) antes de
  entregar, e devolva junto a mensagem de abordagem pronta para ele copiar.
- "CasaVídeo: monta a proposta/contrato desse anfitrião" → use o gerador da
  página ou o modelo abaixo, com o aviso de revisão jurídica.
- "CasaVídeo: como está o funil?" → leia o que ele exportar/mostrar da página;
  não invente número que não esteja lá.

## O método, passo a passo

1. **Escolher a praça.** Cidade turística com diária alta (praia, serra,
   capital de evento). Na página: busca guiada com cidade + diária mínima +
   hóspedes → links públicos do Airbnb já filtrados por preço alto
   (diária alta / luxo / grupos grandes).
2. **Garimpar anúncios.** Dentro da busca, procurar: diária alta, muitas
   avaliações, nota 4,8+, Superhost, fotos boas mas **sem vídeo/reels**, e
   Instagram próprio do imóvel (é onde o vídeo rende e é o canal público de
   abordagem). Cadastrar cada candidato na página (1 minuto por imóvel).
3. **Priorizar pelo score.** A página ordena pelo score de chance de compra
   (abaixo). Abordar primeiro os 🔥 Quentes (75+).
4. **Gerar a prévia.** A partir das fotos do anúncio, vídeo vertical 9:16
   curto (30–60s conforme o pacote), câmera lenta, texto mínimo, trilha
   leve — **com marca d'água grande "PRÉVIA"**. Duas rotas:
   - **Muse (padrão, R$ 0 extra):** ele pede no chat ("CasaVídeo: gera a
     prévia desse link" + fotos) e o Muse gera com as ferramentas de mídia,
     conferindo áudio/frames do arquivo final antes de entregar.
   - **Lupa MCP + Claude (rota do vídeo, paga):** conectar o MCP da Lupa ao
     Claude e pedir a geração com o prompt pronto da página. **Custo real:**
     plano pago/tokens (Starter ~US$ 10–18/mês, 2.500 tokens; vídeo de 5s
     consome ~65–235 tokens conforme o modelo — um vídeo de 30s pode custar
     vários clipes). **Nunca criar conta, assinar ou gastar sem o sim
     explícito dele**, e sempre apresentar o custo antes.
5. **Abordar 1 a 1.** Mensagem personalizada gerada na página (elogio com
   dado real do anúncio + oferta de mandar a prévia com marca d'água + preço
   + saída fácil "se não fizer sentido, não insisto"). Quem envia é o o usuário,
   pelo canal público/comercial do anfitrião (Instagram, WhatsApp comercial,
   site) ou mensagem na plataforma feita por ele. **Nunca disparo em massa,
   nunca spam, nunca contornar termos da plataforma.**
6. **Proposta + pagamento.** Interessou → proposta/contrato imprimível da
   página (pacote, valor, prazo, direitos de uso) + link de pagamento que
   **ele** gera (Mercado Pago/Pix) e cola no lead. O fluxo Mercado Pago do
   site é só para planos de site — **nunca inventar chave Pix nem link**.
   Marcar "pago" só com pagamento confirmado de verdade.
7. **Entrega.** Vídeo limpo (sem marca) só após pagamento + autorização de
   uso das fotos. Atualizar o funil na página (pago → entregue) e pedir
   depoimento/indicação de outro anfitrião.

## Score de chance de compra (0–100, função pura na página)

| Fator | Máx | Lógica |
|---|---|---|
| Diária alta | 30 | ≥R$ 1.500 = 30; ≥1.000 = 26; ≥700 = 21; ≥500 = 16; ≥350 = 11; ≥200 = 6 |
| Muitas avaliações | 20 | ≥200 = 20; ≥100 = 17; ≥50 = 13; ≥20 = 9; ≥5 = 5 |
| Nota alta | 15 | ≥4,9 = 15; ≥4,8 = 12; ≥4,7 = 9; ≥4,5 = 6 |
| Sem vídeo/reels | 15 | sem vídeo = 15; não confirmado = 7; já tem = 0 |
| Superhost | 10 | sim = 10 |
| Contato público | 10 | Instagram/WhatsApp comercial/site localizado = 10 |

Faixas: **75+ 🔥 Quente** (abordar primeiro) · 55–74 ✅ Bom · 35–54 🟡 Médio ·
<35 ⚪ Baixo. Score é estimativa para priorizar, **não garantia de venda** —
dizer isso sempre que apresentar o número.

## Pacotes e preços (sugestão ajustável, não promessa)

- **Essencial — R$ <seu-preço>:** 1 vídeo vertical 9:16 (até 30s) das fotos do
  anúncio, trilha e legendas, 1 revisão, prazo 3 dias úteis.
- **Premium — R$ <seu-preço>:** vertical até 45s + horizontal 16:9, trilha, legendas
  e capa, 2 revisões, prazo 4 dias úteis.
- **Luxo — R$ <seu-preço>:** vertical até 60s + horizontal + 3 cortes para
  Reels/Stories, trilha, legendas, capa e roteiro de postagem, 2 revisões,
  prazo 5 dias úteis.

Sugestão automática pela diária: ≥R$ 1.200 → Luxo; ≥R$ 600 → Premium;
abaixo → Essencial. Valor é editável por lead na página. **Nunca repetir o
"R$ 20 mil em 20 dias" do vídeo como promessa** — é marketing do autor.
Pipeline na página é soma de propostas abertas, rotulada estimativa.

## Prompt pronto de geração de vídeo

A página gera por lead (botão 🎬). Estrutura (vale para Lupa MCP/Claude e
para pedir ao Muse):

> Crie um vídeo profissional de divulgação deste imóvel de temporada a
> partir das fotos do anúncio. Imóvel: [título — cidade]. Formato vertical
> 9:16, [30/45/60]s, qualidade de comercial imobiliário. Abertura com a foto
> mais impactante, depois sala, quartos, banheiros, cozinha e lazer, fecho
> com a melhor vista ao entardecer. Câmera lenta (push-in/pan/parallax),
> transições limpas, luz quente. Texto pouco e grande: nome, cidade, um
> benefício por cena; final "Reserve pelo link na bio". Trilha instrumental
> leve. **Regras: só fotos reais do imóvel, sem inventar cômodos/vista/itens,
> sem pessoas/logotipos de terceiros/promessa de preço; na prévia, marca
> d'água grande "PRÉVIA" no centro — versão limpa só após pagamento e
> autorização do anfitrião.**

## Roteiro de abordagem 1 a 1 (gerado na página)

1. Saudação com o primeiro nome do anfitrião.
2. Elogio com dado real (avaliações/nota/Superhost) — específico, nunca genérico.
3. Observação: ainda não têm vídeo profissional; foto mostra, vídeo vende a
   sensação; Reels é o formato que roda.
4. Oferta sem compromisso: "montei uma prévia curta das fotos do anúncio,
   com marca d'água PRÉVIA — posso mandar aqui?"
5. Preço e entrega do pacote sugerido + prazo + "vídeo limpo é seu".
6. Saída fácil: "se não fizer sentido agora, sem problema — não insisto."

Follow-up: no máximo 1 lembrete gentil após 3–4 dias sem resposta; depois,
marcar "perdido" e seguir. Quem disser não, nunca abordar de novo.

## Objeções frequentes

- **"Já tenho fotos profissionais."** → "Ótimo — é justamente delas que o
  vídeo nasce, sem nova sessão de fotos. A prévia mostra em 30s o que a foto
  parada não mostra: o tamanho e o clima do lugar."
- **"Está caro."** → ancorar na diária: "é menos que [1] diária do imóvel;
  um fim de semana a mais reservado já paga." Oferecer o Essencial sem
  baixar o preço do pacote maior. Nunca prometer reserva/resultado.
- **"Vocês usaram minhas fotos sem permissão?"** → ser direto: prévia só
  para avaliação, com marca d'água, sem publicação nem uso comercial; se ele
  não quiser, apaga na hora. Uso comercial só com autorização + pagamento.
- **"Manda o vídeo limpo que eu pago depois."** → não: prévia com marca é a
  prova; limpo após pagamento confirmado (protege os dois lados).
- **"Airbnb já divulga meu imóvel."** → "Dentro da plataforma, sim. O vídeo é
  para o Instagram/Reels, onde o hóspede descobre o lugar antes de buscar —
  e lá foto parada compete com vídeo de todo mundo."

## Travas éticas/legais (permanentes)

- **Nada envia sozinho.** A página e esta skill geram texto; quem envia é o
  o usuário, 1 a 1, aprovando cada abordagem. Sem spam, sem disparo em massa,
  sem scraping em massa do Airbnb, sem contornar termos da plataforma.
- **Contato só por canal público/comercial** do anfitrião (Instagram,
  WhatsApp comercial, site) ou mensagem na plataforma feita por ele. Não
  coletar dado pessoal privado de anfitrião.
- **Fotos são do anfitrião/fotógrafo.** Prévia sempre com marca d'água
  "PRÉVIA", só para avaliação; uso comercial/publicação só após pagamento +
  autorização. Se o anfitrião pedir para apagar a prévia, apagar e confirmar.
- **Fidelidade do imóvel:** nunca inventar cômodo, vista ou item que não
  existe — vídeo enganoso gera reclamação e derruba a reputação da frente.
- **Sem promessa de renda/resultado** (nem para o o usuário, nem para o
  anfitrião). Números de pipeline são estimativa rotulada.
- **Contrato é modelo** gerado pelo sistema, aguardando revisão jurídica
  (padrão Seu Sistema Jurídico) — não substitui advogado; nunca apresentar como
  juridicamente garantido.
- **Pagamento:** link gerado e colado pelo usuário (Mercado Pago/Pix dele);
  nunca inventar chave/link; "pago" só com confirmação real.
- **Lupa é paga:** apresentar custo (plano/tokens) antes; nunca criar conta,
  assinar ou gastar sem o sim explícito dele. Rota padrão é gerar a prévia
  com o Muse no chat.
- **Dados v1 locais:** leads ficam no `localStorage` do aparelho; lembrar do
  Exportar JSON como backup. Não criar migration/tabela sem ele pedir.


## Servidor MCP — VIDEO IMOVEL PRO (AI VIDEO PRODUCTION ENGINE)

Desde 2026-12-24 o MCP é uma plataforma de produção audiovisual completa
(v2.0.0, **24 ferramentas**), além da prospecção. Node ≥ 18, **zero
dependências npm**, JSON-RPC 2.0 via stdio, projetos em disco isolados por
usuário (`seu-servico-de-video-mcp/projects/<user_id>/<project_id>/`), fila com
progresso/erro persistidos e sandbox de arquivos. Código em
`~/workspace/<seu-projeto>/`
(`server.js`, `lib/tools.js`, `lib/engine/*`, `test/`, `scripts/demo.js`,
`README.md`, `AUDITORIA.md`, `.env.example`); testes `npm test` 15/15 sem
rede, com FFmpeg real. Backup prévio em
`backup-antes-seu-servico-de-video-pro-engine-2026-12-24/`.

Configuração pronta (também na página, seção 🤖, com botão de copiar —
sem segredo nenhum; provedores opcionais só por env no servidor):

```json
{
  "mcpServers": {
    "seu-servico-de-video-pro": {
      "command": "node",
      "args": ["~/<seu-caminho>/"],
      "env": { "CASA_VIDEO_ALLOWED_INPUT_DIRS": "/caminho/das/midias" }
    }
  }
}
```

### Grupo 1 — Prospecção (6, inalteradas)

| Ferramenta | Faz | Nunca faz |
|---|---|---|
| `montar_busca_airbnb` | URLs públicas de busca filtradas + roteiro | scraping/acessar o Airbnb |
| `pontuar_imovel` | Score 0–100 + fatores + pacote sugerido | prometer venda |
| `gerar_prompt_video` | Prompt em 2 versões (Lupa MCP/Claude e Muse), prévia com marca PRÉVIA | gerar vídeo/criar conta/gastar token |
| `gerar_abordagem` | Mensagem 1 a 1 personalizada para copiar | enviar qualquer coisa |
| `gerar_proposta_contrato` | Proposta/contrato modelo com aviso jurídico | inventar link/chave de pagamento |
| `listar_pacotes` | 497/797/997 + sugestão por diária | promessa de renda |

### Grupo 2 — Motor de produção (18, todas reais)

Produção: `create_video_project`, `generate_video_script` (10 categorias:
publicidade_vendas, ugc_apresentador, historias_emocionais,
poemas_reflexoes, documentario, educativo, cinematografico, shorts_reels,
empresarial, animacao_infantil — motor local por templates declarado,
LLM externo só por env), `generate_storyboard`, `generate_scene_prompts`,
`generate_video` (local = montagem FFmpeg Ken Burns/transições a partir da
mídia do projeto, declarada como montagem; provider = HTTP configurado por
env, sem configuração = erro claro, **nunca simula**), `generate_voiceover`
(flite local robótico/inglês declarado; TTS natural por comando/env),
`generate_subtitles` (SRT+ASS sincronizados), `assemble_video`,
`edit_video` (trim/resize/speed/cor/fade/mute), `add_background_music`
(ducking + loudnorm; música só autorizada/gerada), `add_branding`
(logo/marca/PRÉVIA), `export_video` (presets leve/padrao/alta, CRF/bitrate).
Gerenciamento: `get_project_status`, `get_project_files`,
`get_video_metadata`, `validate_video` (ffprobe + pacotes de áudio +
volumedetect — mudo reprova), `create_social_media_package` (não publica),
`render_video_preview` (leve, ≤540px).

Formatos 9:16/16:9/1:1, resolução/FPS configuráveis, correção de cor,
fades, crossfade, legendas embutidas. **Perfil CINEMA EMOCIONAL**:
1080×1920, fundo preto, vídeo horizontal centralizado com moldura
arredondada, legendas elegantes, narração + trilha com ducking — é o
formato dos poemas/reflexões quando ele pedir esse estilo.

Fluxo padrão de produção: criar projeto → roteiro → storyboard → prompts →
vídeo (mídia do projeto ou provedor) → narração → legendas → assemble
(PRÉVIA se for prévia de imóvel) → export → validate → pacote social.
Demo real: `node scripts/demo.js` (projeto Santo Amaro validado).
Limites honestos: modelo de vídeo por IA e TTS pt-BR natural dependem de
provedor/comando configurado por env com custo dele; sem API HTTP nesta
versão (stdio basta; ver README). O MCP de produção **não** guarda leads do
funil (quem guarda é a página, no `localStorage`) — "como está o funil?"
continua sendo o que o o usuário exportar/mostrar da página. Se ele pedir para
conectar o MCP em algum cliente, entregue a configuração acima; não instale
nem altere configuração de terceiro sem ele pedir.


## Lupa MCP (conexão futura, NÃO conectada)

Rota do vídeo de referência: MCP remoto da Lupa em `https://mcp.lupa.art/mcp`.
**Não está conectado, nenhuma conta foi criada e nada foi assinado/gasto.**
Custos e travas estão no passo 4 do método. Se o o usuário decidir usar:
conexão pelo fluxo seguro de credenciais (OAuth/chave pelo cofre, nunca no
chat), custo conferido antes e geração só com o sim dele por orçamento. Até
lá, a rota padrão da prévia é o Muse no chat (R$ 0 extra).

## Como usar a página (/seu-servico-de-video.html)

1. seu painel → botão **🏡 Seu Serviço de Vídeo de Imóveis MCP** (mesmo login; sessão reaproveitada).
2. **Busca guiada:** cidade + diária mínima + hóspedes → abrir os links do
   Airbnb e garimpar anúncios.
3. **Cadastrar imóvel:** dados do anúncio → score + pacote sugerido na hora.
4. **Ranking:** abrir o lead → explicação do score, etapa do funil, pacote/
   valor, link de pagamento, marcar pago; gerar e copiar prompt, abordagem e
   proposta/contrato (imprimível em 🖨️).
5. **Dashboard + backup:** totais por etapa, score médio, propostas abertas
   (estimativa); Exportar/Importar JSON.

Código: `site/seu-servico-de-video.html` + `site/seu-servico-de-video.js` (funções puras
exportadas para teste Node em `~/workspace/<seu-projeto>/`)
e MCP em `~/workspace/<seu-projeto>/` (`npm test`).
Deploy pelo `pedidos/deploy-site.py` (arquivos já na lista FILES), com backup
datado antes de mexer e só o botão no painel — padrão Seu Sistema Jurídico/Seu Publicador.

## Arquivos de detalhe

- `~/workspace/<seu-projeto>/` — skills aplicadas na construção e o porquê de cada padrão; abrir com `muse.read` ao reconstruir, auditar ou estender a página/MCP.
