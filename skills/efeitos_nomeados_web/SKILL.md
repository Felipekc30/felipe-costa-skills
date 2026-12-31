---
name: efeitos_nomeados_web
description: Catálogo de efeitos de site chamáveis PELO NOME (vista explodida, antes e depois, modo lanterna, distorção líquida, botão venom, vidro estilhaçado, rastro de fotos, retrato de partículas, scroll que enche, paralaxe 3D, cursor líquido, carrossel cilindro, giro 3D do produto, objeto com inércia, túnel hiperspaço, scroll gênio, revelar clip, fundo de partículas) + micro-UX sem cara de IA + bibliotecas front-end sem CDN (scroll manteiga tipo Lenis, revelar texto tipo GSAP, kit de componentes tipo OriginKit/DaisyUI) + stack feijão com arroz mapeada pra stack grátis do usuário (Supabase/Cloudflare/Mercado Pago/Vercel). Use quando o o usuário pedir um efeito pelo nome, turbinar prévia/site do Web Builder, ou diferenciar nicho/segmento na criação. Implementação viva em efeitos-nomeados.js/css no seu-dominio.com.br.
---

# Efeitos Nomeados Web — peça pelo nome, a IA faz

Aprendido dos 5 vídeos de referência do usuário em 2026-12-30 (frames +
áudio transcritos; todos decodificaram inteiros):
1. **10 barras de menu que não parecem feitas por IA** (@jorgedaweb, 44s)
2. **20 coisas que todo sistema precisa ter** (@jorgedaweb, 44s)
3. **10 detalhes de design** (@jorgedaweb, 76s)
4. **9 regras pro app PARECER rápido** (@zeusporai, 49s)
5. **+10 efeitos de site que a IA só faz se você pedir pelo NOME — parte 2**
   (@hally_silvaa, 40s)

Leva 2, mesma noite (frames + áudio; o vídeo 3 veio **sem faixa de
áudio**, aprendido pelos frames/legendas na tela):
6. **Bibliotecas front-end, dia 1** (@kevin.snippet, 46s, inglês):
   Lenis (scroll manteiga), GSAP (animação: scroll, texto, imagem, UI),
   React Bits (componentes copiar-colar).
7. **Sites que mudaram minha vida de vibe coder** (@kevin.snippet, 33s):
   fundo de partículas animado copiar-customizar, OriginKit
   (componentes prontos pra produção), DaisyUI (componentes+temas
   sobre Tailwind).
8. **10 efeitos de site que não têm cara de IA** (@talescavalcanti.ia,
   71s, sem áudio): liquid cursor reveal, 3D page flythrough, object
   click momentum, particle disintegration, genie scroll, 3D product
   flip, hyperspace tunnel, clip-path reveal, cylinder carousel,
   agentic build.
9. **O feijão com arroz do app — 8 ferramentas** (@jorgedaweb, 30s):
   Neon banco, Claude programar, Cloudflare no ar, Cloudflare
   servidor, Stripe/AbacatePay receber, ElevenLabs voz IA, Sentry
   avisar erro, PostHog ver quem usa (grava a tela).

**Decisão de arquitetura:** skill nova (esta) em vez de inchar a
`muse_3d_motion_engineering`, porque o poder aqui é o **catálogo chamável
pelo nome** — o usuário ou o cliente pede "modo lanterna" e o efeito entra
pronto, sem redesenhar nada. As skills `web_builder_criacao` e
`muse_3d_motion_engineering` apontam pra cá; a implementação viva é
`efeitos-nomeados.js` + `efeitos-nomeados.css` em
`~/workspace/<seu-projeto>/` (prévia + site do cliente),
com API `WBEfeitos.montar(stage, "nome-do-efeito", [imgs])` e
`WBEfeitos.assinatura` (efeito-assinatura por nicho). Lab testável em
`lab/index.html` nesta pasta.

## Regras duras do usuário (valem em todo efeito)

- Celular fraco **reduz qualidade** (menos partículas/rastro, sem blur
  pesado), **nunca desliga** a experiência nem mostra UI técnica/desculpa.
- Emoji girando proibido como experiência principal; nunca imagem
  estática chamada de 3D; efeito real, visível no toque/scroll.
- Referência é especificação de estrutura/movimento — sem copiar marca,
  texto ou asset do exemplo. Foto/preço/produto são do cliente; nunca
  inventar. Nada pago sem o sim dele.
