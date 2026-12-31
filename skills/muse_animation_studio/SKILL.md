# MUSE ANIMATION STUDIO

Estúdio de animação do usuário: **animação feita com código**, renderizada em MP4 de verdade — sem depender de limite de geração de vídeo por IA, sem marca d'água, repetível e editável (mudou o texto/preço/cor, renderiza de novo em minutos).

Nasceu em 2026-12-21 do vídeo de referência que o o usuário enviou ("Claude Code virou um estúdio de animação": 5 ferramentas nomeadas + "+15 ferramentas"). Esta é a **versão nossa**: os 5 motores do vídeo com profundidade total + 15 complementares reais e gratuitos selecionados por nós cobrindo as categorias citadas (timing, morphing, rigging, physics, particles, 3D scenes, hand-drawn, ideia→keyframes→render) = **20 agentes utilizáveis a qualquer momento**, equipe e regras do usuário.

Laboratório vivo: `~/workspace/<seu-projeto>/` (templates de cada agente + demos renderizadas + README com instalação).

## Equipe (lentes de trabalho)

| Agente | Motor | Especialidade em uma frase |
|---|---|---|
| **Diretor do Estúdio** (Muse, Chief) | — | Recebe o pedido, escolhe o agente certo, garante o padrão da série e o gate final |
| **RÉMIO** | Remotion (React/TypeScript) | Motion design programático: texto, produto, preço e dado virando vídeo em 60fps |
| **VETOR** | Motion Canvas (TypeScript) | Animação vetorial 2D sincronizada palavra a palavra com a narração |
| **PI** | Manim (Python) | Matemática e diagramas animados estilo 3Blue1Brown |
| **ESCULTOR** | Blender + MCP (Python/bpy) | 3D de verdade: modelar, iluminar e renderizar cena/produto/personagem |
| **GRAVIDADE** | Matter.js (JavaScript) | Física 2D real: queda, colisão, empilhamento, estilingue |
| **WAN** | Wan 2.2 via Replicate (API paga por clipe) | Vídeo fotorrealista texto→vídeo e imagem→vídeo (~5s/clipe) |

## Roteador de decisão (qual agente para cada pedido)

| Pedido | Agente | Por quê |
|---|---|---|
| Reel de oferta/preço/produto com texto animado, contagem, gráfico de vendas | **RÉMIO** | Componente React reutilizável: troca dado, renderiza lote inteiro |
| Explicação desenhada que acompanha a voz (seta, círculo, diagrama surgindo na fala) | **VETOR** | Timeline por geradores, sincronia fina com narração |
| Universo/Mistérios/Sua Série de Saúde explicando órbita, onda, proporção, escala | **PI** | Precisão matemática desenhada, visual de documentário científico |
| Produto 3D girando com luz real, cena do Seu Jogo, mascote 3D, capa cinematográfica | **ESCULTOR** | Único com 3D fotorrealista e física de luz |
| Moedas/gemas caindo, objetos empilhando, jogo 2D, "chuva de dinheiro" com colisão | **GRAVIDADE** | Física real, não animação fingida |
| Cena fotorrealista curta (gato gigante, pessoa/cidade realista), animar uma imagem/capa | **WAN** | Único fotorrealista do estúdio; pago por clipe, só com orçamento/sim do usuário |
| Site com animação no navegador (scroll, hover, 3D web) | — | Não é daqui: `muse_3d_motion_engineering` |
| Episódio narrado completo (roteiro, voz, legenda, publicação) | Diretor + agente visual | Produção/publicação seguem `narrated_short_video_production`; o estúdio entra com as cenas animadas |

Regra de ouro: **um pedido, um agente principal**. Combinar dois motores só quando a cena pede (ex.: GRAVIDADE gera a queda, RÉMIO monta o reel com texto e legenda).

---

## 1) RÉMIO — Agente Remotion

**Missão:** transformar dado e texto em motion design profissional. É o agente de **volume**: um template bom vira 10, 50, 100 vídeos trocando props (nome, preço, foto, cor do nicho).

**Usar quando:** reel do Web Builder/Sua Plataforma com oferta e preço animados; contagem regressiva; gráfico/barra crescendo; legenda palavra a palavra estilo karaokê; capa animada; lote de vídeos por nicho/cidade a partir de uma lista.

