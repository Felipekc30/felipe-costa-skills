# TOKEN VISUAL CINEMATOGRÁFICO — Atualização visual em 10 camadas

Skill funcional para evoluir o visual do **Seu Jogo** camada por camada, sem quebrar o jogo, sem custo e sem transformar celular fraco em tela travada. Nasceu em **2026-12-30** de um vídeo de referência que o usuário enviou (jogo de motoboy que sai do cartoon simples e vira "filme" somando 10 técnicas nomeadas). A técnica é genérica de computação gráfica; **nada é copiado do vídeo/autor** — identidade, paleta e cenas são sempre amazônicas do Seu Jogo.

Alvos:
- **Site** `seu-jogo.com.br/jogo` — Three.js/WebGL real (`~/workspace/<seu-projeto>/`). Todas as 10 camadas são possíveis, com custo medido.
- **TikTok Mini** (`~/workspace/<seu-projeto>/`) — runtime Canvas, pseudo-3D, **sem DOM/CSS**. Cada camada tem equivalente desenhado (gradiente, sombra, glow, parallax). É cópia separada; app Mini Game ainda não criado — **não abrir o TikTok Developer sem o usuário pedir**.

## Como chamar

- **"Atualização visual Seu Jogo camada X"** (ex.: camada 6 bloom no site)
- **"Atualização visual Seu Jogo: próxima camada"** — aplica a próxima da ordem recomendada
- **"Atualização visual Seu Jogo: auditoria"** — só mede o que já tem/falta, sem alterar
- **"Atualização visual Seu Jogo TikTok camada X"** — equivalente canvas no pacote
- **"Atualização visual Seu Jogo: antes/depois"** — capturas + vídeo comparando

Sem camada explícita, declarar em uma linha qual camada e qual alvo foram escolhidos, e por quê.

## As 10 camadas (método)

Ordem do vídeo, traduzida para a Amazônia. **Uma camada por rodada**, medida antes/depois; nunca ligar as 10 de uma vez.

| # | Camada | No vídeo | No Seu Jogo (site WebGL) | No TikTok (canvas) |
|---|---|---|---|---|
| 1 | **Ruído procedural** | papel cinza vira asfalto | textura gerada em código: terra da trilha, areia da praia, casca, telha, pedra da Serra | padrão de pontinhos/mancha desenhado 1x em canvas offscreen e repetido |
| 2 | **Normal map** | buraco e remendo ganham relevo | normal gerado do mesmo ruído: trilha pisada, pedra, madeira da torre | sombra/luz falsa: traço escuro + traço claro deslocado |
| 3 | **Roughness** | molhado brilha, borracha não | rio/pedra molhada brilham; folha/terra foscos. Mapa de roughness procedural | brilho localizado: gradiente branco translúcido onde "molha" |
| 4 | **Céu / ambiente (HDRI)** | noite cai, luz ambiente muda | céu procedural por hora do aparelho + ambiente gerado (PMREM de cena simples), sem asset pago | gradiente de céu + sol/lua + névoa de cor por horário |
| 5 | **Bloom** | letreiros acendem | glow seletivo: cristais, anéis, portal, vaga-lumes, janelas à noite | `shadowBlur`/círculos radiais translúcidos nos mesmos pontos |
| 6 | **Reflexo planar** | rua vira espelho | reflexo só onde paga: rio calmo da Vila/Porto, custo alto — última das caras | espelho desenhado: silhueta invertida translúcida na água |
| 7 | **Partículas** | chuva e spray do pneu | spray da lancha/canoa, poeira da trilha, folhas, vaga-lumes, confete | sistema de partículas 2D com teto por qualidade |
| 8 | **Luz volumétrica** | feixe do farol na névoa | cone translúcido: farol do píer, raios entre copas, portal | cone/gradiente aditivo desenhado |
| 9 | **Motion blur / velocidade** | "parece lento" vira rápido | FOV dinâmico + linhas de velocidade + blur barato só em voo/lancha | linhas radiais + escala/arrasto do cenário |
| 10 | **Color grading** | jogo vira filme | ACES + saturação/contraste por mapa e horário, vinheta leve | overlay de cor/vinheta desenhado por cima |

Detalhe de aplicação, custo e fallback de cada camada: `referencias/checklist-camadas.md`.
Receitas de código originais (Three.js e canvas): `referencias/receitas-codigo.md`.
Orçamento de performance e tetos: `referencias/orcamento-performance.md`.

## Regras do usuário (obrigatórias, nesta ordem)

1. **Backup antes** de qualquer alteração (pasta datada em `~/workspace/<seu-projeto>/<tema>-<data>/`).
2. **Não mexer** em RPCs, economia, preços, pagamentos, contas, ranking em melhoria visual. Camada visual é só visual.
3. **Não remover** funcionalidade, missão, mapa, skin, loja, recorde. Se a camada exige remover, parar e perguntar.
4. **Celular fraco reduz qualidade, nunca desliga a experiência** e nunca mostra UI técnica ao jogador. Qualidade **Automática** é o padrão (Leve/Bonita continuam existindo); camada cara nasce desligada no Leve e liga sozinha só se o FPS sustentar.
5. **Site principal só muda com ordem dele.** TikTok é cópia separada; nunca "aproveitar" e mexer nos dois sem ele pedir os dois.
6. **Preview/aprovação antes de produção** quando ele pedir (e por padrão em mudança visual grande): mostrar capturas antes/depois e vídeo, esperar o sim.
7. **Nada pago**: sem asset, HDRI, fonte ou serviço comprado sem autorização expressa. Tudo procedural/gerado em código.
8. **Honestidade**: pseudo-3D é pseudo-3D, simulação é simulação; nunca chamar de pronto sem teste; nunca prometer FPS sem medir.