- Layout aprovado (Restaurante Exemplo) não se refaz; plano/preço é promessa
  igual em home, prévia, pedido e painel. Efeito entra na camada
  visual; pedido/pagamento/painel intocados.
- Backup antes de mexer; publicar só pelo `deploy-site.py` depois de
  testar local (sintaxe, HTTP 200) e conferir as URLs ao vivo.
- Não chamar de "igual ao vídeo"/"pronto" por teste em código: a
  confirmação final é ele tocando/arrastando no celular dele.

## Os 10 efeitos pelo nome (vídeo 5)

Para cada um: **nome exato pra pedir** · o que faz · nicho · técnica ·
custo · fallback celular fraco. Todos implementados em
`efeitos-nomeados.js` (chave entre parênteses).

1. **Vista explodida** (`vista-explodida`) — produto se desmonta em
   camadas enquanto rola. Nichos: hamburgueria (camadas do burger),
   oficina (motor aberto = diagnóstico transparente), academia.
   Técnica: 3 camadas absolutas, transform por progresso de scroll
   (rAF). Custo: baixo. Fraco: mesmo efeito, sem sombra pesada.
2. **Antes e depois no topo** (`antes-e-depois`) — arrasta a linha e o
   desenho/antes vira foto/depois. Nichos: barbearia, salão, padaria,
   imobiliária (planta→lar), serviços. Técnica: clip-path inset pela
   posição do ponteiro; "antes" com filtro grayscale/sepia quando só há
   uma foto (declarar: foto real do antes entra no site final).
   Custo: baixíssimo. Fraco: idêntico.
3. **Modo lanterna** (`modo-lanterna`) — site escuro, dedo/mouse vira
   luz. Nichos: churrascaria (brasa), bar/choperia noturna, luxo.
   Técnica: radial-gradient com máscara seguindo o ponteiro.
   Custo: baixo. Fraco: raio menor, sem backdrop-blur.
4. **Distorção líquida** (`distorcao-liquida`) — foto ondula onde o
   dedo passa. Nichos: cafeteria, acaiteria, bebidas. Técnica: SVG
   feTurbulence + feDisplacementMap animado só durante o toque.
   Custo: médio (filtro). Fraco: escala de deslocamento menor; reduced
   motion desliga a ondulação, foto continua.
5. **Botão venom** (`botao-venom`) — gosma sai do botão e segue o
   dedo/mouse. Nichos: lanchonete (molho), doceria (cobertura), CTA
   principal. Técnica: 3 blobs com perseguição elástica (lerp) atrás
   do botão; clique pulsa e abre o WhatsApp real. Custo: baixo.
   Fraco: idêntico (só transform).
6. **Vidro estilhaçado** (`vidro-estilhacado`) — tocou, a vitrine
   quebra e aparece outra foto atrás. Nichos: loja, moda, vitrine.
   Técnica: 4 cacos com clip-path polygon voando com transição.
   Custo: baixo. Fraco: idêntico.
7. **Rastro de fotos** (`rastro-de-fotos`) — onde o dedo passa, solta
   fotos que somem. Nichos: restaurante, doceria, moda, petshop.
   Técnica: spawn throttled de thumbs com animação CSS de 1,15s.
   Custo: baixo/médio. Fraco: spawn mais espaçado (170ms vs 90ms).
8. **Retrato de partículas** (`retrato-de-particulas`) — imagem feita
   de pontinhos que fogem do dedo e voltam. Nichos: farmácia, clínica,
   tech, premium. Técnica: canvas, amostragem de cor da foto real,
   física simples (fuga + mola), só anima com movimento/visível.
   Custo: o mais alto dos 10. Fraco: passo maior (13px vs 9px =
   ~40% menos pontos). CORS bloqueado → pontos brancos, nunca quebra.
9. **Scroll que enche** (`scroll-que-enche`) — rola e a página enche
   igual um copo, com % ao vivo. Nichos: pizzaria (queijo), choperia
   (copo), acaiteria (tigela), marmita, mercado (carrinho).
   Técnica: altura do líquido = progresso de scroll do contêiner,
   onda no topo. Custo: baixíssimo. Fraco: idêntico.