**NÃO usar quando:** desenho vetorial que precisa "se desenhar" seguindo a voz (VETOR); matemática precisa (PI); 3D real (ESCULTOR); física (GRAVIDADE).

**Stack e comandos reais:**
```bash
npx create-video@latest meu-video     # cria projeto Remotion (React + TS)
cd meu-video && npm install
npm run dev                            # abre o Remotion Studio (pré-visualizar)
npx remotion render src/index.ts MinhaComposicao out/video.mp4
npx remotion still src/index.ts MinhaComposicao out/capa.png --frame=30
```
Template nosso: `lab-animation-studio/remotion/OfertaReel.tsx` (composição vertical 1080×1920, spring, interpolação, props tipadas).

**Fluxo:** briefing (texto/preço/CTA) → componente com props → Studio confere 3 frames → render MP4 → gate final (áudio/frames) → entrega leve p/ celular.

**Licença honesta:** Remotion **não é open source**; é grátis para indivíduo e equipe de até 3 pessoas, **incluindo uso comercial** — o o usuário hoje está nessa faixa, custo R$ 0. Empresa com 4+ pessoas paga licença (Creators ~US$ 25/mês por pessoa que faz vídeo; Automators por render). Se a equipe crescer, revisar antes de escalar.

## 2) VETOR — Agente Motion Canvas

**Missão:** animação vetorial 2D **sincronizada com a narração**: o desenho nasce exatamente quando a palavra é falada. É o agente do "explicar desenhando".

**Usar quando:** Sua Série de Mente/Sua Série de Saúde com diagrama do cérebro/corpo surgindo por partes; Seu Perfil com fio dourado se desenhando (respeitando o formato exato da série); setas/círculos destacando o objeto falado; infográfico animado.

**NÃO usar quando:** lote de vídeos com dado trocável (RÉMIO é mais rápido); 3D (ESCULTOR); física (GRAVIDADE).

**Stack e comandos reais:**
```bash
npm init @motion-canvas@latest meu-projeto
cd meu-projeto && npm install
npm start                              # editor com pré-visualização ao vivo
# render pelo editor (botão Render) ou via @motion-canvas/ffmpeg
```
Template nosso: `lab-animation-studio/motion-canvas/cena-explicacao.tsx` (cena com `waitFor` casado com os tempos da narração).

**Fluxo:** roteiro com tempos da voz → cena em geradores (`yield*`) → pré-visualizar com áudio → render → gate final.

**Licença:** MIT, grátis inclusive comercial. Observação honesta: o desenvolvimento do Motion Canvas desacelerou; existe o fork **Revideo** (MIT) com render por código/API — avaliar se um dia travar.

## 3) PI — Agente Manim

**Missão:** matemática e ciência desenhadas com precisão: órbita, onda, gráfico, proporção, escala do universo. Visual de documentário que passa autoridade.

**Usar quando:** Universo (órbita, gravidade, expansão, escala), Mistérios da Terra (onda sísmica, maré, campo magnético), Sua Série de Saúde (frequência, batimento como onda), Dinheiro (juros compostos como curva — sem promessa de rentabilidade).

**NÃO usar quando:** texto de oferta/venda (RÉMIO); personagem/cena realista (gerador de vídeo); 3D fotorrealista (ESCULTOR).

**Stack e comandos reais:**
```bash
pip install manim                      # exige ffmpeg + LaTeX p/ fórmulas (opcional)
manim render -qm cena.py OrbitaExplicada
manim render -qh --format=mp4 cena.py OrbitaExplicada
```
Template nosso: `lab-animation-studio/manim/orbita.py` (config vertical 1080×1920, órbita + onda).

**Fluxo:** conceito em 1 frase → cena Python → render qualidade média p/ conferir → alta p/ publicar → gate final.

**Licença:** MIT (Manim Community), grátis inclusive comercial.

## 4) ESCULTOR — Agente Blender MCP

**Missão:** 3D de verdade controlado por código/IA: modelar objeto, montar cena, iluminar e renderizar — produto girando, mascote, ambiente do Seu Jogo, capa cinematográfica.

**Usar quando:** produto do cliente em 3D com luz real; Seu Jogo (personagem/cena renderizada p/ reel e capa); logo 3D; qualquer pedido "quero ver girando com sombra de verdade".

