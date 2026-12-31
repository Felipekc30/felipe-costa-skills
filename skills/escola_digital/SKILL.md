---
name: sua-escola
title: "Sua Escola Digital (tecnoproduto Sua Fábrica de Tecnoprodutos)"
description: "Sua Escola Digital: tecnoproduto do usuário (nome e significado dele, 2026-12-30) que ensina tecnologia pra quem só tem celular, fazendo um projeto real por missão, sem aula chata. V3 (ordem dele 2026-12-30): catálogo de 9 áreas competitivas estilo plataforma de cursos (IA e Agentes, Desenvolvimento Web, Mobile, Dados, Cloud e DevOps, Cibersegurança defensiva, Automação e No-code, Games, Celular Pro) com busca/filtro, 63 missões jogáveis (7 por área), 100% GRÁTIS sem paywall/checkout, projeto final guiado por área e galeria de projetos prontos pra adaptar. Página em seu-dominio.com.br/sua-escola.html (botão ⚡ Sua Escola no seu painel), diagnóstico → área recomendada, XP/progresso/página do aluno no aparelho (migração v1 preservada), mentor de IA Mentor ⚡ funcional de verdade no Worker mentor-sua-escola (Cloudflare Workers AI, cota grátis). Fonte em ~/workspace/<seu-projeto>/ Sem promessa de emprego/renda/certificado."
category: "Work and knowledge"
include_in_prompt: true
---

# Sua Escola Digital