10. **Paralaxe 3D** (`paralaxe-3d`) — foto plana ganha profundidade e
    sai da moldura. Nichos: sushi, outro, produto premium. Técnica:
    perspective + rotateX/Y pelo ponteiro, frente em translateZ.
    Custo: baixo. Fraco: idêntico.

**Assinatura por nicho (25 nichos da prévia, já no ar):** cada nicho
tem UM efeito-assinatura com título/texto/cor próprios na seção logo
depois do hero da prévia e do site do cliente — mapa completo em
`WBEfeitos.assinatura`. Nível convencional (plano sem premium) troca
efeito pesado (partículas/líquida/vidro) por paralaxe 3D, a versão
segura; plano/preço não mudam.

## Leva 2 — efeitos novos pelo nome (vídeos 6–8)

Sem biblioteca externa/CDN (nada pago, nada pra quebrar offline):
tudo reimplementado leve em JS/CSS puro nos mesmos dois arquivos.
Catálogo agora com **18 efeitos**; lab atualizado (lista automática
de `WBEfeitos.nomes`).

11. **Cursor líquido** (`cursor-liquido`, liquid cursor reveal) —
    bolha líquida segue o dedo com atraso elástico e revela a segunda
    foto. Nichos: moda, salão, premium. Técnica: clip-path circle com
    lerp + raio cresce com a velocidade. Custo baixo; fraco raio menor.
12. **Carrossel cilindro** (`carrossel-cilindro`, cylinder carousel) —
    fotos num cilindro 3D, arrasta e gira com inércia, gira sozinho
    devagar. **Assinatura nova da moda.** Técnica: preserve-3d +
    rotateY/translateZ. Custo médio; fraco raio menor.
13. **Giro 3D do produto** (`giro-3d-produto`, 3D product flip) —
    produto gira 360° no scroll, frente e verso. **Assinatura nova
    do sushi.** Custo baixo; fraco idêntico (só transform).
14. **Objeto com inércia** (`objeto-com-inercia`, object click
    momentum) — arrasta o card, solta, desliza e volta elástico.
    **Assinatura nova da academia.** Técnica: física mola+atrito.
    Custo baixíssimo.
15. **Túnel hiperspaço** (`tunel-hiperspaco`, hyperspace tunnel) —
    anéis de foto voando em direção ao visitante. Nichos: lançamento,
    premium, outro. Custo médio (animação CSS); fraco menos anéis;
    reduced motion para.
16. **Scroll gênio** (`scroll-genio`, genie scroll) — foto estica
    conforme a velocidade do scroll e volta. Custo baixíssimo.
17. **Revelar clip** (`revelar-clip`, clip-path reveal) — toque abre
    a foto num círculo a partir do dedo. Custo baixíssimo.
18. **Fundo de partículas** (`fundo-de-particulas`, vídeo 7) —
    pontinhos ligados por linhas, fogem do dedo. **Assinatura nova
    do outro.** Custo médio; fraco 34 pontos (vs 64), para fora da tela.