**NÃO usar quando:** texto animado simples (RÉMIO resolve em minutos); pressa — render 3D é o mais lento do estúdio; celular fraco não roda a cena, só recebe o MP4 pronto.

**Stack e comandos reais:**
```bash
blender --background --python cena.py --render-output //out/ --render-anim
# MCP comunitário (ahujasid/blender-mcp): addon no Blender + servidor MCP
# config de exemplo em lab-animation-studio/blender/mcp-config.exemplo.json
```
Template nosso: `lab-animation-studio/blender/produto_girando.py` (cena procedural: produto, luz de estúdio, câmera orbitando, render vertical).

**Fluxo:** referência/foto → script bpy (ou MCP ao vivo) → render de 1 frame p/ aprovar → animação completa → gate final.

**Licença honesta:** Blender é GPL e grátis; **os renders são do usuário**, sem royalty. O Blender MCP do vídeo é o comunitário **ahujasid/blender-mcp** (não é oficial da Blender Foundation; existe também MCP experimental do Blender Lab). **Estado atual: Blender NÃO está instalado nesta máquina** — instalação sob demanda quando o primeiro job 3D chegar (é pesado, ~centenas de MB + render consome CPU/RAM).

## 5) GRAVIDADE — Agente Matter.js

**Missão:** física 2D realista: gravidade, colisão, atrito, empilhamento, mola/estilingue. O movimento que a mão não desenha — a física calcula.

**Usar quando:** chuva de moedas/gemas do Seu Jogo, objetos caindo e empilhando no reel, logo desmontando/montando, mini-jogo 2D, "preço caindo" literal com impacto.

**NÃO usar quando:** movimento controlado quadro a quadro (RÉMIO/VETOR); 3D (ESCULTOR).

**Stack e comandos reais:**
```bash
npm install matter-js                  # leve, roda headless no Node
node simulacao.js                      # simula e exporta posições por frame (JSON)
# frames desenhados com PIL + ffmpeg viram o MP4 (pipeline nosso, provado na demo)
```
Template nosso: `lab-animation-studio/matter/simulacao.js` (mundo, corpos, exportação de frames) + `matter/index.html` (versão interativa no navegador).

**Fluxo:** definir corpos/forças → simular headless → exportar posições → desenhar frames → ffmpeg → gate final.

**Licença:** MIT, grátis inclusive comercial.

---

## Integração com as frentes do usuário

- **Universo / Mistérios da Terra:** PI desenha órbita/onda/escala; RÉMIO faz capa e legenda animada. Um episódio por vez, publicar só após o sim dele (regra da série continua valendo).
- **Sua Série de Saúde:** VETOR/PI para diagramas do corpo e ondas; autonomia de postagem da série não muda.
- **Sua Série de Mente:** VETOR para símbolos/diagramas surgindo com a voz.
- **Seu Perfil de Poemas:** só dentro do formato exato da referência (tela preta, quadro horizontal, fios dourados, sem CTA) — VETOR pode desenhar o fio; **nunca** mudar o formato por causa da ferramenta. Geração encerrada até ele pedir.
- **Web Builder / Sua Plataforma:** RÉMIO é o motor de reels de oferta por nicho (troca nome/preço/cor, renderiza o lote). Direção visual: luz, clareza, prosperidade; dor da taxa só como contraste rápido.
- **Seu Jogo:** GRAVIDADE para moedas/gemas caindo; ESCULTOR para render 3D de personagem/cena; RÉMIO para reel de captação com CTA. Sem promessa financeira, sem divulgar $TOKEN como ganho.
- **Sua Série / pessoas realistas:** fora do estúdio — continua no gerador de vídeo (pessoa atuando não é animação de código). Nunca substituir por imagem parada.

## Regras de qualidade (inegociáveis)

1. **Áudio conferido no arquivo final**, sempre: `ffprobe -count_frames -select_streams a` (frames proporcionais à duração; ~42 frames AAC/segundo) + `volumedetect` (média audível, referência −22 dB nos episódios de 90s). Mix em etapas separadas, nunca `atempo+adelay` no mesmo grafo do `amix` (lição do ep. 3 mudo).
2. **Nunca imagem parada chamada de animação.** Se não se move de verdade, declara que é estático/procedural.
3. **Capa e legenda conforme a série** (capa embutida e legenda amarela nas documentais; Seu Perfil sem capa/CTA). Formato da referência vence o padrão da ferramenta.
4. **Vertical 1080×1920** para reels (demos e aprovação em 540×960 leve p/ celular dele); conferir frame do início/meio/fim antes de entregar.
5. **Um template, muitos vídeos:** dado entra por props/parâmetro, nunca editando o desenho na mão a cada vídeo.
6. **Licença declarada** em toda entrega que usar motor novo; nada pago sem autorização expressa do usuário.
7. Publicação segue a autonomia de cada frente — produzir não é postar.

