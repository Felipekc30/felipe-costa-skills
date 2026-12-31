# MUSE 3D MOTION ENGINEERING

Documento mestre da especialidade de sites cinematográficos, interativos, animados e tridimensionais do usuário. Registra arquitetura, tecnologias, padrões de código, componentes reutilizáveis, técnicas de animação e procedimentos de teste para reutilização em todos os projetos futuros. Skill operacional: `SKILL.md` nesta pasta. Laboratório: `~/workspace/<seu-projeto>/`.

## 1. Arquitetura de referência

### Página única leve (padrão do laboratório e de landing de cliente)
- Um `index.html` com CSS no `<style>` e JS em módulos ES (`<script type="module">`).
- Three.js via importmap de CDN pública estável; GSAP + ScrollTrigger via CDN.
- Canvas 3D fixo atrás do conteúdo (`position: fixed; z-index: 0`), seções HTML por cima (`z-index: 1`) — o scroll da página comanda a cena.
- Estado da cena num objeto único (`state = { rotY, camZ, floatAmp, ... }`) animado pelo GSAP; o loop de render só lê o estado. Isso desacopla animação de renderização e permite scrub reversível de graça.
- Fallback: se `WebGLRenderingContext` falhar, esconde o canvas e mostra gradiente/imagem CSS — conteúdo e CTA continuam.

### App com estado (quando o projeto pede)
React + TypeScript (Vite ou Next.js conforme o existente), React Three Fiber + Drei para o 3D, Framer Motion para microinteração, Tailwind se já for o padrão. Não migrar projeto existente só por estética.

## 2. Tecnologias e quando usar cada uma
Ver tabela na `SKILL.md`. Regra: a combinação mínima que entrega o efeito com performance. Three.js + GSAP resolve 90% das landings cinematográficas sem build.

## 3. Padrões de código
- **Detecção de capacidade primeiro**: `matchMedia('(prefers-reduced-motion: reduce)')`, `navigator.hardwareConcurrency`, largura/DPR e `deviceMemory` (quando existir) decidem qualidade: partículas, sombras, pixel ratio.
- **Pixel ratio**: `renderer.setPixelRatio(Math.min(devicePixelRatio, isMobile ? 1.5 : 2))`.
- **Render sob demanda**: quando a cena está parada (sem scroll/mouse), pausar o RAF ou renderizar só em mudança; retomar em interação. Em cena com flutuação contínua, manter RAF mas com geometria leve.
- **Resize** com debounce; câmera aspect atualizado.
- **Dispose** de geometria/material/textura ao trocar de cena/produto.
- **Texto sempre em HTML** (SEO, acessibilidade, seleção), nunca queimado no canvas — exceto rótulo de produto via CanvasTexture.
- **CTA fora do canvas**, clicável, com foco visível; animação nunca bloqueia toque (`pointer-events` só onde precisa).
- Sem erro de console é critério de entrega: testar com console capturado.

## 4. Componente reutilizável: sistema de produto 3D
```js
const produto = {
  modelo,        // GLB carregado OU grupo procedural declarado
  texturas,      // CanvasTexture (rótulo) ou arquivo comprimido
  materiais,     // MeshStandard/Physical com roughness/metalness por parte
  luzes,         // key + rim + ambiente, próprias do produto
  rotacao: { base, scroll },     // giro contínuo + giro comandado
  entrada, saida,                // tweens GSAP de escala/opacidade/posição
  mouse: { parallaxX, parallaxY },
  scroll: { timeline },          // scrub/pin por seção
  cameras: [ { pos, alvo }, ... ]// ângulos por seção
}
```
Regra de honestidade: procedural se declara procedural (código e, quando visível ao cliente, rodapé discreto). Imagem estática nunca se apresenta como 3D interativo.

## 5. Técnicas de animação
- **ScrollTrigger scrub + pin**: seção fixa, timeline avança/retrocede com a rolagem; produto gira, câmera aproxima, cor do fundo interpola.
- **Parallax em camadas**: velocidades diferentes para fundo, objeto e texto; mouse parallax com lerp (suavização) para não tremer.
- **Flutuação**: seno no eixo Y + rotação lenta; amplitude menor em mobile/reduced-motion.
- **Partículas**: `THREE.Points` com contagem por qualidade (ex.: 300 desktop / 80 mobile / 0 reduced-motion), tamanho atenuado, aditivo suave.
- **Iluminação cinematográfica**: key light quente/fria conforme identidade, rim light colorida de contorno, ambiente baixo; sombra só quando o aparelho aguenta.
- **Transição de cenário**: interpolar `scene.background`/fog e cores de luz entre seções na mesma timeline.
- **Microinteração**: botão com escala/ brilho no hover/toque, card com elevação; sempre <300ms e sem deslocar layout.
- **Lenis** (opcional): rolagem suave sincronizada ao ScrollTrigger via `lenis.on('scroll', ScrollTrigger.update)` + ticker do GSAP. Desligar em reduced-motion.