19. **Desintegração em partículas** (`desintegracao-particulas`,
    particle disintegration, vídeo 8) — a imagem se desfaz no
    pigmento dela e se reconstrói com movimento: partículas
    amostradas da própria imagem em canvas, cor real de cada
    ponto, varredura com atraso por coluna. **Implementado em
    2026-12-31 no Lookbook** (pedido do usuário pelo nome: "desintegrar
    o pigmento da roupa depois reconstruir tudo com movimento"):
    transições da peça na arara/isolada; depois de reconstruída, o
    tecido em faixas segue dobrando ao arrastar. Teto de partículas
    por aparelho (fraco ~1100, normal ~2600), reduced motion pula,
    falha = imagem normal visível, nunca some.

**Só documentados, não implementados (pesados pra prévia/celular
fraco):** 3D page flythrough (voar pela página em WebGL),
agentic build (página se montando — é o próprio agente
de criação do Web Builder, não efeito de vitrine). Pedir pelo nome
= implementar sob medida com orçamento de performance, não fingir.

**Bibliotecas (vídeo 6) sem CDN:** Lenis → **scroll manteiga**
próprio (inércia lerp só com mouse/trackpad; toque e celular fraco
ficam no scroll nativo, nunca sequestra o gesto). GSAP → **revelar
texto por palavra** no título do hero + revelar com máscara/stagger
que já existiam. React Bits/OriginKit/DaisyUI (vídeos 6–7) → **kit
de componentes** em CSS puro (`.fx-btn`, `.fx-badge`, `.fx-card`,
tema pela cor do nicho via `--fx-cor`) + **esqueleto** enquanto a
foto carrega. Regra: biblioteca nova só entra se for grátis, sem
conta, e o equivalente leve não resolver — e com o sim do usuário.

## Feijão com arroz do app (vídeo 9) — stack dele, R$ 0

Nenhuma conta nova nem ferramenta paga: cada item mapeado pra stack
que o o usuário já tem. O que não tem equivalente ligado fica como
gancho documentado, desligado, sem fingir que está ligado.

| Vídeo | Stack do usuário | Estado |
|---|---|---|
| Neon (banco) | Supabase principal (Postgres+RLS) | ligado |
| Claude (programar) | Muse | ligado |
| Cloudflare (no ar) | Vercel (sites) + Cloudflare Workers | ligado |
| Cloudflare (servidor) | Workers + D1 `agentes` + vigia 15min | ligado |
| Stripe/AbacatePay (receber) | Mercado Pago (PIX/cartão, webhook) | ligado, prova de venda pendente |
| ElevenLabs (voz IA) | vozes atuais das séries/avatar | gancho: só com conta/sim dele |
| Sentry (avisar erro) | captura leve de erro JS na prévia (só no aparelho, sem dado pessoal, `WBEfeitos.erros()`) + vigia de sites | ligado local; alerta externo = gancho |
| PostHog (ver quem usa) | **não ligado**: gravar tela de visitante sem consentimento fere LGPD | gancho desligado; alternativa honesta = métrica agregada sem replay, com consentimento |

## Barras de menu sem cara de IA (vídeo 1)

1. **Encolhe ao rolar** — barra diminui quando rola (implementado:
   `.pv-head.fx-encolhido` + barra de progresso `scroll que enche`).
2. **Pílula flutuante** — menu inferior flutuante em formato de pílula.
3. **Cresce e vira menu** — botão de baixo cresce e vira grade de atalhos.
4. **Deslizar entre abas** — swipe lateral troca de aba.
5. **Ícone que anima** — ícone anima ao tocar (microinteração).
6. **Busca embaixo** — busca perto do dedão, não no topo.
7. **Menu lateral** — lateral que empurra a tela.
8. **Segurar pra atalhos** — long-press numa aba abre atalhos.
9. **Título que encolhe** — título grande encolhe e sobe pra barra.
10. **Deslizar pra voltar** — gesto de voltar de qualquer parte da tela.
Regra: menu padrão de IA (barra branca genérica) entrega o site; uma
dessas 10 já muda a cara. Na prévia: encolhe-ao-rolar + título que
encolhe + progresso já valem; pílula flutuante é a próxima candidata
pro modo cliente no celular (não mexer sem testar no aparelho dele).

## 20 coisas que todo sistema precisa ter (vídeo 2)

1. Botão que responde na hora, antes do servidor confirmar (otimista)
2. Esqueleto da página enquanto carrega (skeleton)
3. Busca que acha tudo
4. Menu do lado que nunca some
5. Tela de carregamento
6. Tela de vazio (empty state com próximo passo)
7. Salvar sozinho (autosave)
8. Esperar a digitação terminar pra só depois buscar (debounce)
9. Limite de repetição (rate limit da mesma ação)
10. Formulário que avisa o erro na hora (implementado na prévia)
11. Marcar vários itens e resolver tudo de uma vez (bulk)
12. Uma tabela pra tudo (mesmo componente em todas as telas)
13. Filtro avançado
14. Atalho de teclado
15. Plano da pessoa visível (qual plano, quanto usou)
16. Perguntar quem ela é no primeiro acesso (onboarding)
17. Página de indicação (indique e ganhe)
18. Página de erro 404 com a identidade visual
19. Funciona no celular (responsivo de verdade)
20. Confirmar pra apagar (digitar APAGAR / confirmação forte)
Uso: checklist de App Web/painel. Não prometer item que não existe;
item que falta vira pendência nomeada, não enfeite.

## 10 detalhes de design (vídeo 3)

1. **Pulsar pra confirmar** — salvou, botão pulsa (não só a palavra
   "salvo"): a pessoa percebe que deu certo. (Implementado: `.fx-pulso`
   + resposta tátil ao toque.)
2. **Expandir o cartão** — clicou, o próprio cartão cresce; não trocar
   de tela e fazer o olho perder o item.
3. **Ícone com desfoque** — ícone virando outro leva blur rapidinho na
   troca; sem isso parece bug, com isso parece transformação.
4. **Efeito elástico** — lista no fim estica um pouco e volta igual
   elástico; travar seco parece código quebrado.
5. **Revelar com máscara** — imagem revela de um lado pro outro, igual
   cortina; não só clareando. (Implementado: `.fx-revelar` clip-path.)
6. **Escurecer o fundo** — janela na frente escurece o resto; se tudo
   briga, nada chama atenção.
7. **Uso frequente sem animação** — o que a pessoa mais usa abre na
   hora; quanto mais usa, menos se mexe.
8. **Lei de Fitts** — botão importante grande e perto de onde a pessoa
   já está; pequeno e longe é difícil de acertar.
9. **Lei de Hick** — mais opções = mais demora pra escolher; corta o
   menu e deixa só o que importa.
10. **Limite de 400 ms** — clicou, a tela responde em menos de 400 ms;
    passou disso, a pessoa acha que travou.

## 9 regras pro app PARECER rápido (vídeo 4)

1. **Lei de Postel** — aceita telefone de qualquer jeito; quem arruma
   é o app. (Implementado: validação aceita formato livre, só avisa se
   faltar dígito.)
2. **Ilusão do trabalho** — em vez da rodinha, conta o que está
   acontecendo; a espera é a mesma, a pessoa gosta mais.
3. **Validação na hora** — errou o campo, avisa ali, não no final.
   (Implementado na prévia.)
4. **Revelar aos poucos** — só o principal na tela; o resto num botão
   (progressive disclosure).
5. **Tela esqueleto** — o desenho da página chega antes do conteúdo.
6. **Interface otimista** — mostra pronto agora, confirma com o
   servidor depois (com rollback honesto se falhar).
7. **Um décimo de segundo** — apertou, o botão responde em 0,1s; o
   resultado pode vir depois, o silêncio é que mata.
8. **Efeito do padrão** — a opção mais comum já vem marcada.
9. **Espera com prazo** — fala quanto falta; rodinha sem fim ninguém
   aguenta.

## Como aplicar

- **Na prévia/site do Web Builder:** já está ligado
  (`efeitos-nomeados.css/js` em `previa.html` e `site.html`, no
  `deploy-site.py`). Trocar assinatura de um nicho = editar
  `ASSINATURA` no JS e redeployar. Reage a `wb-visual`/`wb-visual-change`
  (nicho, nome, nível do plano) e ao re-render da prévia sem duplicar.
- **Site de cliente fora da prévia:** copiar os dois arquivos, incluir
  no HTML e chamar `WBEfeitos.montar(stage, "nome", [fotosReais])`, ou
  deixar a auto-integração achar `.pv-hero`/`.hero`.
- **Pedir pelo nome:** "efeito modo lanterna na barbearia" → trocar a
  assinatura do nicho ou montar avulso. Nome fora do catálogo = efeito
  novo: implementar, testar no lab, adicionar aqui com custo/fallback.
- **Testar:** `node --check`, HTTP local 200, lab com os 10 efeitos,
  URLs publicadas conferidas; sensação final só no celular do usuário.

## Padrão obrigatório em todo site/sistema web do usuário (ordem 2026-12-30)

"Use também nos sites e sistemas dos outros chats, app web ok" — a
camada segura desta skill (botão que responde/pulsa, revelar suave,
título por palavra, formulário que avisa na hora, Lei de Postel,
esqueleto, captura leve de erro só no aparelho, barra de progresso,
menu que encolhe) é **padrão obrigatório** em todo site/sistema web
novo ou atualizado dele, sem mudar função, preço, texto de venda,
login, pagamento nem botão existente (mesmo lugar/texto/função).

**Como ligar numa página nova:** incluir `efeitos-nomeados.css/js`
com `?v=<versão>` (cache-busting — celular dele não fica na versão
velha), `data-fx-pagina="home|agente|app"` no `<body>`,
`data-fx-header` no header e `data-fx-titulo` no h1. Modo página
NÃO injeta a seção-assinatura da prévia nem observa o DOM inteiro.
Stage-assinatura explícito: `<div class="fx-stage"
data-fx-stage="nome" data-fx-imgs="a.webp,b.webp">`.

**Onde já entrou (2026-12-30, v=20261230-3):** home (index),
agente-lookbook (micro-UX só na tela do agente/editor/barra; site
gerado #site intocado — tecido/câmera/IA/hash/bundle), previa +
site dos 25 nichos (botões com pulso + área de toque 44px, mesmo
lugar/texto/função), seu-sistema-juridico, seu-servico-de-video, seu-auditor,
sua-fabrica, seu-tecnoproduto, seu-tecnoproduto, seu-tecnoproduto, seu-diretorio-de-renda-admin,
seu-gateway-de-jogos.

**Aguardando a frente fechar (não mexer em construção ativa):**
Sua Escola (v3 em construção/publicação), Seu Jogo visual cinematográfico
(seu-jogo.com.br em produção pela frente dele), seu painel
(pedidos-admin, frente ativa) e demais sistemas fora do
seu-dominio.com.br (Sua Plataforma, Seu App Financeiro, Seu Publicador,
seu-diretorio-de-renda usuário, Seu Tecnoproduto de Saúde Cloudflare) — entram na próxima
rodada de cada frente, pelo mesmo padrão, sem colidir com quem
está publicando.

## Leva 3 — 6 vídeos de 2026-12-31 (01:58)

Assistidos de verdade (frames + áudio Whisper local; modelo tiny
garbla nomes, frames conferem). O 6º é o **mesmo** "feijão com
arroz do app" da leva 2 — já aprendido acima, sem novidade.

### Vídeo 10 — 10 transições sacanas que a IA só faz se pedir (@jorgedaweb, 70s)

Catálogo continua **20–29**, implementados em `efeitos-nomeados.js/css`
+ lab (lista automática). Custo baixo em todos (transform/opacity/
clip); celular fraco idêntico ou sem blur; reduced motion encurta.

20. **Brilho na borda** (`brilho-na-borda`) — carregando, a borda da
    tela acende com luz colorida tipo Siri, só na borda, girando.
    Uso: espera de IA/geração (ilusão do trabalho). Técnica:
    box-shadow inset + hue-rotate.
21. **Caminho em curva** (`caminho-em-curva`) — produto voa em curva
    pro carrinho, não reto; badge conta. Uso: adicionar ao carrinho/
    pedido. Técnica: Web Animations com ponto de controle alto.
22. **Amassa e estica** (`amassa-e-estica`, squash & stretch) —
    interruptor/botão amassa ao apertar e estica ao soltar, princípio
    clássico de animação. Técnica: scaleX/scaleY + cubic-bezier elástico.
23. **Texto que se transforma** (`texto-que-se-transforma`) — palavra
    muda com letras deslizando em cascata (Entrando… → Entrou ✓).
    Uso: estado de botão/login/salvamento.
24. **Efeito cascata** (`efeito-cascata`) — botões/itens abrem um
    depois do outro, não todos de uma vez. Uso: menu, lista, grade.
    Técnica: transition-delay escalonado (70ms).
25. **Gênio pro botão** (`genio-pro-botao`) — cartão/foto é sugado pra
    dentro do botão ao guardar/minimizar (irmão do scroll gênio, nº 16,
    que é por velocidade de scroll). Técnica: scale com origem na base
    + border-radius virando funil.
26. **Troca de ícone** (`troca-de-icone`) — ícone desfoca e vira outro
    (☰ → ✕); sem blur parece bug, com blur é transformação (liga com
    detalhe nº 3 dos 10 detalhes). Uso: menu, play/pause, olho senha.
27. **Contador odômetro** (`contador-odometro`) — número rola igual
    painel de carro, desfocando enquanto gira. Uso: preço, meta,
    contador de vagas/estoque. Técnica: translateY + blur por dígito.
28. **Lupa que vira busca** (`lupa-que-vira-busca`) — lupa expande e
    vira a barra de busca (perto do dedão quando possível). Uso:
    catálogo/busca que acha tudo (20 coisas, nº 3).
29. **Rodinha que vira check** (`rodinha-que-vira-check`) — spinner
    gira e desenha o certo sozinho. Uso: confirmar pedido/pagamento
    (só depois da confirmação real — nunca simular aprovado).
    Técnica: SVG stroke-dashoffset.

**Publicação:** código + lab prontos e testados local (node --check,
HTTP 200); deploy ao vivo dos 2 arquivos aguarda janela sem frente
ativa publicando no mesmo domínio (Sua Escola/Lookbook em teste no aparelho
dele em 31/12) — publicar parcial só `efeitos-nomeados.js/css` com
versão nova anti-cache, sem tocar em função/preço/botão.

### Vídeo 11 — As 11 leis proibidas da produção de conteúdo (36s)

Conteúdo, não efeito: entra como regra de pauta na
`video_viral_engine_ai` (ponteiro lá). Resumo: 1 Espelho (seguem
quem se veem), 2 Eu futuro (prova que a vida que querem é possível),
3 Mensagem (frase clara que conecta), 4 Inimigo (inimigo comum),
5 Antes (eu passado é a melhor ferramenta), 6 Constância, 7
Polaridade (defender um lado), 8 Transformação (mostrar processo e
resultado), 9 Níveis (primeiros vídeos são ruins, passar por eles),
10 Lacuna (distância entre onde está e onde quer chegar), 11
Reincidente (mesma coisa de jeitos diferentes). Sem prometer
viralização; autonomia de cada série continua valendo.

### Vídeo 12 — Jogo de guerra: as 10 ordens (@psefvertona, 49s)

"Capricha aí não é ordem": geração procedural, displacement
(cratera), material PBR, céu HDRI, luz dinâmica, ray tracing,
partículas, luz volumétrica, camera shake, color grading. É o mesmo
método das camadas da `jogo_visual_cinematografico` (ponteiro lá) —
no navegador/celular fraco: ray tracing real não entra; equivalente
honesto é reflexo planar/bloom/grading já previstos nas camadas,
sem chamar de ray tracing o que não é.

### Vídeo 13 — 4 repositórios do GitHub viralizando (42s)

Só documentados, **nada instalado** (avaliar licença/segurança e sim
do usuário antes): **Graft** (acelerar/baratear agente de código),
**OpenMontage** (produção de vídeo por agente, AGPL-3.0 — licença
copyleft, cuidado ao embutir em produto), **Codebase Memory MCP**
(grafo de conhecimento do código pro agente consultar), **Agency
Agents** (232 agentes/16 domínios prontos). Equivalentes da casa:
Muse + skills próprias + Animation Studio/Seu Publicador + memória do
projeto. Repo de terceiro nunca entra sem ler código/licença —
skill dele é ativo, dependência nova é decisão dele.

### Vídeo 14 — O mínimo pro teu app não ser hackeado (@okauanbattista, 26s)

Checklist de auditoria de segurança, 11 pontos — vira régua de todo
app/sistema dele (detalhe e ponteiro na `seu-auditor_senior`):
RLS · rate limit · MFA · secret management (segredo só no servidor/
cofre) · input validation · queries parametrizadas · security
headers · dependency scan · audit logs · WAF · backups
automatizados. Estado honesto por sistema: marcar o que existe,
nomear o que falta — nunca "seguro" por checklist de vídeo. WAF/
MFA/backup automático podem pedir plano/serviço: gancho, sem gastar
sem sim dele. Headers de segurança são o item barato de ligar em
janela segura de deploy, testando que nada quebra (embed/pagamento).

## Publicar as skills no GitHub — DEPOIS, só quando ele mandar (31/12)

Ordem dele: "depois vamos publicar nossas skills no GitHub para as
pessoas poderem usarem se quiser". **Nada publicado sem ele aprovar
o que vai público** — skill é ativo do negócio dele.
- Candidatas: `efeitos_nomeados_web` (catálogo pelo nome + lab),
  `loja_lookbook_interativo` (sem dados/endereços dele),
  `narrated_short_video_production`, `web_release_real_conditions_check`,
  `non_custodial_web_wallet` (regras, sem endereço/carteira),
  `jogo_visual_cinematografico` (método genérico, sem o jogo dele).
- Limpar antes: nenhum segredo/token/chave, dado pessoal, WhatsApp,
  e-mail, domínio interno, id de conta/projeto, preço dele, marca/
  texto/asset de terceiro copiado; exemplos fictícios declarados.
- Estrutura sugerida: repo `usuario-skills` (ou um por skill),
  `skills/<nome>/SKILL.md` + `lab/`, README com como instalar/usar,
  licença a decidir com ele (MIT = uso livre com crédito; ou
  licença que exige atribuição/mantém direitos comerciais).
- Publicar = ele aprova lista + conteúdo final, um repo por vez.