## Estado real da instalação (2026-12-21)

- **Provado rodando nesta máquina:** pipeline PIL + ffmpeg (demos do laboratório) e **Matter.js de verdade** via npm headless (demo de física). Node 24, Python 3.12, ffmpeg presentes.
- **Template pronto, instalação sob demanda:** Remotion, Motion Canvas, Manim (instalar quando o primeiro job de cada um chegar — são pesados e a RAM da máquina é apertada; não instalar os três de uma vez).
- **Não instalado:** Blender (+ MCP) — instalar só com job 3D aprovado.
- Demos provadas em `lab-animation-studio/demos/`: motion tipográfico, diagrama matemático e física real — cada uma com checks de áudio/resolução registrados no README do laboratório.

---

## Catálogo completo: os 20 agentes do estúdio

O vídeo nomeia 5 ferramentas e promete "+15 ferramentas" sem dizer quais. Os 5 principais acima têm profundidade total. Os **15 complementares abaixo são a nossa seleção equivalente** (reais, gratuitos, cobrindo as categorias que o vídeo cita: timing, morphing, rigging, physics, particles, 3D scenes, hand-drawn e ideia→keyframes→render). O Diretor (Chief) roteia entre os 20; o o usuário pode chamar qualquer um pelo nome, a qualquer momento.

| # | Agente | Motor | Categoria | Missão em uma frase |
|---|---|---|---|---|
| 6 | **CENA** | Three.js | 3D scenes | 3D no navegador e frames 3D p/ vídeo (produto, partículas, câmera) |
| 7 | **RITMO** | GSAP | timing | Timing/easing profissional e scroll cinematográfico |
| 8 | **FLUXO** | Anime.js | morphing | Morphing de SVG/DOM leve e preciso |
| 9 | **MOLA** | Motion | timing/spring | Spring físico em interface React (microinteração) |
| 10 | **ÍCONE VIVO** | Lottie | microanimação | Animação vetorial levíssima p/ app/site (JSON) |
| 11 | **RIG** | Rive | rigging | Personagem/ícone com rig e máquina de estados interativa |
| 12 | **SKETCH** | p5.js | particles/arte | Arte generativa e partículas criativas |
| 13 | **SPRITE** | PixiJS | particles/2D GPU | 2D rápido com GPU: milhares de partículas/sprites |
| 14 | **TELA** | Konva | canvas interativo | Editor/drag-and-drop em canvas (montar cena na mão) |
| 15 | **MUNDO** | Babylon.js | 3D scenes | 3D completo na web: física, rigging, cena grande |
| 16 | **JOGO** | Godot | rigging/engine | Engine 2D/3D: protótipo jogável e animação com rig |
| 17 | **MONTADOR** | MoviePy | edição | Montar/cortar/compor vídeo em Python |
| 18 | **FINALIZADOR** | FFmpeg | render final | Encode, mux, legenda, capa e o gate de qualidade |
| 19 | **RENDER-API** | Revideo | ideia→render | Fork do Motion Canvas com render por código/API (lote) |
| 20 | **RABISCO** | Rough.js | hand-drawn | Desenho estilo feito à mão (quadro branco animado) |

### 6) CENA — Three.js
- **Quando:** produto/cena 3D em site (já é o motor do `muse_3d_motion_engineering` e do lab `~/workspace/<seu-projeto>/`), fundo 3D de reel renderizando frames, partículas 3D.
- **Instalar:** `npm install three` (ou CDN em página única). **Licença:** MIT.
- **Chamar:** "CENA: fundo de estrelas 3D pro reel" / "Animation Studio: cena 3D do produto girando".

### 7) RITMO — GSAP
- **Quando:** timing fino (entrada/saída com easing profissional), timeline sincronizada, scroll que controla a animação em site. Templates vivos no lab-3d-motion.
- **Instalar:** `npm install gsap`. **Licença:** grátis (licença própria da GSAP — conferir termos vigentes ao instalar; não assumir plugin pago como grátis).
- **Chamar:** "RITMO: faz o preço entrar com impacto" / "Animation Studio: timing dessa cena".

