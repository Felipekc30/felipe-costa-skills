---
name: poemas_cinematograficos
description: Sistema profissional de produção dos poemas cinematográficos virais da Página Seu Perfil de Poemas (@seu-perfil) para Facebook Reels — tela vertical preta com quadro horizontal de cinema no centro, fios dourados ligando corações, texto branco central 2-4 palavras, voz masculina grave persuasiva, 6 cenas, sem CTA. Regra visual inegociável definida por o usuário em 2026-12-19.
---

# Seu Perfil de Poemas — Poemas Cinematográficos Virais

Destino: Página do Facebook Seu Perfil de Poemas (@seu-perfil, page_id <id-da-sua-pagina>).
ESCOPO (o usuário, 2026-12-19): esta regra é SÓ para a Seu Perfil de Poemas. Não aplicar a nenhuma outra página/perfil/série — Universo, Mistérios, Sua Série de Saúde, Sua Série de Mente, Dinheiro, Sua Série, Cat Hiden, quiz e reels dos negócios continuam cada um no seu formato próprio.
Referência visual: print de o usuário em `~/workspace/<seu-projeto>/` — abrir e comparar o frame final com ele antes de entregar. Se não estiver visualmente igual, corrigir a edição antes de entregar.
Produção segue também `~/workspace/<seu-projeto>/` (limite de geração, mix de áudio em etapas, conferência do MP4 final).

## Regra visual inegociável

- Vertical 9:16, 1080x1920, fundo PRETO sólido.
- Ilustração horizontal centralizada, ~88% da largura, cantos arredondados, proporção interna ~16:10. É uma tela de cinema horizontal dentro da tela vertical preta.
- NUNCA vídeo/imagem em tela cheia vertical. NUNCA fotografia comum, banco de imagens, fundo colorido, moldura decorativa.
- Fundo artístico escuro: verde profundo, marrom, azul-noturno, sombras suaves; luz dourada quente no centro.
- Personagens humanos pequenos, minimalistas e simbólicos, afastados.
- Fios dourados luminosos saindo da região do coração e conectando os personagens.
- Atmosfera misteriosa, profunda, emocional, cinematográfica. As 6 cenas parecem partes do mesmo filme, com continuidade visual e narrativa.

## Animação

Zoom cinematográfico muito lento; movimento delicado dos fios dourados; brilho pulsante nos pontos de conexão; pequenas partículas luminosas; transições suaves entre as 6 cenas; iluminação emocional sincronizada com os momentos importantes. Evitar movimento exagerado, animação infantil e efeito excessivo.

## Texto na tela

No centro da ilustração: branco, sem serifa, negrito forte, alta legibilidade, 2 a 4 palavras por exibição, sincronização rigorosa com a narração (ex.: "Entre todas" / "As histórias" / "Que a vida" / "Me permitiu viver" / "Você foi" / "A mais bonita.").
Proibido: legenda inferior, legenda amarela, título de abertura, capa-título, cartão final.

## Narração

Voz masculina brasileira grave, madura, emocional, firme, persuasiva e natural — sensação de falar com uma única pessoa. Pausas estratégicas, respirações naturais, ênfase nas palavras importantes.
Voz fixada no EP01 v2 (2026-12-19, testadas 4 vozes graves): Roberto `avocado_v2:vdc_3756_pt_br`, speed ~80, respiros entre frases. Não usar a voz documental das séries (`avocado_v2:vdc_2561_pt_br`).
Música de fundo (ordem de o usuário, 2026-12-19 — é o som de fundo que retém quem assiste): OBRIGATÓRIA em todos os vídeos novos, emocionante e escolhida/criada conforme o tema do vídeo, pensada para retenção. Não é pad genérico baixinho: é trilha instrumental original (piano/cordas/cello, sem letra) com arco emocional — entrada suave já no gancho (primeiros 3s), crescimento na virada (cena 4) e pico/resolução no final memorável (cena 6), respiro antes da frase final. Tema guia o clima: saudade/mãe/pai = piano melancólico + cordas quentes; fé = piano luminoso crescendo como amanhecer; recomeço/superação = piano que sobe e ganha força; amor = piano romântico delicado; gratidão = caloroso e leve. Variar a trilha entre episódios (banco em `~/workspace/<seu-projeto>/`), nunca repetir a mesma em episódios seguidos. Só música original/criada por nós ou livre de direitos comprovada — nunca música comercial famosa (derruba monetização/originalidade). Mix: música audível e presente, sempre abaixo da voz (voz na frente, ducking nas frases, música respira nas pausas), conferir no MP4 final que a trilha se ouve de verdade no celular.

## Estrutura (60-90s, 6 cenas)

1. GANCHO — frase extremamente forte nos primeiros 3 segundos.
2. CONEXÃO — lembrança, sentimento ou experiência humana.
3. PROFUNDIDADE — emoção com palavras simples e profundas.
4. VIRADA — mudança emocional que faz refletir.
5. CONEXÃO COM QUEM ASSISTE — falar direto com a pessoa.
6. FINAL MEMORÁVEL — frase curta, original e impactante.

Poema 100% original; nunca copiar poema/roteiro/texto de outro criador. Proibido pedir curtida, comentário, seguidor ou compartilhamento — no vídeo e na descrição. Vai direto no poema; nesse modelo já converte demais.

## Produção das 6 cenas

Cada cena: ilustração horizontal própria, coerente com a anterior, personagens e fios dourados representando a emoção narrada, prompt individual de imagem, movimento/transição definidos, texto sincronizado. Consistência artística entre todas. Sondar geração com 1 imagem primeiro; nunca rebaixar formato sem avisar o usuário.

## Entrega obrigatória por episódio

Vídeo final MP4 1080x1920, 60-90s, áudio sincronizado, sem marca d'água, pronto para Reels — produzido de verdade (imagens, animação, narração, música, edição, exportação), nunca só roteiro/storyboard/apresentação. Se uma etapa não for executável, informar a limitação e usar a melhor alternativa, sem afirmar que concluiu o que não produziu.
Junto: título original; poema completo; narração dividida em frases; texto na tela em blocos de 2-4 palavras; cronograma de tempo; descrição das 6 cenas; 6 prompts de imagem; instruções de animação/transição; direção de voz e trilha; descrição do Facebook começando com "Leia 👇" (poema em parágrafos curtos, hashtags #poemas #poesias #poema #poesia #reflexão + 2-3 do tema, sem CTA); frames de prova.
Conferências no MP4 final: frames AAC + volumedetect, texto na tela contra o roteiro, frame comparado à referência.

## Fluxo

- o usuário informa o tema → criar imediatamente poema original e produzir o vídeo completo.
- Sem tema → perguntar o assunto do episódio.
- Publicação só após aprovação dele (cartão do sistema em cada post); rótulo de IA é dele, pelo app.
- Destinos (ordem de o usuário, 2026-12-20): cada episódio novo sai nos DOIS perfis da Seu Perfil — Página do Facebook Seu Perfil de Poemas (@seu-perfil, page_id <id-da-sua-pagina>) E Instagram @seu-perfil (conectado neste chat; conferir account-id com `instagram-cli accounts`, postar com capa-ig.jpg extraída do vídeo). Continuar gerando em levas, só parar quando ele mandar.
- Arquivos em `~/workspace/<seu-projeto>/`. EP01 v1 (vertical cheio) foi rejeitada — nunca postar; vale a v2 em `ep01-v2/`.
