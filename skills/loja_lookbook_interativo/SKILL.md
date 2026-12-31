---
name: loja_lookbook_interativo
description: Loja minimalista interativa em dois módulos do mesmo modelo — Módulo 1 Try the Look (carrossel de looks com painel de peças, pins e roda de produto) e Módulo 2 Arara (peças penduradas em cabides com foco deslizante, frente/costas e cores). Use quando o o usuário pedir site de loja de moda/streetwear nesse modelo dos vídeos de referência. Faz SÓ esse modelo; não é loja genérica.
---

# Loja Lookbook Interativa

Modelo único de loja de moda minimalista interativa, aprendido dos vídeos
de referência do usuário (2026-12-26). Dois módulos variantes do mesmo
modelo — escolher um por site (ou combinar: arara como catálogo, look
como vitrine de conjunto):

- **Módulo 1 — Try the Look**: quando o cliente vende **look completo
  com modelo** (conjunto de peças vestidas). Carrossel de looks +
  painel de peças + pins + roda de produto + modal.
- **Módulo 2 — Arara**: quando o cliente vende **peças avulsas de
  catálogo** (streetwear, camisetas, moletons). Peças penduradas em
  cabides numa barra, foco deslizante, vista isolada frente/costas.

## Regras visuais (os dois módulos)

- Fundo branco/off-white (Módulo 1) ou cinza-azulado claro de parede
  lisa (Módulo 2). Linhas finas de 1px, muito respiro, nada de caixa
  pesada, sombra só suave e projetada.
- Tipografia preta grande e fina nos títulos; rótulos pequenos em
  caixa alta com letter-spacing. Preço sempre visível e legível.
- Profundidade por **blur + opacity + escala**: o item em foco é
  maior e nítido; os vizinhos menores, desfocados e esmaecidos.
- Movimento com easing suave (cubic-bezier longo), parallax leve,
  transição de troca com blur/morph rápido. Nada pula, nada pisca.
- Sem emoji como elemento visual. Ícone é texto, linha ou SVG fino.
- Celular fraco: reduzir blur, partículas e qualidade de imagem sem
  desligar a interação nem mostrar UI técnica ao cliente.

## Módulo 1 — Try the Look (estrutura obrigatória)

1. **Seção "Try the Look."** — carrossel horizontal de looks (modelo
   de corpo inteiro recortado). Central nítido e maior; laterais
   menores com blur e opacity. Cursor vira círculo "VIEW" sobre o
   look. Rodapé da seção: setas, régua de progresso `01–06` e nome do
   look ativo (ex.: "03 Gallery Opening").
2. **Painel lateral direito fixo "In this look"** — lista as peças do
   look ativo (miniatura, nome, preço, botão `+`), sincronizado com o
   carrossel. Embaixo: "Complete the look — Bundle all N and save
   X%", total riscado, total com desconto e botão preto
   "Add full look to bag →".
3. **Look isolado** — clique abre o look sozinho, outros modelos
   viram fantasmas claros ao fundo, título "LOOK 02 / Nome", **pins
   numerados** sobre as peças no corpo, texto "TAP A DOT TO SHOP THE
   PIECE", X para fechar. Painel lateral continua sincronizado;
   tocar num pin destaca a peça no painel.
4. **Roda de produto** — produto (ex.: tênis) flutuando em arco
   diagonal, tamanho e blur variando com a distância do centro.
   Nome gigante à esquerda com preço e "View details →", contador
   `02 / 07`, grade de tamanhos à direita, barra "DRAG THE WHEEL"
   embaixo. Arrastar gira a roda e troca o produto com transição
   suave, com snap no item.
5. **Modal de produto** — produto grande flutuando com sombra suave,
   nome/preço à direita, grade de tamanhos selecionável (selecionado
   fica preto), botão "Select a size" que vira "Add to bag" só após
   escolher, miniaturas embaixo à esquerda, setas e contador,
   "View full details →", "Close X".
6. **Seção editorial** — palavra gigante (ex.: "OBSESSED.") com texto
   pequeno e imagem cinematográfica escura embaixo. Fecha a página
   com respiro, sem poluição.