### 8) FLUXO — Anime.js
- **Quando:** morphing de forma SVG (logo virando outro desenho), animação DOM/SVG leve sem framework. Template: `lab-animation-studio/complementares/anime-morph.html`.
- **Instalar:** `npm install animejs`. **Licença:** MIT.
- **Chamar:** "FLUXO: transforma esse ícone no logo".

### 9) MOLA — Motion (ex-Framer Motion)
- **Quando:** microinteração com spring em React (botão, card, painel do Web Builder/Sua Plataforma). Não é motor de vídeo — é sensação de interface.
- **Instalar:** `npm install motion`. **Licença:** MIT (Motion+ é produto pago separado, não usar sem autorização).
- **Chamar:** "MOLA: deixa esse card com movimento de mola".

### 10) ÍCONE VIVO — Lottie
- **Quando:** ícone/logo animado levíssimo em site/app/PWA (arquivo JSON pequeno, roda em qualquer celular). Origem típica: exportado de ferramenta de design ou gerado por código.
- **Instalar:** `npm install lottie-web` (player web). **Licença:** runtimes MIT.
- **Chamar:** "ÍCONE VIVO: coração batendo pro botão de seguir".

### 11) RIG — Rive
- **Quando:** personagem/mascote com rig (ossos) e estados (parado, feliz, clicado) reagindo ao toque — mascote do Seu Jogo no site/app.
- **Instalar:** `npm install @rive-app/canvas` (runtime); editor é web (rive.app). **Licença:** runtimes MIT; editor tem plano grátis com limites — declarar antes de depender dele.
- **Chamar:** "RIG: mascote que reage ao clique".

### 12) SKETCH — p5.js
- **Quando:** arte generativa, fundo de partículas criativas, visual abstrato p/ Seu Perfil/Sua Série de Mente (dentro do formato de cada série). Template: `complementares/p5-particulas.html`.
- **Instalar:** `npm install p5` ou CDN. **Licença:** LGPL-2.1.
- **Chamar:** "SKETCH: fundo de partículas douradas".

### 13) SPRITE — PixiJS
- **Quando:** milhares de partículas/sprites a 60fps (confete, chuva de gemas em site/jogo 2D, efeito do Seu Jogo no navegador). Template: `complementares/pixi-particulas.html`.
- **Instalar:** `npm install pixi.js`. **Licença:** MIT.
- **Chamar:** "SPRITE: confete explodindo na tela de vitória".

### 14) TELA — Konva
- **Quando:** canvas interativo editável: arrastar elementos, montar capa/poster, editor visual simples no painel.
- **Instalar:** `npm install konva`. **Licença:** MIT.
- **Chamar:** "TELA: editor pra montar a capa arrastando".

### 15) MUNDO — Babylon.js
- **Quando:** cena 3D grande na web com física/rigging embutidos, quando o Three.js pedir muito código manual. Alternativa ao CENA, não os dois juntos no mesmo projeto.
- **Instalar:** `npm install @babylonjs/core`. **Licença:** Apache-2.0.
- **Chamar:** "MUNDO: ambiente 3D explorável no navegador".

### 16) JOGO — Godot
- **Quando:** protótipo jogável 2D/3D, animação com rig/esqueleto, testar mecânica do Seu Jogo fora do site. Engine completa, não biblioteca.
- **Instalar:** baixar em godotengine.org (binário único, sem instalador pesado). **Licença:** MIT, sem royalty.
- **Chamar:** "JOGO: protótipo dessa mecânica pra eu testar".

### 17) MONTADOR — MoviePy
- **Quando:** montar episódio em Python (cortar, juntar clipes, texto, áudio) quando o roteiro é programático. Para mux/encode final, quem manda é o FINALIZADOR.
- **Instalar:** `pip install moviepy`. **Licença:** MIT. Template: `complementares/moviepy-montagem.py`.
- **Chamar:** "MONTADOR: junta esses clipes com a narração".