Tecnoproduto Sua Fábrica de Tecnoprodutos aprovado pelo usuário em 2026-12-30 ("pode usar as
skills para complementar a criação de tudo"). **Sua Escola significa "Aprenda
Fazendo"** — palavras dele; usar exatamente assim na marca, sem inventar
outra expansão. Propósito: ensinar tecnologia pra quem só tem celular,
fazendo um projeto real por missão. Formato inspirado em minisite
link-na-bio + trilhas práticas — **não copiar marca, design, textos nem
assets de Keepo/DIO.me** nem de terceiros.

## O que existe (v3 — 63 missões, 2026-12-30)
- **Regra dura do usuário (v2): tudo de graça.** Formato de curso tipo
  plataforma grande (catálogo de áreas competitivas), acesso contrário:
  sem paywall, sem checkout, sem lista de interesse como barreira. Selo
  GRÁTIS no hero e nos cards. WhatsApp só comunidade/novidades rotulado.
- Catálogo com busca + filtro por objetivo e nível; card com nível,
  "tu sai fazendo", nº de missões e projeto final. Áreas (ids antigos
  preservados p/ não quebrar progresso): `celular-pro`,
  `cria-teu-site`=Desenvolvimento Web, `ia-pratica`=IA e Agentes,
  `mobile`, `dados`, `cloud-devops`, `ciberseguranca` (só
  defensiva/ética), `automacao-nocode`, `games` — **7 missões jogáveis
  em cada uma, 63 no total** (v3 completou as missões 4–7 das 8 áreas
  seguindo o roteiro prometido na v2). Roteiro `emBreve` virou **nível 2**
  rotulado em todas, sem botão falso.
- **Projeto final por área** (`PROJETOS_FINAIS`): briefing, checklist de
  entrega, critérios de pronto; na v3 destrava ao concluir as **7
  missões** da área, XP uma vez, entra no portfólio. Quem já tinha
  destravado/concluído na v2 (com 3 missões; Celular Pro com 7) **mantém
  o acesso pra sempre** via `pfLiberadoLegado` na migração — nunca
  relockar projeto final de aluno antigo.
- **Projetos prontos pra adaptar** (`PROJETOS_PRONTOS`, 1 por área):
  pra quem, entregável, passo de adaptação e modelo em texto copiável
  (copiar no aparelho, sem arquivo falso); marcar feito entra no portfólio.
- Estado no aparelho com `migrarEstado` (v1→v2→v3 sem perder XP/concluídas/portfólio; `versao: 3` + `pfLiberadoLegado`).

## O que existia (MVP v1)
- `site/sua-escola.html` + `site/sua-escola.js` no Web Builder (ultravioleta/glass,
  pílula flutuante, onboarding, skeleton, celular fraco reduz qualidade
  sem desligar, reduced-motion respeitado). Botão **⚡ Sua Escola** no seu painel
  — só a linha do botão, nunca refazer o painel.
- Diagnóstico (nome/objetivo/nível/tempo) → trilha recomendada.
  Trilhas: 📱 Celular Pro (7 missões), 🌐 Cria Teu Site (missão 1 +
  em breve rotulado), 🤖 IA na Prática (idem). Missão = objetivo, passo
  a passo tocável, desafio na vida real, quiz comentado, XP uma vez só,
  desbloqueio em ordem, autosave no aparelho (aviso LGPD na página).
- Página do aluno estilo link-na-bio (nome/objetivo/XP/projetos),
  compartilhar via WhatsApp pela própria pessoa.
- ~~Lista de interesse~~ substituída na v2 por comunidade/novidades no
  WhatsApp comercial (00) 90000-0000, rotulada e opcional.
  **Sem preço, sem checkout, sem promessa de emprego, renda ou certificado.**

## Mentor ⚡ — mentor de IA funcional (regra dura)
- IA de verdade no Worker `seu-worker.workers.dev`
  (Cloudflare só pra agente), binding Workers AI, cota grátis
  10.000 neurons/dia (no free, acabou = para, não cobra), D1 `agentes`
  pra cota 40/IP/dia e registro do agente `mentor-sua-escola`.
- Modelos: principal `@cf/google/gemma-4-26b-a4b-it`, reserva
  `@cf/ibm-granite/granite-4.0-h-micro`. Llama 3.2-3b e 3.1-8b foram
  desligados pela Cloudflare em 2026 — não voltar pra eles.
- Avatar flutuante animado (flutua, pisca, acena, balão), **só chat
  flutuante**, sem bloco embutido. Apresentação: "sou o Mentor, mentor do
  Sua Escola Digital".
- Guardrails (system prompt em `worker/worker.js`): pt-BR simples,
  ensina fazendo passo a passo, pergunta de verificação, conhece
  nome/objetivo/área/missão/projeto final/XP (contexto mínimo), sabe que
  o Sua Escola é 100% grátis e que cibersegurança é só defensiva, **nunca pede
  senha/código**, alerta de golpe/Pix, sem promessa de emprego/renda,
  fora do tema redireciona com gentileza, não inventa botão/preço.
- CORS só seu-dominio.com.br (+www); mensagem ≤600, histórico
  ≤6. Falha/cota = mensagem honesta ("meu cérebro descansou…").
  **Nunca substituir por robô local fingindo ser IA.**
- Segredo nenhum em código/chat/print; token Cloudflare só pelo cofre.

## Currículo — regras pra área/missão/projeto novo
- Área nova entra em `TRILHAS` (=`AREAS`) com `nivel, saiFazendo,
  objetivos[], niveis[]`, 7 missões jogáveis (padrão v3), `emBreve` de
  nível 2, entrada em `PROJETOS_FINAIS` e 1 item em `PROJETOS_PRONTOS`.
  Id de área/missão existente nunca muda (progresso salvo depende dele).
- **Nível 2** (missões 8+): nasce do roteiro `emBreve` já prometido —
  mantém o título anunciado, ids novos no padrão da área (ex.: `da8`),
  progressão intermediário→avançado preparando projeto maior. Ao subir o
  total de missões de uma área, projeto final de quem já destravou NUNCA
  relocka: replicar o padrão `pfLiberadoLegado`/`MISSOES_JOGAVEIS_V2`
  pra nova versão e testar a migração nos dois sentidos (legado mantém,
  aluno novo segue a regra nova).
- Projeto final: briefing + checklist ≥3 + critérios de pronto + XP;
  destrava só com as 7 missões da área concluídas (ou legado de versão anterior).
- Projeto pronto: modelo em texto copiável de verdade, adaptação em
  passos, sem baixar arquivo falso nem promessa de renda/emprego.
- Onde precisar de PC/loja paga, dizer honesto e dar alternativa no
  celular quando existir. Cibersegurança só defensiva/ética.
- Missão curta (5–10 min), feita **no celular da pessoa**, terminando em
  projeto real nomeado (perfil pronto, catálogo no ar, texto postado).
- Estrutura obrigatória no array de trilhas (`sua-escola-dados-1/2.js`, lido como `TRILHAS` no `sua-escola.js`): `id, titulo,
  tempo, xp, objetivo, projeto, passos[≥4], desafio, quiz{pergunta,
  opcoes[3], correta, comentario}`. Linguagem simples, termo técnico
  explicado na hora, exemplo de negócio local/vida real.
- Segurança entra sempre que tocar Pix/senha/link (conferir no app
  oficial, código nunca se passa). Nada ilegal, spam ou cópia de marca.
- Missão que ainda não existe = lista `emBreve` rotulada, sem botão falso.
- Persuasão ética (mente_magna): clareza e prova do projeto feito, sem
  urgência falsa, depoimento inventado ou número fictício.

## Deploy e testes (obrigatório)
1. Backup datado antes de mexer em site/painel/deploy
   (`backup-antes-sua-escola-AAAA-MM-DD` no padrão da casa).
2. `node --check site/sua-escola.js worker/worker.js` e
   `node ~/workspace/<seu-projeto>/`.
3. Página só pelo `pedidos/deploy-site.py` (`sua-escola.html`/`sua-escola.js`/
   `sua-escola-dados-1.js`/`sua-escola-dados-2.js` no FILES); cérebro só pelo
   `worker/deploy.py`. **Lição v3:** o upload do deploy passa o arquivo em
   base64 por argumento de comando (limite ~128 KB por argumento) — arquivo
   acima de ~98 KB quebra com "Argument list too long". Por isso as trilhas
   moram em `sua-escola-dados-1.js` (Celular/Web/IA/Mobile/Dados) e
   `sua-escola-dados-2.js` (Cloud/Segurança/Automação/Games), carregados ANTES do
   `sua-escola.js` no HTML e nos testes; missão nova entra no arquivo da área e
   nenhum arquivo do Sua Escola pode passar de ~90 KB.
4. Conferir ao vivo: HTTP 200 de sua-escola.html, sua-escola.js e endpoint do Mentor;
   botão ⚡ Sua Escola no HTML do painel ao vivo; index/seu-tecnoproduto/pedidos-admin
   continuam 200. Testar o Mentor com 3 perguntas (missão, fora do tema,
   pedindo senha/código) e trazer as respostas reais.
5. Não chamar de pronto pela prova em código: sensação final é o o usuário
   no celular dele (abrir, diagnóstico, missão 1, perguntar ao Mentor).

## Travas
Nada gasto/publicado fora do aprovado sem o sim dele; domínio novo não;
v2 é grátis por ordem dele — pagamento/paywall só com ordem nova
explícita; conta do aluno no servidor só com RLS/LGPD desenhados; tráfego
só depois da confirmação dele no aparelho.

## V4 — prática literal + 9 agentes especialistas (ordem do usuário, 2026-12-30 20:18)
Palavras dele: "as pessoa tem que aprender na pratica literalmente ok
fazendo o bagulho acomtecer errando e fazendo de novo cria agente de ia
para cada ensino com todo o conhecimento de technoligia do mundo para esse
projeto ok os usuario tem que sair dela sabendo de verdade ok".
- **Pedagogia: fazer → errar → feedback específico → dica progressiva
  (leve → forte → exemplo resolvido) → refazer sem punição → provar.**
  Missão só conclui com entregável produzido e registrado (evidência) +
  quiz acertado (+ laboratório da área quando a missão tem lab). XP uma
  vez só, na conclusão real. Botão "treinar de novo" em missão concluída
  (refaz quiz/lab sem duplicar XP). Tentativas/erros/dicas/labs/treinos
  registrados no estado (`tentativas`, `entregaveis`, `labs`,
  `evidenciasProjeto`, `versao: 4`; migração preserva tudo, missão já
  concluída em versão antiga continua concluída sem re-provar).
- **Laboratório prático por área (9)**, em missão 4–7, no celular, sem
  serviço pago, erro com consequência visível e caminho de correção:
  Celular Pro cp5 bio+catálogo com prévia; Web cs4 mini-editor HTML com
  prévia ao vivo; IA ia4 testar/refinar prompt (validação local + resposta
  real da Nina); Mobile mb4 montar fluxo de telas; Dados da5
  mini-planilha com gráfico/campeão; Cloud cl6 simulador de publicação;
  Segurança sg6 simulador de golpe; Automação au4 montar fluxo na ordem;
  Games gm5 ajustar parâmetros e jogar (canvas). Validadores puros em
  `validarLab`/`registrarLab` no sua-escola.js, testados.
- **9 agentes especialistas + Mentor coordenador**, mesmo Worker mentor-sua-escola,
  parâmetro `agente` escolhe o system prompt especialista (domínio
  profundo da área + currículo/missões/projeto + guardrails + pedagogia:
  não entrega resposta, pergunta, dá dica, manda refazer, avalia
  entregável contra a rubrica). Mapa: celular-pro = Bia do Celular 📱
  (bia-celular); cria-teu-site = Rafa Web 🌐 (rafa-web); ia-pratica =
  Nina IA 🤖 (nina-ia); mobile = Leo App 📲 (leo-app); dados = Duda
  Dados 📊 (duda-dados); cloud-devops = Caio Nuvem ☁️ (caio-nuvem);
  ciberseguranca = Sara Escudo 🛡️ (sara-escudo, só defensiva);
  automacao-nocode = Fred Fluxo ⚙️ (fred-fluxo); games = Gabi Game 🎮
  (gabi-game); geral = Mentor ⚡ (teco). Chat abre com o agente da
  área/missão atual (avatar/nome/cabeçalho mudam), contexto leva
  entregável e tentativas/erros. Honestidade: conhecimento amplo do
  modelo + currículo Sua Escola, nunca "sabe tudo do mundo" nem infalível.
- **Projeto final com rubrica:** checklist completo + evidência registrada
  contra os critérios (auto-checagem guiada + botão de avaliação do
  especialista); portfólio guarda a evidência de missão e projeto.
  Sem certificado/emprego prometido — a prova é o projeto funcionando.
- Como adicionar nível 2: novas missões entram como missões 8+ da área
  (ids novos, nunca reusar), lab novo em `LABS` com validador puro +
  teste, agente da área ganha o tema no prompt do Worker; contadores e
  `?v=` sobem juntos. Arquivos do Sua Escola abaixo de ~90 KB (limite do
  upload base64 do deploy).

## V5+V6 — GitHub real + cursos completos (ordens do usuário, 2026-12-31)
- **Prova fora do Sua Escola:** laboratório/simulador é treino; o que vale é o
  repositório público do aluno no GitHub (commits, projeto publicado),
  conferido de verdade pela API pública sem token/senha (nunca pedir;
  parser rejeita token colado). Projeto final exige repo verificado;
  quem concluiu antes mantém. Módulo: `site/sua-escola-github.js` (tarefas,
  critérios, modelos de repo/README, verificação, feedback errar/refazer,
  HTML da seção). Limite API sem login: 60/h por IP, mensagem honesta.
- **Curso completo por área** (`site/sua-escola-curso-1/2/3.js`): ementa em
  3 módulos, aula completa por missão (objetivo, conceito+analogia,
  exemplo resolvido, prática guiada, desafio real GitHub com entregável/
  critério, erros comuns, glossário), desafios em escada e próximos
  passos honestos. Pesquisa nossa antes de escrever (fontes na
  especificação); prompt reutilizável em
  `sua-fabrica-projetos/sua-escola/docs/prompt-conhecimento-area.md`.
- **Como adicionar/expandir área:** pesquisar → escrever curso no formato
  sua-escola-curso-*.js → tarefa GitHub em sua-escola-github.js → prompt do especialista
  no Worker (ementa+erros+tarefa) → testes de estrutura → deploy só pelo
  deploy-site.py (arquivos <~90 KB, `?v=` sobe junto) e Worker pelo
  worker/deploy.py. Estado versao 5; migração nunca perde progresso.

## MISSÃO MASTER + produção Cloudflare (ordens do usuário, 2026-12-31)
- Sua Escola virou escola digital: **10 escolas, catálogo de 53 cursos**
  (`site/sua-escola-escolas.js`), **12 cursos jogáveis / 84 aulas** (novos: SaaS
  `web-apps-saas`, Programação `programacao`, Blockchain `blockchain` em
  `sua-escola-novo-*.js`, cada um com curso didático, tarefa GitHub, projeto final
  e especialista próprios), navegação Início|Escolas|Cursos|Sua Escola LAB|
  Projetos|Certificados|Meu Aprendizado, claro/escuro.
- **Sua Escola LAB**: 12 laboratórios guiados de construção real (briefing,
  arquitetura+porquê, etapas, código explicado, testes, correções,
  evidência no portfólio). **Mentor 2.0**: 6 modos (Professor, Desenvolvedor,
  Revisor, Arquiteto, Mentor, Orientador) no mesmo Worker; 12 especialistas
  + Mentor. **Certificado Sua Escola** só com curso+avaliações+projeto final (repo
  verificado), ID único + QR/link de validação por integridade, carga
  horária estimada identificada, **sem reconhecimento oficial**.
- Conta/banco/admin: desenho pronto em `docs/banco/` (SQL `escola_digital_*` + RLS) e
  `docs/painel-admin-especificacao.md`, **não aplicado/exposto** — depende
  da decisão do usuário (Supabase dedicado recomendado x tabelas isoladas).
  Estado local versao 6, migração sem perda. Testes 674/674.
- **Produção oficial/divulgação no Cloudflare** (exceção expressa dele):
  https://seu-worker.workers.dev (Worker assets
  free, `producao/deploy-cloudflare.py`). Web Builder continua em
  seu-dominio.com.br/sua-escola.html (botão do painel). Publicar os dois
  em sincronia + Worker do Mentor (CORS nas duas origens). Kit de divulgação
  em `docs/divulgacao-lancamento.md`; postar só com aprovação dele.
- Arquivos novos do Sua Escola entram no FILES do deploy-site.py E na lista
  ARQUIVOS do deploy-cloudflare.py; nenhum arquivo >~90 KB (sua-escola.js perto do
  teto: extrair módulo novo em vez de crescer).