### Bundle (cálculo obrigatório)

- Total = soma dos preços reais das peças do look.
- Desconto do bundle (padrão 10%, confirmado com o cliente) aplicado
  sobre o total; mostrar total riscado e total final lado a lado.
- Arredondar para 2 casas na moeda do cliente. Nunca inventar preço,
  peça ou desconto: sem dado do cliente, perguntar ou deixar o campo
  marcado como pendente, nunca preencher com número plausível.

## Módulo 2 — Arara interativa (estrutura obrigatória)

1. **Tela principal** — barra metálica fina horizontal (a arara) com
   as peças penduradas em cabides, lado a lado. Peça em foco vem
   para a frente, maior e nítida; as outras menores atrás, com blur
   leve. Embaixo, nome da peça em foco em texto pequeno e botão pill
   "SEE AVAILABILITY".
2. **Topo e rodapé** — "ABOUT" à esquerda, logo da marca no centro,
   "CONTACT" à direita. Rodapé: faixa **marquee verde neon** rolando
   sem parar com texto repetido da marca (ex.: "NEW DROPS • IT'S US,
   NEVER THEM •"). O texto do marquee é da marca do cliente, nunca
   inventado.
3. **Navegação** — mouse, scroll, setas, arrastar e swipe deslizam o
   foco de peça em peça ao longo da arara; a focada cresce e vem
   para a frente, o nome embaixo atualiza junto.
4. **Vista isolada** — clique abre a peça grande no cabide no centro,
   sombra suave projetada na parede, nome em caixa alta embaixo,
   toggle pill **"FRONT / BACK"** que vira a peça (foto das costas
   real do cliente), link "SEE AVAILABILITY ↗", setas circulares
   laterais para trocar de peça, "CLOSE X" no canto superior
   direito. Fechar volta para a arara **no mesmo ponto** de foco.
5. **Cores** — variações como mini-peças penduradas em fio ao lado da
   peça principal (etiqueta em forma de camiseta pequena na cor);
   clicar troca a cor da peça principal com transição suave.

## Dados de entrada necessários

- Módulo 1: fotos **recortadas** (fundo transparente) dos modelos de
  corpo inteiro por look; foto recortada de cada peça; nome e preço
  reais de cada peça; posição aproximada de cada peça no corpo
  (para os pins); produtos da roda com foto recortada, preço e
  grade de tamanhos real; desconto do bundle confirmado.
- Módulo 2: foto recortada de cada peça no cabide, frente **e**
  costas; cores disponíveis por peça com foto ou cor exata; nome
  real das peças; logo e texto do marquee da marca.
- Sem foto recortada, o demo usa figura desenhada em SVG só como
  marcação de posição — site de cliente nunca vai ao ar com desenho
  no lugar da peça real sem o o usuário aprovar.

## Mobile

- Painel "In this look" vira gaveta inferior recolhível; carrossel e
  arara respondem a swipe; roda gira com arrastar do dedo; pins e
  mini-peças de cor com alvo de toque de no mínimo 40px.
- Título gigante reduz sem cortar; marquee continua; nada de scroll
  horizontal da página.

## Acessibilidade básica

- Todo controle é botão de verdade com rótulo; foco visível;
  setas do teclado navegam carrossel, arara, roda e modal; Esc
  fecha look isolado, vista isolada e modal.
- `alt` descritivo nas fotos; contraste do texto pequeno conferido;
  respeitar `prefers-reduced-motion` reduzindo parallax e marquee.

## O que NÃO fazer

- Não virar loja genérica: nada de grade de cards comum, banner
  promocional, selo gritando ou home de marketplace.
- Sem emoji como experiência, sem imagem estática chamada de
  interativa: carrossel, pins, roda, arara e toggle funcionam de
  verdade ou não entram.
- Nunca inventar preço, peça, tamanho, cor, desconto ou texto da
  marca do cliente.
- Não publicar, não gastar e não mexer em site existente sem o sim
  do usuário. Demo local primeiro, prova no celular dele depois.

## Fontes de referência (ecossistema do padrão)

Quatro fontes que o o usuário mostrou em 2026-12-26 e que alimentam
este modelo. Regra geral: **referência é especificação de estrutura
e movimento, não cópia** — identidade, textos, preços e produtos
são sempre do cliente; conferir termos/licença antes de reutilizar
qualquer asset de terceiro; nada pago sem o sim do usuário.

1. **skills.sh** — catálogo de skills de design/UI para agentes
   (ex.: `frontend-design` da Anthropic, `web-design-guidelines` da
   Vercel, `canvas-design`). Uso: consultar/instalar skill de design
   quando o projeto pedir, **sempre lendo o conteúdo antes de
   aplicar**; nunca instalar código de terceiro sem revisar.
2. **getdesign.md** — biblioteca de `DESIGN.md` (arquivo de
   referência visual: cores, tipografia, espaçamento, componentes)
   de ~500 marcas (Apple, PayPal etc.). Uso: quando o o usuário ou o
   cliente quiser o estilo de uma marca conhecida, baixar o
   `DESIGN.md` correspondente e seguir como sistema visual do
   projeto, adaptando ao cliente — sem copiar marca/logo alheios.
3. **21st.dev** — biblioteca de ~12 mil componentes prontos
   (dashboards, heroes, cards) com prompt copiável. Uso: referência
   de componente e estrutura; adaptar ao nosso código, não colar
   cegamente.
4. **motionsites.ai** — galeria de sites animados por categoria
   (Food & Drink, Portfolios, Stores & Fashion, 3D & Interactive…)
   com o prompt de cada site; é de lá que vieram os dois modelos
   desta skill (Outfit Carousel = Módulo 1 Try the Look; clothing
   rail = Módulo 2 arara). Freemium. Uso: **fonte principal de
   modelos de movimento**; ao receber referência de lá, extrair
   estrutura/movimento e reconstruir com identidade e dados do
   cliente, nunca copiar texto/marca do exemplo.

## Demo de referência

- `~/workspace/<seu-projeto>/` — Módulo 1 completo
  (carrossel, painel com bundle calculado, pins, roda arrastável,
  modal, editorial) com figuras e tênis desenhados em SVG marcando
  onde entram as fotos recortadas reais.
- `~/workspace/<seu-projeto>/` — Módulo 2 (arara com foco
  deslizante, vista isolada frente/costas, mini-peças de cor,
  marquee verde), ligado a partir do index.

## Desintegração/reconstrução da peça (obrigatório — pedido dele)

Ordem do usuário em 2026-12-31: "desintegrar o pigmento da roupa
depois reconstruir tudo com movimento". Parte do modelo:

- Nas transições — trocar de peça na arara, trocar cor, virar
  frente/costas, abrir a vista isolada, entrar na arara — a peça
  se reconstrói a partir de partículas amostradas da própria
  imagem (foto do cliente ou desenho), cor/pigmento real de cada
  ponto, varredura com atraso. `tecido.reconstruir()` /
  `tecido.desintegrar()` dentro de `aplicarTecido`.
- Depois de reconstruída, estado vivo é o tecido em faixas
  dobrando/balançando ao arrastar. Desintegração é a transição,
  tecido é a peça viva. Nada de peça dura nem cartão chapado:
  foto entra pendurada (gancho/cabide desenhado + sombra).
- Performance: teto de partículas por aparelho (fraco ~1100,
  normal ~2600), reduced motion pula o efeito. Falha em qualquer
  etapa = peça normal visível.
- **Peça NUNCA some (bug da arara vazia, 2026-12-31):** esconder o
  svg original antes de clonar pra rasterizar fazia o clone herdar
  `visibility:hidden` (raster transparente) e `offsetWidth` de SVG
  é `undefined` (canvas nunca dimensionava). Regras: clone sem a
  ocultação; tamanho via `getComputedStyle`; vigia que devolve o
  original visível se o canvas não desenhar pixel de verdade em
  poucos segundos. Sem caminho com original oculto + canvas vazio.

## Física da interação (obrigatório — igual ao vídeo)

Correção do usuário em 2026-12-26: "A interação não está como do
vídeo... Ficar igual, cara." Interação em degraus (clique de seta,
swipe que pula um item, transição CSS entre índices) **não basta**
e é considerada errada neste modelo. O padrão obrigatório:

