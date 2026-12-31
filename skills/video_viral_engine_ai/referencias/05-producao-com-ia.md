# 05 — Produção com IA

> IA é meio de produção, não autor do conceito. Conceito, roteiro e direção vêm antes; a geração executa o storyboard.

## Objetivo
Transformar briefing + roteiro + storyboard em vídeo final com imagem, movimento, narração/diálogo, efeitos, trilha e legendas coerentes — sem retrabalho por falta de planejamento e sem declarar pronto o que não foi conferido.

## Método passo a passo
1. **Conceito fechado** — briefing aprovado (`modelos/briefing-conceito.md`) e roteiro cronometrado (`modelos/roteiro.md`) antes de gerar qualquer cena.
2. **Storyboard** — uma linha por cena em `modelos/storyboard-cenas.md`: função, enquadramento, prompt, movimento, áudio. Cena sem linha no storyboard não é gerada.
3. **Prompts por cena** — prompt descreve: assunto + ação + enquadramento + luz + estilo + o que evitar. Personagem entra pela descrição canônica da ficha (módulo 04). Um prompt por cena; nada de prompt genérico reaproveitado mudando uma palavra.
4. **Movimento** — defina o movimento da cena (ação do personagem/objeto) e o da câmera separadamente. Cena "viva" = algo se move com sentido, não só zoom em imagem parada (salvo formato que pede isso).
5. **Narração** — grave/gerar com a voz fixa da série, texto final do roteiro, ritmo conferido. Gere a narração antes da edição fina: ela manda nos tempos dos cortes.
6. **Diálogos** — quando houver, voz por personagem conforme a ficha; confira pronúncia de nomes e números ouvindo o arquivo, não lendo o texto.
7. **Efeitos sonoros** — só os que a cena pede (impacto, ambiente, transição). Efeito em tudo vira ruído.
8. **Trilha** — instrumental, original ou licenciada para o uso, sempre **abaixo** da voz (voz inteligível é inegociável). Confira no arquivo final, não na prévia da ferramenta.
9. **Legendas** — sincronizadas com a fala, legíveis (contraste, tamanho), sem erro de ortografia/nome/número. Legenda automática sem revisão é erro proibido.
10. **Edição/montagem** — siga o módulo 06 (ritmo e cortes) e feche com o gate de `modelos/checklist-qualidade.md`: renderizado, áudio conferido no arquivo final, frames comparados, capa embutida quando o formato pede.

## Critérios de decisão
- Cada cena gerada corresponde a uma linha do storyboard (função + prompt)?
- A narração manda nos tempos, ou os cortes estão "sobrando" imagem?
- Voz inteligível sobre a trilha em qualquer trecho, inclusive no celular com volume baixo?
- Alguma cena destoa em estilo/consistência? Regerar antes de montar, não corrigir na edição.
- Limite de geração da ferramenta atingido? Prepare roteiro/prompts/vozes e agende a retomada — nunca rebaixar o formato (ex.: imagem parada) sem decisão do usuário.

## Erros proibidos
- Gerar cenas antes de roteiro/storyboard e montar "com o que saiu".
- Declarar pronto sem ouvir o áudio do **arquivo final** (episódio já saiu mudo por mix quebrado — conferir frames de áudio e volume do MP4 final).
- Legenda com erro, trilha cobrindo a voz, efeito sonoro sem função.
- Marca d'água de ferramenta no vídeo final quando o formato exige limpo.
- Usar música, imagem ou voz sem direito de uso; imitar voz/rosto de pessoa real (módulo 09).
- Esconder que é conteúdo sintético quando a plataforma pede declaração (módulo 07).

## Aplicação às frentes do usuário
- **Universo/Mistérios (90s, Cenas Vivas):** 1080×1920, narração pt-BR na voz fixa da série, legendas amarelas, capa embutida, cena do objeto falado em movimento; conferência de áudio do MP4 final obrigatória antes de entregar/postar.
- **Sua Série de Saúde:** mesmo pipeline documental; atenção extra à precisão do texto narrado (termo errado vira desinformação de saúde).
- **Sua Série:** clipes ultra-realistas atuando (~6 × 10s), sem marca d'água, legendas sem erros, capa com título, gancho nos 3s, convite final. Imagem parada/Ken Burns não substitui clipe.
- **Seu Perfil:** 6 cenas no formato fixo, voz grave fixa, trilha instrumental original audível sob a voz, texto branco grosso 2–4 palavras, sem CTA.
- **YouTube Seu Canal:** imagens em movimento + elementos na tela, fundo estilo Van Gogh no padrão do canal; gato gigante/palito consistentes (módulo 04); roteiro/áudio em inglês nas séries em inglês.
- **Web Builder:** produção orientada a conversão — produto/negócio em destaque, luz e prosperidade, texto curto e legível, CTA final claro; conferir no celular fraco antes de aprovar.