## 6. Performance — orçamento
- Primeira pintura sem esperar o 3D: texto e CTA em HTML aparecem antes; canvas entra com fade.
- Modelo procedural leve ou GLB otimizado (Draco/meshopt quando real), textura ≤1024 (rótulo) / ≤2048 (hero desktop).
- Testar em viewport mobile (390×844) e rede estrangulada (~1,6 Mbps + 150ms): página utilizável em ~1s, 3D progressivo depois.
- FPS alvo 60 desktop / 30+ celular fraco; se cair, reduzir partículas → sombras → pixel ratio, nessa ordem.

## 7. Procedimento de teste (toda entrega)
1. Servir local e carregar sem erro de console (capturar console).
2. Capturas desktop e mobile (headless) do hero e de seção com scroll.
3. Scroll completo: pin/scrub funcionando nos dois sentidos, texto sincronizado.
4. Interações: mouse parallax, botões, carrinho/cardápio/variante conforme o projeto.
5. Rede estrangulada + viewport mobile: tempo até utilizável.
6. Reduced-motion e sem-WebGL: fallback digno, conteúdo completo.
7. Relatório com evidência e limites honestos (procedural vs. GLB, desempenho medido).

## 8. Laboratório (prova da especialidade)
| Projeto | Pasta | Demonstra |
|---|---|---|
| Suplementos 3D | `~/workspace/<seu-projeto>/` | loja premium escura, pote procedural girando com scroll, partículas, catálogo + carrinho funcional |
| Açaí 3D | `~/workspace/<seu-projeto>/` | identidade roxa, copo + frutas flutuantes, transição de cor por seção, cardápio com preço dinâmico |
| Tecnologia 3D | `~/workspace/<seu-projeto>/` | câmera animada por scroll, objeto central premium, parallax, variante de cor mudando material |

Resultados e capturas de cada um: ver relatório de entrega e pastas `capturas/` de cada projeto.

## 9. Como aplicar nos negócios do usuário
- **Web Builder**: hero/vitrine de nicho com produto do cliente flutuando e comparador; prévia premium por nicho (choperia, açaí, barbearia) com objeto-assinatura leve.
- **Sua Plataforma**: funcionário de IA como objeto/personagem 3D leve no hero, chat vivo.
- **Seu Jogo**: landing com objeto-assinatura e cards de mapas/gemas em vitrine (jogo já é Three.js).
- **Seu App Financeiro**: fundo animado leve + contador de simulação.
Sempre: luz/prosperidade onde é venda, celular fraco como teste, publicar só com aprovação dele.

### Resultado da construção (2026-12-20)
- 3 projetos construídos como páginas únicas leves (34–43 KB cada), Three.js + GSAP ScrollTrigger via CDN, modelos 100% procedurais declarados.
- Verificação: sintaxe JS validada (`node --check`) nos 3; servidos localmente com HTTP 200 nos 3; Suplementos testado em Chrome headless real (canvas pronto, zero erro de console, carrinho clicado com totais conferidos, capturas desktop/mobile). Açaí e Tech sem captura visual neste ambiente (Chromium headless limitado) — conferência visual final no celular do usuário.
- Hub do laboratório: `~/workspace/<seu-projeto>/`.

## Padrão interativo das referências (Growth / Oakberry / Crush Cookies) — ordem do usuário, 2026-12-20

Referências assistidas frame a frame. É o padrão premium de TODOS os próximos sites:

1. **Produto fotográfico gigante recortado** (fundo transparente) flutuando no hero — nunca emoji, nunca objeto procedural como estrela, nunca foto parada dentro de card. Origem declarada (foto do cliente ou foto gerada do ramo recortada, ex.: rembg/u2net → WebP transparente ≤720px).
2. **Tipografia gigante atrás do produto** (nome/nicho/sabor), em camadas, com parallax.
3. **Cena de cor cheia por produto/sabor**: ao rolar, o produto viaja (translate/rotate/scale por progresso), a cor de fundo muda e o nome gigante acompanha.
4. **Ingredientes/elementos do ramo flutuando** ao redor em camadas fotográficas.
5. **Marquee** inclinado com frases do nicho.
6. **Clique com reação em tudo que é tocável**: produto pula/gira, explosão de confete/corações, vibração curta, card reage.
7. **Swipe "DEU MATCH?"**: cards arrastáveis com carimbo, botões ♥/✕, tela final com CTA WhatsApp dos matches.
8. **Montar pedido/caixa**: tocar nos itens, item voa até a caixa, total ao vivo, CTA WhatsApp com o pedido montado.
9. **Leve no celular fraco**: transform/opacity, imagens otimizadas/lazy, qualidade adaptativa — movimento nunca é desligado; fallback sem WebGL é o próprio produto fotográfico animado em camadas.
10. **Plano = promessa**: cada plano declara o nível visual incluído e o que não inclui, igual em home/prévia/pedido/acompanhar/painel; servidor limita o nível ao teto do plano pago (Landing=cinematográfico, Completo=scroll, App Web=premium). Demonstração completa identificada como demonstração/upgrade.