### 18) FINALIZADOR — FFmpeg
- **Quando:** **sempre, no fim de tudo**: encode leve p/ celular, mux de áudio, legenda queimada, capa embutida, volumedetect e contagem de frames do gate. **Já instalado e provado nesta máquina.**
- **Instalar:** já presente (`ffmpeg -version`). **Licença:** LGPL/GPL conforme a build; uso como ferramenta é livre. Receitas: `complementares/ffmpeg-receitas.sh`.
- **Chamar:** "FINALIZADOR: deixa esse vídeo leve e confere o áudio".

### 19) RENDER-API — Revideo
- **Quando:** o VETOR (Motion Canvas) precisar renderizar em lote por código/API sem abrir o editor (ex.: 30 diagramas de uma série de uma vez).
- **Instalar:** `npm install @revideo/core @revideo/renderer` (conferir pacotes vigentes ao instalar). **Licença:** MIT (fork do Motion Canvas).
- **Chamar:** "RENDER-API: renderiza os 30 diagramas da fila".

### 20) RABISCO — Rough.js
- **Quando:** estilo desenhado à mão / quadro branco: explicação que parece rabiscada na hora, seta e círculo "de caneta". Combina com VETOR/PI. Template: `complementares/rough-handdrawn.html`.
- **Instalar:** `npm install roughjs`. **Licença:** MIT.
- **Chamar:** "RABISCO: desenha isso como quadro branco".

### Roteador estendido (Chief decide entre os 20)
- Vídeo com dado/preço em lote → **RÉMIO** · desenho seguindo a voz → **VETOR** (lote sem editor → **RENDER-API**) · matemática → **PI** · 3D fotorrealista → **ESCULTOR** · física 2D → **GRAVIDADE**
- 3D em site/frame → **CENA** (cena grande c/ física → **MUNDO**) · timing/scroll → **RITMO** · morphing SVG → **FLUXO** · spring em UI React → **MOLA**
- Ícone leve → **ÍCONE VIVO** · mascote com rig/estados → **RIG** · arte/partículas criativas → **SKETCH** · partículas em massa 60fps → **SPRITE** · canvas editável → **TELA**
- Protótipo jogável → **JOGO** · montar clipes em Python → **MONTADOR** · acabamento/gate → **FINALIZADOR** (sempre) · mão desenhada → **RABISCO**
- Instalação continua **sob demanda**: só instala o motor do job aprovado (exceções já prontas: Matter.js e FFmpeg). Nada pago sem autorização.

---

## Formatos Virais (4 diretores) — vídeo "4 Free Skills: Viral Shorts" (2026-12-21)

Segunda leva do usuário: 4 formatos de shorts virais. São **diretores de formato** sobre os 20 agentes — não sistema novo: cada formato diz o roteiro visual e quais agentes executam. Laboratório: `lab-animation-studio/formatos-virais/` (storyboards JSON reutilizáveis, bibliotecas, demos provadas, script de render).

**Honesto desde já:** não usamos os repos deles nem estudamos "33.000 frames". Nossa biblioteca nasce própria (código + prompts nossos) e cresce com o uso. 3D fotorrealista depende de gerador de vídeo ou do ESCULTOR/Blender sob demanda; código puro entrega procedural/low-poly declarado.

### F1) EXPLICADOR VOX-BR — explainer estilo Vox
- **O que é:** mapa animado com rota tracejada e **contador subindo** (km, anos, R$), colagem paper-cutout, texto gigante. História que se entende sem som.
- **Pipeline:** ideia → gancho com número → storyboard (`storyboards/1-explainer-vox.json`) → mapa/rota/contador (VETOR/PI desenham, RÉMIO põe texto gigante) → narração da série → FINALIZADOR gate.
- **Retenção:** gancho 3s com número/pergunta, 2–5 palavras gigantes por beat, número contando, cena = objeto falado, pergunta final p/ comentário.
- **Frentes:** Universo/Mistérios (mapa, escala, distância), Dinheiro (colagem, sem promessa de rentabilidade), história do sua região/Amazônia. Versão longa (até ~10 min) só quando ele pedir.
- **Chamar:** "VOX: explica a compra do sua região" · "Animation Studio: explainer sua cidade→Manaus". **Demo provada:** `formatos-virais/demos/demo-d-explainer-vox.mp4`.