1. **Arrasto 1:1 contínuo** — pointer events (mouse e toque), a
   posição é um número contínuo (float), não índice inteiro. O item
   segue o dedo/mouse sem atraso de transição.
2. **Momento + snap elástico** — ao soltar, a velocidade do gesto
   projeta onde pararia e assenta no item mais próximo com mola
   (spring levemente subamortecida), via `requestAnimationFrame`
   com integração por `dt`. Nas bordas, resistência de borracha.
3. **Profundidade contínua** — escala, blur e opacity são função
   contínua da distância ao centro, nunca degraus por índice.
   Nome, painel, régua e contador trocam ao cruzar o centro; a
   régua de progresso anda contínua com o dedo.
4. **Balanço pendular na arara** — cada peça gira com
   `transform-origin` no gancho do cabide; o ângulo responde à
   velocidade e à aceleração do arrasto (inércia), com atraso dos
   vizinhos e amortecimento até parar. Mini-peças de cor na vista
   isolada balançam no fio. Roupa parada e rígida está errada.
5. **Cursor "VIEW"** — círculo seguindo o mouse com atraso suave
   (lerp), só no desktop e sobre o look.
6. **Roda de produto** — mesmo arrasto físico em arco diagonal:
   tamanho/blur contínuos, momento, snap, nome/preço do central.