## Protocolo de aplicação (uma camada)

1. **Auditar**: grep/leitura do estado atual da camada (o que já existe não se refaz). Registrar linha de base: FPS, draw calls, tempo de entrada, tamanho do pacote/download.
2. **Backup** datado.
3. **Implementar atrás da qualidade**: camada entra ligada em Bonita, condicional em Automática (por FPS), desligada ou versão barata em Leve. Interruptor interno único por camada para desligar rápido (rollback sem deploy novo quando possível).
4. **Medir**: mesmo percurso antes/depois (entrar, andar, voar, lancha, trocar de mapa). Anotar FPS médio/pior, draw calls, memória de textura, KB adicionados ao download/pacote.
5. **Testar**: partida/missão completa início→fim, rede lenta (50 KB/s), celular fraco simulado (CPU 6× mais lenta), retrato e paisagem, regressão HUD/chat/loja. TikTok: partida completa + anúncio teste + compra teste + recorde, pacote ≤30 MB.
6. **Entregar**: capturas antes/depois do mesmo enquadramento + vídeo curto com **áudio conferido no arquivo final** (frames AAC + volumedetect; nunca confiar só na duração — regra do ep. 3 mudo). Relatório: o que ligou, custo medido, o que o Leve perde, rollback.
7. **Publicar só com o sim** quando for produção; senão preview e esperar.

## Critério de aprovação visual

A camada só está aprovada quando: (a) no antes/depois do mesmo lugar, a diferença é visível em 3 segundos sem ler legenda; (b) o jogador continua sendo o elemento mais legível da tela (efeito não esconde avatar, objetivo nem HUD); (c) Automática em celular fraco simulado mantém jogável sem travar; (d) identidade amazônica preservada — luz, verde vivo, água, abundância (direção de 2026-12-15), nada de estética de medo/ruína importada do vídeo noturno; (e) nenhum sistema real regrediu.

## Ordem recomendada (custo-benefício)

1. **Color grading (10)** — barato, muda tudo de uma vez. 2. **Ruído procedural (1)** nas superfícies grandes (trilha/areia/pedra). 3. **Roughness (3)** rio/pedra molhada. 4. **Partículas (7)** spray/poeira/folhas com teto. 5. **Bloom seletivo (5)** cristais/anéis/portal. 6. **Céu/ambiente (4)** procedural por horário. 7. **Normal map (2)** onde o ruído já existe. 8. **Volumétrico (8)** cones baratos. 9. **Velocidade (9)** FOV/linhas em voo e lancha. 10. **Reflexo planar (6)** — o mais caro; só num ponto (rio da Vila), só Bonita, por último.

Estado auditado e lacunas: `testes/teste-seco-2026-12-30.md`.

## Placar final executado (2026-12-30, ordem "continue até finalizar tudo")

Numeração do coordenador (ordem de execução), site publicado cumulativo em
produção: deploy `dpl_9ZZFGExVEn11eaW2zZT5isqnWYLY` READY, loader
`cd1bd48976`, home/`/jogo` 200; rollback grading
`dpl_2cGoW29kjppyHHJ4mtXkHRs8UpL6` (loader `d43ce64527`). Evidência:
`~/workspace/<seu-projeto>/`
(+ resultado por bloco na mesma pasta); capturas/vídeo em
`~/workspace/<seu-projeto>/`.

1. **Color grading** — ACES + paleta/exposição por mapa + vinheta; todas as qualidades; aprovado por o usuário.
2. **Ruído procedural + roughness** — texturas em código, molhado brilha; `CAMADA2`.
3. **Glow** — sprites aditivos (sem composer), teto 160; objetivo fica no Leve; `CAMADA3`.
4. **TikTok v1.2.0** — grading/velocidade/feixe/folhas no canvas; zip pronto, **não abrir Developer/app sem ele pedir**, não testado no TikTok real.
5. **PMREM seletivo** — ambiente procedural só no molhado/rio/telha (global reprovou −55% FPS); Leve sem; `CAMADA5`.
6. **Normal map** — derivado do mesmo ruído; Leve desliga; `CAMADA6`.
7. **Volumétrico barato** — cones aditivos com fade, teto 48; `CAMADA7`.
8. **Velocidade sem blur real** — FOV dinâmico + linhas nas bordas + partículas com teto; `CAMADA8`.
9. **Reflexo** — **planar de verdade aprovado**: textura 512, só Bonita, só rio da Vila, só rio no quadro/perto, quadros alternados, decor fora da passada (FPS bonita no rio 1,6→1,5 SwiftShader, −6%); Automática/Leve com reflexo falso (silhueta da margem + faixa do farol + brilho sol/lua); `CAMADA9`.

Testes finais: 4 mapas dia/noite, Radical completa, loja/HUD/chat,
retrato/paisagem, fraco CPU 6×, rede lenta 10/10 — todos OK. FPS real só no
celular dele. Achado aberto (sistema, fora do visual): canoa livre do Rio
sombreada pela placa das Missões Radicais na doca.

## As 10 ordens do jogo de guerra (vídeo do usuário, 2026-12-31)

Mesma lição das camadas: "capricha aí não é ordem". Ordens nomeadas:
geração procedural · displacement (cratera/deformação do chão) ·
material PBR · céu HDRI · luz dinâmica · ray tracing · partículas ·
luz volumétrica · camera shake · color grading. No Seu Jogo web/celular
fraco, ray tracing real não entra — equivalente honesto é reflexo
planar/bloom/grading das camadas, sem chamar de ray tracing.
Camera shake e displacement são candidatos nomeados pra missão/
impacto, só com ordem dele e medição de FPS. Detalhe na
`efeitos_nomeados_web`, leva 3.