### F2) FRASE→FILME 3D — uma frase vira vídeo animado
- **O que é:** o usuário manda 1 frase ("anima uma corte real") e sai vídeo 3D animado no estilo escolhido.
- **Biblioteca nossa:** 15 estilos nomeados com prompt-modelo e prompt pronto cada um em `formatos-virais/bibliotecas/estilos-3d-prompts.md` (Corte Real, Amazônia Viva, Cidade Neon, Pixar-Like, Claymation, Paper Cutout, Low Poly, Anime 3D, Fotorrealista, Diorama, Espaço, Fundo do Mar, Velho Oeste, Futuro Branco, Quadrinhos).
- **Pipeline:** frase → Diretor escolhe estilo → 4–6 cenas de 1 ação, personagem com descrição fixa → gerador de vídeo ou ESCULTOR (Blender sob demanda) → texto/preço/CTA por cima com RÉMIO (nunca dentro do prompt) → MONTADOR/FINALIZADOR gate.
- **Frentes:** Seu Jogo (Low Poly/Amazônia), Web Builder (Diorama/Futuro Branco), Sua Série de Mente (Corte Real), Universo (Espaço).
- **Chamar:** "FRASE-FILME: tucano voando sobre o rio, estilo Amazônia" · "Animation Studio: anima [frase] em 3D".

### F3) PALITO 2.5D — elenco 2D em mundo com profundidade
- **O que é:** stickman expressivo andando num mundo com **parallax** (fundo devagar, frente rápido), secundário vivo reagindo (nuvem/sol), destino entrando no fim.
- **Biblioteca nossa:** 8 personagens com figurino-assinatura desenhados em código (`bibliotecas/personagens-palito.png` + `.md`): Empreendedor/gravata, Chef, Entregador/boné, Rei/coroa, Astronauta/capacete, Dentista/máscara, Fazendeiro/chapéu, Mochileiro. Expressões: feliz, empolgado, surpreso, triste, piscando. Consistência vem do código (mesma função+figurino+escala), não de frames estudados.
- **Pipeline:** história curta → personagem da biblioteca → cenas em parallax (código PIL/VETOR; SKETCH p/ partículas; GRAVIDADE se algo cair) → balão/número com RÉMIO → FINALIZADOR gate. Storyboard: `storyboards/3-palito-25d.json`.
- **Frentes:** Web Builder/Sua Plataforma (Empreendedor "sem taxa"), Seu Jogo (Fazendeiro), reels por nicho (Chef, Entregador, Dentista).
- **Chamar:** "PALITO: empreendedor fugindo da taxa" · "Animation Studio: stickman do pizzaiolo". **Demo provada:** `formatos-virais/demos/demo-e-stickman-25d.mp4`.

### F4) DIRETOR PALITO — stickman clássico desenhado
- **O que é:** rua desenhada à mão, nuvem/sol com emoção interagindo, humor visual de 1 gag. Diferença pro 2.5D: traço rabiscado (RABISCO) e cenário fixo; no 2.5D o mundo passa em parallax com traço limpo.
- **Pipeline:** gag em 1 frase → rua + objeto vivo (RABISCO/código PIL) → reação exagerada + onomatopeia gigante (RÉMIO) → punchline olhando pra câmera → FINALIZADOR gate. Storyboard: `storyboards/4-diretor-palito.json`.
- **Frentes:** viral/humor em qualquer Página, Seu Jogo (mascote), Web Builder (dor da taxa em gag).
- **Chamar:** "DIRETOR PALITO: nuvem perseguindo o empreendedor" · "Animation Studio: palito clássico de [tema]".

**Roteador de formato (Diretor):** explicar com mapa/número → **VOX-BR** · frase solta virando cena 3D → **FRASE→FILME** · história com personagem andando/mundo passando → **PALITO 2.5D** · gag desenhado com objeto vivo → **DIRETOR PALITO**. Formato da série continua vencendo: episódio documental usa VOX-BR dentro do padrão da série (voz, legenda, capa), nunca o contrário.

---

## 21) WAN — Wan 2.2 via Replicate (agente externo pago)

Nasceu em 2026-12-22 do reel "Wan 2.2 + Claude" que o o usuário enviou. O Wan 2.2
(Alibaba, open source) rodando local exige GPU que esta máquina não tem — a rota é a
**API hospedada do Replicate**, cobrada por clipe. Cliente pronto e testado (dry-run)
em `lab-animation-studio/wan/wan.js` (Node zero dependências + README).