7. **Clique x arrasto** — arrastar não abre nada ao soltar; toque
   curto no item central abre (look isolado/peça/modal), toque num
   vizinho desliza até ele. Setas e teclado usam a mesma mola.
8. **Celular fraco** — reduz o blur (fator ~0,35), nunca desliga
   arrasto, momento ou balanço. `prefers-reduced-motion` reduz
   balanço e overshoot, mantendo o arrasto direto.
9. **Tecido deformando em faixas (obrigatório)** — correção do
   o usuário testando no celular em 2026-12-26: "quando eu mexo a
   roupa, a roupa fica dura... parece como se ela fosse uma roupa
   real em movimento". Peça girando rígida como placa é **erro**
   neste modelo, mesmo com balanço pendular. A roupa tem que
   dobrar e ondular como pano: renderizar cada peça — desenho SVG
   **ou foto real do cliente** — fatiada em faixas horizontais em
   canvas (20 faixas; 12 em celular fraco), cada faixa com mola
   própria e deslocamento horizontal seguindo onda com atraso de
   fase crescente conforme a altura: topo preso no cabide quase
   não move (~0), barra balança mais e por último. O drive vem da
   velocidade + aceleração do arrasto: arrastar rápido faz o
   tecido arrastar atrás (lag), formar curva em S e assentar
   ondulando até parar, com sombra de dobra sutil por faixa e
   sombra da peça acompanhando. Vale na arara, na vista isolada
   (impulso ao virar frente/costas, brisa leve) e, mais contido,
   na figura do Try the Look. Performance: um
   `requestAnimationFrame` só (o do arrasto), deformar só peças
   perto do foco (distantes simples), celular fraco reduz faixas
   e blur — **nunca** desliga a deformação.

## Agente Lookbook (ideia → site → link)

- `~/workspace/<seu-projeto>/`: a pessoa descreve a loja,
  escolhe o módulo e o site nasce na hora nos dois modelos acima,
  com link compartilhável (dados no hash), edição rápida e botão
  de pedido no WhatsApp. Entra no painel do Web Builder com botão
  próprio, sem mexer no resto do painel.
- **Foto: câmera OU galeria, opções explícitas** (pedido dele em
  2026-12-31): na tela do agente, no editor e por produto, dois
  botões lado a lado — "📷 Fotografar" (`capture="environment"`) e
  "🖼️ Enviar da galeria" (input `accept="image/*"` **sem** capture,
  `multiple` onde couber). Nunca depender do comportamento do
  `capture` pra galeria aparecer. As duas entradas caem no MESMO
  fluxo `receberFotos`: tratamento no aparelho, antes/depois,
  análise IA com fallback local, peça pendurada com tecido e
  desintegração. Editor é painel funcional: o reveal da camada de
  efeitos nunca pode esconder ele (`#editor .fx-revelar` forçado
  visível — bug achado em 2026-12-31).
