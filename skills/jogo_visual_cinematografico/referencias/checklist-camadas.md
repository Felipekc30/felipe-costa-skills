# Checklist de aplicação por camada

Uso: copiar o bloco da camada para o relatório da rodada e marcar. Custo = ordem de grandeza esperada em celular médio; **medir sempre**, número daqui não substitui medição.

## Antes de qualquer camada
- [ ] Auditoria do estado atual (grep + captura do lugar)
- [ ] Linha de base: FPS, draw calls, entrada (s), KB download/pacote
- [ ] Backup datado feito
- [ ] Alvo declarado: site / TikTok / os dois (só com ordem dele)

## 1. Ruído procedural
- Ligar em: trilha de terra, areia, pedra da Serra, madeira, telha — superfícies grandes e planas primeiro.
- Como: textura gerada em código (canvas 256–512, ruído de valor + manchas), `RepeatWrapping`, compartilhar entre materiais.
- Custo: ~0 FPS; +memória de textura pequena. Download +0 (gerado no aparelho).
- Fallback Leve: mesma textura em 128 ou cor chapada com variação por vértice.
- Não fazer: textura fotográfica baixada/paga; ruído em tudo (vira sujeira).

## 2. Normal map
- Ligar em: onde a camada 1 já existe (trilha pisada, pedra, tábua da torre).
- Como: derivar normal do mapa de altura do mesmo ruído (Sobel em código, 1x na abertura).
- Custo: baixo (1 textura a mais por material); geração inicial <50 ms por textura.
- Fallback Leve: desligar normal, manter cor.
- Não fazer: normal forte demais (parece plástico amassado); testar sob sol e à noite.

## 3. Roughness
- Ligar em: rio e pedra molhada (brilha), folha/terra/roupa (fosco), cristal (quase espelho).
- Como: `roughness` por material + mapa procedural onde molha/seca; `metalness` só em metal de verdade.
- Custo: ~0 sem mapa; baixo com mapa.
- Fallback Leve: roughness fixo por material, sem mapa.
- Não fazer: tudo brilhando (perde leitura e parece molhado sem chuva).

## 4. Céu / ambiente
- Ligar em: céu por horário do aparelho (já existe dia/entardecer/noite — evoluir, não substituir), luz ambiente coerente.
- Como: gradiente procedural + sol/lua + névoa casada; ambiente via PMREM de cena mínima gerada (sem HDRI pago/baixado).
- Custo: PMREM 1x por troca de horário; por frame ~0.
- Fallback Leve: céu gradiente + luz hemisférica, sem PMREM.
- Não fazer: noite escura demais no spawn (pendência conhecida: luz de boas-vindas).

## 5. Bloom
- Ligar em: só emissivos — cristais, anéis da Missão Radical, portal, vaga-lumes, janelas/lampiões à noite.
- Como: pós-processamento seletivo ou sprites de glow aditivos (mais barato e controlável). Preferir sprite em celular; composer só Bonita/PC.
- Custo: sprite ~0; composer = caro (passadas em tela cheia).
- Fallback Leve: sprite pequeno ou nada; nunca composer.
- Não fazer: bloom na cena inteira (lava a imagem e mata FPS).

## 6. Reflexo planar
- Ligar em: um único ponto — rio calmo da Vila/píer. Última camada.
- Como: render da cena espelhada em textura baixa (256–512), só Bonita, só quando o rio está na tela.
- Custo: alto (desenha a cena 2x). Medir isolado; se cair >15% FPS no médio, não entra.
- Fallback: brilho especular + reflexo falso desenhado (silhueta translúcida) — é o padrão em Automática/Leve e no TikTok.
- Não fazer: reflexo em todo corpo d'água; reflexo sem ondulação (parece vidro).

## 7. Partículas
- Ligar em: spray da lancha/canoa, poeira ao correr, folhas caindo, vaga-lumes, splash do pouso, confete de vitória.
- Como: pool fixo reutilizável, teto por qualidade (ex.: Leve 150, Automática 400, Bonita 900 — calibrar medindo).
- Custo: proporcional ao teto; pool evita alocação por frame.
- Fallback Leve: teto baixo, sem folha/vaga-lume decorativo; spray e splash ficam (leitura de jogo).
- Não fazer: partícula escondendo jogador/objetivo; alocação nova por frame.

## 8. Luz volumétrica
- Ligar em: farol do píer, raios entre copas na floresta, feixe do portal.
- Como: cone translúcido aditivo com fade nas bordas (barato, sem raymarching).
- Custo: baixo (poucos cones, sem sombra).
- Fallback Leve: cone mais curto/fraco ou desligado de dia.
- Não fazer: volumétrico real por shader em celular; cone opaco parecendo plástico.

## 9. Velocidade (motion blur barato)
- Ligar em: voo de asa-delta, lancha rápida, queda da torre.
- Como: FOV abre +4–8° com a velocidade, linhas de velocidade nas bordas, leve arrasto de câmera. Blur de tela cheia só Bonita/PC, se medir bem.
- Custo: FOV/linhas ~0; blur real caro.
- Fallback Leve: só FOV + linhas.
- Não fazer: blur que enjoa ou esconde obstáculo; respeitar enjoo — efeito sutil e curto.

## 10. Color grading
- Ligar em: cena inteira, por mapa e horário (Vila quente, Rio turquesa, Serra dourada, Portal violeta).
- Como: tone mapping ACES + exposição, saturação/contraste leves, vinheta sutil. No canvas: overlay translúcido + vinheta radial.
- Custo: ~0 (já no pipeline) / overlay 1 desenho no canvas.
- Fallback Leve: mesmo grading (é barato — não cortar).
- Não fazer: filtro escuro de "filme de terror"; identidade é luz e abundância. HUD fora do grading (legibilidade).

## Depois de qualquer camada
- [ ] Mesmo percurso medido: FPS médio/pior, draw calls, entrada, KB
- [ ] Missão/partida completa início→fim OK
- [ ] Rede lenta 50 KB/s OK · celular fraco simulado (CPU 6×) jogável
- [ ] Retrato + paisagem · HUD/chat/loja sem regressão
- [ ] Capturas antes/depois mesmo enquadramento + vídeo com áudio conferido (frames AAC + volumedetect)
- [ ] Relatório: ligou o quê, custo, o que Leve perde, rollback
- [ ] Produção só com sim do usuário (preview antes quando ele pedir)
