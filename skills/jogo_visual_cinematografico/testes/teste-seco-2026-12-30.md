# Teste seco — auditoria das 10 camadas no Seu Jogo atual (2026-12-30)

Método: leitura/grep do código atual, **sem alterar o jogo**. Site: `universo-amazonico/src/main.ts` (~13,8 mil linhas). TikTok: `tiktok-mini/src/main.js` (~1,65 mil linhas, v1.1.0, pacote ~248 KB).

## Site (Three.js /jogo)
| Camada | Estado | Evidência |
|---|---|---|
| 1 Ruído procedural | **Parcial** | `CanvasTexture` presente (texturas desenhadas em código na Fase B), mas poucas superfícies |
| 2 Normal map | **Falta** | nenhum `normalMap` no código |
| 3 Roughness | **Parcial** | `roughness`/`metalness` usados em materiais, sem mapa procedural molhado/seco |
| 4 Céu/ambiente | **Parcial** | dia/entardecer/noite por horário + fog + janelas/lampiões; sem `scene.environment`/PMREM |
| 5 Bloom | **Falta** (glow pontual a conferir) | sem composer/bloom; cristais/anéis brilham por material/cor |
| 6 Reflexo planar | **Falta** | sem Reflector; rio tem fluxo/brilho desenhado (Fase pesca) |
| 7 Partículas | **Tem** | `Points`/partículas, vaga-lumes, confete, splash — falta teto formal por qualidade auditado |
| 8 Volumétrico | **Falta** | sem cones de feixe (farol/raios entre copas) |
| 9 Velocidade | **Parcial** | voo/lancha rápidos; sem FOV dinâmico/linhas dedicados |
| 10 Color grading | **Parcial** | tone mapping presente; sem grading por mapa/horário nem vinheta |
| Qualidade automática | **Tem** | Automática/Leve/Bonita, DPR adaptativo, mapa atual só desenhado |

## TikTok Mini (canvas)
| Camada | Estado |
|---|---|
| 1–3 Ruído/normal/roughness | Equivalente desenhado parcial (sombreamento, brilho na água); sem padrão procedural reutilizável formalizado |
| 4 Céu | Gradiente + parallax (v1.1.0) |
| 5 Bloom | Glow desenhado em anéis/cristais |
| 6 Reflexo | Brilho/espuma na água; sem espelho desenhado do personagem |
| 7 Partículas | Tem (anel/cristal/pouso/confete) com qualidade adaptativa por FPS |
| 8 Volumétrico | Falta (cone do farol/portal desenhável) |
| 9 Velocidade | Parcial (efeitos de vento/velocidade); sem linhas radiais |
| 10 Grading | Falta overlay/vinheta por trecho |

## Ordem recomendada de atualização (próximas rodadas, uma por vez)
1. **Camada 10 site** — grading por mapa/horário + vinheta leve (barato, visível em tudo).
2. **Camada 1+3 site** — ruído procedural em trilha/areia/pedra + roughness molhado no rio/pedra.
3. **Camada 5 site** — glow sprite em cristais/anéis/portal/vaga-lumes.
4. **Camada 10+9 TikTok** — grading/vinheta + linhas de velocidade (pacote continua leve).
5. **Camada 4 site** — ambiente PMREM procedural por horário.
6. **Camada 2 site** — normal derivado do ruído da rodada 2.
7. **Camada 8 site/TikTok** — cones de feixe.
8. **Camada 9 site** — FOV dinâmico voo/lancha.
9. **Camada 6 site** — reflexo planar só rio da Vila, só Bonita, medido; se reprovar, fica o falso.

Cada rodada segue o protocolo do SKILL.md: backup, linha de base, implementar atrás da qualidade, medir mesmo percurso, partida completa + rede lenta + fraco simulado, antes/depois + vídeo com áudio conferido, produção só com sim.
