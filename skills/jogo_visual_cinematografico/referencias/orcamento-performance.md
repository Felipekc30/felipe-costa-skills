# Orçamento de performance

Regra-mãe: **efeito que derruba o celular fraco não entra** — ou entra só em Bonita, com Automática protegida por FPS. Número sem medição no percurso real não vale.

## Tetos de referência (calibrar medindo, não são promessa)

| Item | Leve | Automática | Bonita |
|---|---|---|---|
| FPS alvo sustentado | ≥30 | ≥30 (sobe se sobrar) | ≥45 |
| Pixel ratio | ≤1 | ≤1.25 | ≤1.5 mobile / ≤2 PC |
| Partículas vivas | ≤150 | ≤400 | ≤900 |
| Glow/bloom | sprite pequeno ou nada | sprite | sprite (composer só PC, medido) |
| Reflexo planar | nunca | reflexo falso | 1 ponto, textura ≤512 |
| Normal map | desligado | ligado onde há ruído | ligado |
| Sombras | blob/falsa | mapa pequeno, poucos emissores | mapa maior |
| Download inicial (site) | não crescer sem medir entrada a 50 KB/s | idem | idem |
| Pacote TikTok | ≤30 MB (hoje ~248 KB — folga enorme, não desperdiçar) | idem | idem |

## Ordem de corte quando o FPS cai (Automática)
1. Partículas decorativas (folha, vaga-lume) → teto menor
2. Glow decorativo → menor/desligado (glow de objetivo fica)
3. Reflexo planar → reflexo falso
4. Normal map → desligado
5. Sombras dinâmicas → blob
6. Pixel ratio → degrau abaixo
Nunca cortar: leitura do avatar/objetivo, HUD, controles, missão, colisão, rede/conta.

## Como medir (mesmo percurso, antes/depois)
Percurso padrão site: abrir → entrar → andar na Vila 20 s → voar → Missão Radical (anel + lancha) → trocar de mapa. Anotar FPS médio e pior trecho, draw calls, tempo até HUD, KB baixados.
TikTok: menu → partida completa → loja → resultado; CPU 6× mais lenta simulada; tamanho do zip.
Rede lenta: 50 KB/s até entrar, sem desistir (loader atual já retoma — camada visual não pode quebrar isso; textura procedural gerada no aparelho não pesa no download, é a preferência).

## Sinais de reprovação
- FPS médio cai >15% no mesmo percurso em Automática sem ganho visual visível no antes/depois.
- Entrada a 50 KB/s piora (asset novo pesado) — trocar por procedural.
- Celular fraco simulado trava, esquenta a ponto de cortar, ou qualidade cai e não volta.
- Efeito esconde avatar, anel, checkpoint ou botão em retrato 360 px.
- Noite fica escura demais no spawn/primeiro minuto.
