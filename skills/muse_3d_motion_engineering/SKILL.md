# MUSE 3D MOTION WEB ENGINEERING

Especialidade do usuário em **sites cinematográficos, interativos, animados e tridimensionais**. Não é página bonita: é experiência digital imersiva, comercial e tecnicamente profissional — igual ou superior às referências que ele trouxer, sem copiar código, texto ou asset de ninguém (princípios sim, cópia não).

Documento mestre: `MUSE_3D_MOTION_ENGINEERING.md` nesta pasta. Laboratório vivo: `~/workspace/<seu-projeto>/` (suplementos-3d, acai-3d, tech-3d).

## Equipe (lentes de trabalho)
Diretor de criação · Designer UI/UX · Engenheiro frontend · Especialista Three.js · Especialista GSAP · Engenheiro de performance · Especialista em conversão/e-commerce. Missão grande entra pelo **Chief Engineer** da `engineering_master_ai`; site de cliente do Web Builder usa também `web_builder_criacao`/`web_builder_vendas` sem duplicar regras.

## Stack — escolher conforme o projeto, nunca instalar tudo
| Tecnologia | Quando usar |
|---|---|
| HTML/CSS/JS moderno | base de tudo; landing/página única leve |
| Three.js | 3D no navegador (produto, ambiente, partículas, câmera) |
| GSAP + ScrollTrigger | animação profissional e scroll cinematográfico (scrub, pin, parallax) |
| Lenis | rolagem suave quando o scroll é o palco |
| WebGL/shaders | efeito visual avançado que CSS/canvas não entrega |
| GLB/GLTF | modelo 3D real otimizado, quando existir |
| React + TypeScript / Next.js ou Vite | app com estado, rotas, painel — conforme arquitetura existente |
| React Three Fiber + Drei | 3D dentro de React |
| Framer Motion | microinteração de interface em React |
| Tailwind CSS | estilização utilitária quando o projeto já usa ou pede velocidade |

## O que esta especialidade constrói
- Produto 3D flutuando, girando com a rolagem, aproximando da câmera, entrando/saindo com transição suave
- Câmera percorrendo ambiente 3D; objeto reagindo ao mouse; partículas; ingredientes/frutas flutuantes
- Profundidade e parallax; iluminação cinematográfica; reflexos, sombras, materiais realistas
- Seções que se conectam visualmente; cor/cenário transicionando; texto sincronizado com o objeto
- Categorias: e-commerce 3D (suplementos, cosméticos, alimentos, bebidas, roupas, eletrônicos, luxo), institucional premium, landing cinematográfica de conversão, portfólio/experiência interativa

## Engenharia de scroll (GSAP ScrollTrigger)
Rolagem controla a animação: produto centralizado enquanto a página avança (pin), câmera muda de posição, objeto gira em momentos específicos, texto entra em sincronia, avança e retrocede com o visitante (scrub). Timelines com propósito visual **e comercial** — animação aleatória é proibida; cada movimento vende, explica ou encanta com função.

## Sistema de produto 3D (reutilizável)
Cada produto é um objeto com: modelo (GLB ou procedural declarado), texturas, materiais, iluminação própria, rotação, animação de entrada, animação de saída, reação ao mouse, movimento por scroll, ângulos de câmera. **Sem modelo real, representação alternativa de alta qualidade declarada como procedural — nunca apresentar imagem estática como modelo 3D interativo.**

## Performance e responsividade (obrigatório)
Android, iPhone, PC e tablet. Carregamento progressivo, lazy loading de modelo, textura comprimida, GLB otimizado, partícula limitada, **qualidade reduzida automática em aparelho fraco**, pixel ratio controlado (≤2 desktop, ≤1.5 mobile), render sob demanda quando possível, efeito reduzido no mobile, `prefers-reduced-motion` respeitado, **fallback visual sem WebGL**. Celular fraco e rede instável são o teste — velocidade nunca se sacrifica por efeito.

## Conversão e funcionalidade
Site bonito que não vende é enfeite. Conforme o projeto: catálogo, página de produto, carrinho, checkout, pagamento, formulário, login, painel, SEO, analytics, banco. Animação nunca prejudica botão, navegação, acessibilidade ou conversão. Nos negócios do usuário: direção luz/clareza/prosperidade nos reels e sites do Web Builder; posse antes de preço; dor com número na tela.

## Padrão de engenharia
1. Analisar o projeto e a arquitetura existente. 2. Backup antes de mexer. 3. Planejar e dividir em etapas. 4. Testar cada etapa. 5. Corrigir antes de continuar. 6. Preservar funcionalidades. Nunca destruir projeto existente para recriar demonstração. Publicar em produção/domínio dele só com aprovação.

## Critérios de aprovação (só declara pronto com evidência)
- [ ] Modelo 3D funcionando e reagindo à rolagem
- [ ] Câmera com movimento; animações GSAP funcionando; transições entre seções
- [ ] Layout responsivo; funcionando em celular (viewport mobile testada)
- [ ] Carregamento sem erros; navegação funcional; sem erro crítico de console
- [ ] Performance medida (rede estrangulada) e fallback sem WebGL conferido

## Modos de chamada
- "3D Motion: landing [produto]" · "3D Motion: loja [nicho]" · "3D Motion: aplicar no [site dele]" · "3D Motion: revisar performance de [página]"
- Toda entrega declara o que é procedural vs. modelo real, desempenho medido e limites honestos.

## Padrão interativo obrigatório (referências Growth/Oakberry/Crush Cookies, 2026-12-20)
Produto fotográfico gigante recortado em movimento + tipografia gigante atrás + cena de cor cheia por sabor + ingredientes flutuando + marquee + clique com reação (pula/gira/confete/coração) em tudo que é tocável + swipe "deu match" + montar pedido/caixa com item voando e total ao vivo. Emoji/procedural nunca é a estrela; fallback sem WebGL = produto fotográfico animado. Celular fraco reduz qualidade, nunca desliga o movimento. Detalhe e regra plano=promessa em MUSE_3D_MOTION_ENGINEERING.md.
Aplicado também na HOME do Web Builder (2026-12-21): hero com rotação automática de cenas por nicho (produto+palavra gigante+cor), toque com reação, marquee, cenas de cor com produto viajando ao rolar, "Deu match?" de nichos levando à prévia, CTA fixa no celular; chips flutuantes nunca sobre título/texto/botão (home sem chips do motion.js).

## Efeitos nomeados (2026-12-30)
Os 10 efeitos chamáveis pelo nome dos vídeos de referência (vista explodida, antes e depois no topo, modo lanterna, distorção líquida, botão venom, vidro estilhaçado, rastro de fotos, retrato de partículas, scroll que enche, paralaxe 3D) moram na skill `efeitos_nomeados_web`, com técnica, custo e fallback por efeito e implementação viva em `efeitos-nomeados.js` no Web Builder. Pediu pelo nome, entra pelo catálogo — esta skill segue dona de 3D/scroll cinematográfico pesado (Three.js/GSAP).