- **Foto com câmera + IA**: fotografar o produto trata a foto no
  aparelho (recorte 4:5, realce, lado maior 1080px) e chama a IA
  de visão no servidor — `POST
  https://seu-worker.workers.dev com
  `{imagem_base64, contexto_loja}`, sem chave na página, CORS só
  para o domínio do Web Builder; volta `{ok, produto, categoria,
  cor, material, nome_sugerido, descricao, confianca}` e preenche
  o produto automaticamente (editável), com estado "analisando…"
  e fallback honesto para a análise local se a IA falhar.
- Limite que continua: foto não cabe no link (hash); quem recebe o
  link vê nome/preços e figuras de marcação até existir servidor
  de imagens. Figura desenhada nunca é apresentada como foto real.

## Recorte só da peça + giro 360 + plataforma universal (2026-12-31)

- **Recorte automático no aparelho**: foto (câmera/galeria) passa por
  segmentação de roupas SegFormer clothes quantizado
  (`Xenova/segformer_b0_clothes`, q8 ~4,4 MB) via Transformers.js
  3.5.2 (CDN jsdelivr, import dinâmico preguiçoso, cache após a 1ª
  foto; 1ª foto baixa ~9 MB comprimidos). Mantém só classes de peça
  (Upper-clothes/Pants/Skirt/Dress/Belt/Scarf/Hat/Bag/Shoes), exclui
  pessoa (Face/Hair/braços/pernas) e fundo, limpa farelo por
  componentes conectados, alfa sem halo, caixa da peça + respiro,
  WebP/PNG transparente. Reserva: flood fill de fundo uniforme.
  Se tudo falhar: foto inteira pendurada + aviso — **peça nunca some**.
  Antes/depois mostra recorte sobre xadrez com etapas visíveis
  (✂️ Recortando → 🤖 Identificando → ✨ Reconstruindo) e botão
  "usar a foto inteira" alternável.
- **Identificação em paralelo**: IA de visão começa assim que a cópia
  leve (1024px) existe, junto com o recorte; nome/categoria/cor/
  material/descrição aplicados sozinhos (correção tardia se usar
  antes). "Peça nova" só se tudo falhar.
- **Resolução**: mantém a da foto até 3200px lado maior (2048 em
  aparelho fraco), realce de nitidez ciente do alfa. 4K real só se a
  foto tiver; ampliar não inventa malha — dizer isso.
- **Peça solta balançando**: recortada entra sem cartão, proporção
  real, gancho/cabide + sombra, tecido em faixas e desintegração em
  partículas só onde há peça. **Brisa visível parado**: foco balança
  sozinho (~1,9°), vizinhas menos; pausa com aba oculta/isolada
  aberta/reduced-motion.
- **Giro 360 + zoom na isolada**: arrasto horizontal gira contínuo
  com inércia (0,45°/px), frente→lado→costas; duas faces com troca
  por ângulo em `aplicarGiro` (sem backface-visibility — fura com
  canvas; filter no pai achata preserve-3d — luz vai em cada face);
  costas reais se houver `fotoCostas` (2ª foto mandada direto pra
  peça que já tem frente entra como costas), senão frente espelhada;
  pinça/botões +/−/1:1/toque duplo/roda = zoom 1–4×; arrasto com
  zoom move; fechar volta à arara no mesmo ponto. Limite honesto:
  giro simulado de foto 2D, não modelo 3D escaneado.
- **Construtor universal (Missão Master Fase 2)**: descrição →
  segmento (moda, calçados, cosméticos, eletrônicos, móveis,
  mercado, restaurante/delivery, joalheria, artesanal, autopeças,
  construção, pet, papelaria, digital) + estilo (minimalista,
  luxuoso, editorial, futurista, tecnológico, industrial, orgânico,
  moderno, premium, comercial). Moda = Try the Look/Arara; demais =
  Catálogo universal (busca, categorias, grade premium, carrinho
  persistente no aparelho, cupom do lojista, entrega/retirada,
  pedido local + WhatsApp). Exemplos marcados "exemplo, edite".
  Loja salva no aparelho (localStorage) com botão "Continuar minha
  loja"; link público continua hash (fotos fora do link).
- **Dois endereços, mesma versão**: domínio
  seu-dominio.com.br/agente-lookbook.html e Cloudflare
  Worker `lookbook` (efeitos embutidos/servidos junto, anti-cache).
  CORS do `lookbook-ia` aceita as duas origens, mantendo travas.
- **Fases 4–8**: auditoria e arquitetura em
  `~/workspace/<seu-projeto>/`; migrations
  Supabase prontas e NÃO aplicadas em
  `~/workspace/<seu-projeto>/` (conector só
  SELECT; DDL exige backup + revisão RLS + decisão dele). Planos
  Gratuito/Inicial/Profissional/Premium sem cobrança; Mercado Pago
  com webhook autenticado + idempotência quando ele autorizar;
  nunca simular pagamento aprovado.

## Motor universal + publicação real (31/12/2026)
- Pedido em linguagem natural -> plano (tipo/módulos) -> aplicação: loja, supermercado (departamentos/estoque/entrega), restaurante, catálogo, marketplace, reservas (calendário/horários/clientes/painel). IA /planejar no Worker lookbook-ia com fallback de regras locais DECLARADO na tela (fonte do plano).
- Publicação real: Worker `lookbook-lojas` + D1 `lookbook-lojas` (lojas/fotos/pedidos), endereço `seu-worker.workers.dev/loja/<slug>`, senha do lojista com hash+salt, painel de pedidos/reservas com senha, estoque decrementa no pedido, fotos publicadas na tabela fotos (nunca demo no lugar da real). Republicar com a mesma senha atualiza a loja no ar. Supabase segue diretriz de banco; migrations desenhadas, migração documentada.
- Recorte: pré-carga do SegFormer ao abrir (1 thread), reserva flood+pele+corte nos ombros entrega só o pano em foto de modelo com fundo liso; se pessoa sobrar, avisa e oferece tentar de novo — nunca finge recorte. Isolada: peça centrada, UI em fluxo sem sobreposição.

## REVERSÃO — só roupas e calçados (ordem do usuário, 31/12/2026)

- o usuário rejeitou a cara universal: "Ficou feio assim, deixe do jeito
  que estava, só para pessoa que vende roupas e calçados, a criação
  tem que ficar como te falei". **Escopo do Agente Lookbook = roupas
  e calçados**, nos dois módulos dos vídeos: Try the Look (looks +
  **roda de tênis** com tamanhos 34–44, arrasto em arco, clique abre
  isolada 360/zoom) e Arara (peças no cabide balançando).
- Tela inicial volta ao jeito anterior: descreva sua loja → escolha
  Try the Look ou Arara → prévia. **Sem** botão de catálogo universal,
  sem seletor de segmento/estilo/cupom no editor, sem plano do motor
  na tela, sem supermercado/reservas/cosméticos etc. na criação.
  Geração força segmento moda ou calçados (padrão: roupas + tênis na
  mesma loja; só calçados quando a descrição é só de calçado);
  tamanhos P–GG pra roupa, 34–44 pra calçado, visíveis no painel e
  na roda, tamanho escolhido vai na mensagem do WhatsApp.
- **Motor universal/catálogo/reservas: ESTACIONADO** no código
  (desligado da experiência, render cai pra look/arara), documentado
  aqui e na auditoria. **Não reativar sem ele pedir.** As 3 lojas de
  teste publicadas ficam no ar marcadas como teste, fora da vitrine.
- O que **não** voltou atrás: recorte só-pano sem pessoa, isolada
  centrada sem sobreposição, nome comercial certo, peça nunca some,
  desintegração/reconstrução, brisa, giro 360, zoom na malha,
  câmera/galeria, identificação automática e **publicação real**
  (botão discreto "Publicar minha loja" no editor, endereço público,
  fotos persistidas, painel com senha). Dois endereços em sincronia:
  domínio + seu-worker.workers.dev.