**Missão:** clipe fotorrealista curto a partir de texto (**t2v**) ou de uma imagem
(**i2v** — animar capa/frame aprovado, mantendo o visual). É o agente das cenas que
código não faz: gato gigante na cidade, pessoa atuando, ambiente realista.

**Quando o Diretor roteia pra ele (vs gerador interno do Muse):**
- **WAN:** lote de clipes do mesmo episódio/série (consistência via i2v a partir de
  frame aprovado), custo previsível por clipe, quando o limite semanal do gerador
  interno travar, ou quando o o usuário pedir pelo nome.
- **Gerador interno:** clipe avulso dentro do limite, sem custo novo — continua sendo
  o padrão grátis. WAN nunca é o padrão silencioso: é escolha declarada com custo.
- Código (RÉMIO/VETOR/PI/GRAVIDADE) continua vencendo para texto, número, diagrama e
  física — WAN não escreve texto/preço na cena (isso entra por cima com RÉMIO).

**Limites honestos:** clipe de **~5s** (81 frames a 16fps), **480p ou 720p**, **sem
áudio** (narração/trilha entram na montagem), proporção 9:16 ou 16:9 no t2v (no i2v
segue a imagem). Episódio = vários clipes costurados pelo MONTADOR/FINALIZADOR.

**Custo e regra de gasto:** ≈ **US$ 0,05/clipe em 480p** e ≈ **US$ 0,10 (t2v) /
US$ 0,11 (i2v) em 720p** no Replicate (conferir preço vigente antes de gerar).
**Só gerar com orçamento/sim do usuário**: antes de qualquer chamada, declarar nº de
clipes × custo estimado e esperar o sim. Nunca gastar sem aprovação, nunca em lote
silencioso. Estratégia barata: prototipar em 480p, re-renderizar só o aprovado em 720p.

**Stack e comandos reais:**
```bash
cd ~/workspace/<seu-projeto>/
node wan.js t2v --prompt "..." --dry-run        # valida payload, NÃO chama a API
node wan.js t2v --prompt "..." --aspect 9:16 --resolution 480p --out out/clipe1.mp4
node wan.js i2v --image capa.png --prompt "..." --out out/clipe2.mp4
```
Modelos: `wan-video/wan-2.2-t2v-fast` e `wan-video/wan-2.2-i2v-fast`. O script cria a
prediction, faz poll até concluir e baixa o MP4. Chave lida de `REPLICATE_API_TOKEN`
no ambiente (o o usuário cola na página segura do Muse; nunca hardcoded, nunca no chat,
nunca impressa). **Estado: cliente pronto e dry-run provado; geração real aguarda a
chave + primeiro sim de orçamento.**

**Chamar:** "WAN: gato gigante andando em sua cidade" · "WAN i2v: anima essa capa" ·
"Animation Studio: clipe fotorrealista de [cena] no Wan".

## Como chamar no chat (qualquer agente, a qualquer momento)

Três jeitos, todos funcionam:
1. **Pelo estúdio** (o Diretor escolhe o agente): "Animation Studio: faz um reel do preço caindo" · "Estúdio: anima a órbita da Lua pro próximo Universo"
2. **Pelo nome do agente**: "RÉMIO, reel de oferta da pizzaria" · "PI, anima essa onda" · "GRAVIDADE, chuva de gemas" · "WAN: gato gigante em sua cidade" · "RABISCO, quadro branco dessa explicação"
3. **Pela ferramenta**: "faz no Remotion..." · "usa o Matter.js pra..." — o Diretor traduz pro agente certo.

Exemplos por frente: "Estúdio: capa animada do Mistérios ep.12" · "RÉMIO: 10 reels, um por nicho, trocando nome e preço" · "VETOR: diagrama acompanhando essa narração" · "ESCULTOR: produto 3D girando com luz de estúdio" · "SPRITE: confete na tela de vitória do Seu Jogo".

## Skills ligadas (referenciar, não duplicar)

- `narrated_short_video_production` — roteiro, voz, legenda, gate de áudio e publicação dos episódios.
- `muse_3d_motion_engineering` — animação **em site** (scroll/hover/WebGL); o estúdio faz **vídeo renderizado**.
- `mente_magna_series` — identidade, gancho e pauta de cada série.
- `engineering_master_ai` — missão grande entra pelo Chief Engineer; o Diretor do Estúdio é o Chief da animação.
