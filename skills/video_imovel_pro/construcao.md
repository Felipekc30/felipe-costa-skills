# Seu Serviço de Vídeo de Imóveis — construção e skills aplicadas

Registro de como o sistema foi construído e quais skills guiaram cada parte. Abrir quando for reconstruir, auditar ou estender a página/MCP.

## Skills aplicadas

- **engineering_master_ai** — arquitetura em 3 portas (página + MCP + skill)
  sobre funções puras únicas, testes com evidência antes de declarar pronto,
  relatório feito/provado/pendente.
- **sistema_juridico_mcp** — padrão MCP stdio sem dependências, `mcpServers` sem
  segredo, contrato modelo com aviso de revisão jurídica, `npm test` sem rede.
- **publicador_mcp + publicador_webapp** — MCP + webapp próprio como duas portas
  do mesmo sistema e botão no painel sem mexer no resto; diferença honesta:
  aqui o MCP é sem estado e quem guarda leads é a página (localStorage), e
  não há ação sensível executável — o "approved" é o envio manual dele.
- **seu-auditor_senior** — sem scraping, MCP sem rede (sem superfície SSRF),
  `urlSegura` (só http/https vira link; `javascript:` de JSON importado não
  executa) e `sanitizarLead` na importação/carregamento, registro honesto.
- **mente_magna + mente_magna_web_builder** — score lê percepção/valor
  (posse antes de preço: a prévia já tem o imóvel dele; prova social visível:
  avaliações/nota/Superhost no elogio), persuasão ética sem promessa.
- **web_builder_prospeccao + web_builder_vendas** — 1 a 1 aprovado por ele,
  até ~10/dia, nunca abordar duas vezes (etapa do funil), pacote certo sem
  empurrar o mais caro e âncora honesta na diária real do anúncio.
- **web_builder_conteudo** — luz, clareza e prosperidade no prompt do vídeo e
  nos textos; dor só como contraste rápido, sem cena escura/escassez.
- **video_viral_engine_ai + muse_animation_studio +
  narrated_short_video_production** — prompt com gancho nos 3s (primeiro
  quadro = capa), câmera contínua, mudança visual a cada 2–3s, texto
  sincronizado ao cômodo, roteiro reutilizável e gate de conferir o arquivo
  final (áudio/frames/texto/marca) antes de entregar.
- **muse_3d_motion_engineering** — visual premium com motion leve só
  opacity/transform, sem biblioteca, `prefers-reduced-motion` respeitado e
  sem UI técnica; celular fraco não perde a experiência.
- **web_release_real_conditions_check** — prova no ar por curl com
  cache-busting (página, JS, painel com botão, Seu Sistema Jurídico e home 200);
  painel nunca é cacheado pelo service worker; clique logado no celular
  dele continua sendo a prova final declarada.
- **custom_connector_setup** — conexão futura com a Lupa documentada abaixo,
  sem conectar nada agora.

