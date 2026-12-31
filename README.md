# Skills de IA — Felipe Costa Web Builder

Coleção pública de **41 skills** (playbooks reutilizáveis para agentes de IA) criadas e usadas em produção por **Felipe Costa Web Builder**. Cada skill é um `SKILL.md` autossuficiente — com lab, scripts e referências quando fazem parte do método — que você pode adaptar ao seu negócio: troque os placeholders (`seu-dominio.com.br`, `<seu-preço>`, `(00) 90000-0000`, `seu-worker.workers.dev` etc.) pelos seus dados.

## Como usar

1. Escolha a skill na tabela abaixo e abra o `SKILL.md` dela.
2. Copie a pasta da skill para o diretório de skills do seu agente (ex.: `~/.muse/skills/`, `~/workspace/custom-skills/` ou o equivalente da sua ferramenta).
3. Ajuste os placeholders com os seus dados (domínio, preços, contas) e guarde segredos **fora** do código e do chat — use cofre de segredos/variáveis de ambiente do seu provedor.
4. Peça a tarefa ao agente citando a skill; ele lê o playbook e segue o método, com as travas de honestidade e teste que cada skill exige.

## Avisos honestos

- Skills de segurança são para **auditoria autorizada** e investigação passiva — nunca coletar/testar credenciais de terceiros.
- A skill de carteira é **não-custodial**: frase secreta/chave privada nunca entra em site, chat ou repositório. Cripto envolve risco; teste com valor pequeno.
- Nada aqui promete renda, viralização ou resultado financeiro. Preços citados são placeholders — defina os seus.
- Serviços de terceiros (APIs, nuvens, plataformas) têm termos e limites próprios; confira antes de usar em produção.

## Índice das skills

| Skill | O que faz |
|---|---|
| [auditor_seguranca_senior](skills/auditor_seguranca_senior/SKILL.md) |  |
| [captacao_leads_facebook](skills/captacao_leads_facebook/SKILL.md) | Captação de leads válidos e de valor com anúncios no Facebook/Meta (Lead Ads/formulário de cadastro, página de captura, segmentação específica, qualificação, custo por lead, teste … |
| [claude-departments](skills/claude-departments/SKILL.md) |  |
| [cloudflare_agentes](skills/cloudflare_agentes/SKILL.md) | Base dos agentes do usuário na Cloudflare (decisão dele em 2026-12-26: Cloudflare só para agentes, tudo interligado, 24/7): Worker agentes-exemplo em https://seu-worker.workers.dev… |
| [cloudflare_d1_memoria](skills/cloudflare_d1_memoria/SKILL.md) | Banco D1 'agentes' do usuário na Cloudflare como memória compartilhada dos agentes: tabelas agentes (nome, funcao) e memoria (agente, chave, valor), leitura/escrita via API do cone… |
| [cloudflare_worker_deploy](skills/cloudflare_worker_deploy/SKILL.md) | Publicar e atualizar Workers dos agentes do usuário na Cloudflare via API com o token do cofre seguro (conector seu-conector-cloudflare): upload multipart com metadata (main_module… |
| [efeitos_nomeados_web](skills/efeitos_nomeados_web/SKILL.md) | Catálogo de efeitos de site chamáveis PELO NOME (vista explodida, antes e depois, modo lanterna, distorção líquida, botão venom, vidro estilhaçado, rastro de fotos, retrato de part… |
| [engineering_master_ai](skills/engineering_master_ai/SKILL.md) |  |
| [escola_digital](skills/escola_digital/SKILL.md) | Sua Escola Digital: tecnoproduto do usuário (nome e significado dele, 2026-12-30) que ensina tecnologia pra quem só tem celular, fazendo um projeto real por missão, sem aula chata.… |
| [jogo_empresa_equipe](skills/jogo_empresa_equipe/SKILL.md) | Prédio corporativo particular do usuário dentro do jogo Seu Jogo (seu-jogo.com.br/jogo): equipe de funcionários NPC simulados, cada um especialista de um negócio (Mel/capivara rece… |
| [jogo_visual_cinematografico](skills/jogo_visual_cinematografico/SKILL.md) |  |
| [loja_lookbook_interativo](skills/loja_lookbook_interativo/SKILL.md) | Loja minimalista interativa em dois módulos do mesmo modelo — Módulo 1 Try the Look (carrossel de looks com painel de peças, pins e roda de produto) e Módulo 2 Arara (peças pendura… |
| [mente_magna](skills/mente_magna/SKILL.md) |  |
| [mente_magna_jogo](skills/mente_magna_jogo/SKILL.md) |  |
| [mente_magna_saas_whatsapp](skills/mente_magna_saas_whatsapp/SKILL.md) |  |
| [mente_magna_series](skills/mente_magna_series/SKILL.md) |  |
| [mente_magna_web_builder](skills/mente_magna_web_builder/SKILL.md) |  |
| [meta_manual_boost_targeting](skills/meta_manual_boost_targeting/SKILL.md) |  |
| [muse_3d_motion_engineering](skills/muse_3d_motion_engineering/SKILL.md) |  |
| [muse_animation_studio](skills/muse_animation_studio/SKILL.md) |  |
| [muse_social_team](skills/muse_social_team/SKILL.md) |  |
| [narrated_short_video_production](skills/narrated_short_video_production/SKILL.md) |  |
| [non_custodial_web_wallet](skills/non_custodial_web_wallet/SKILL.md) |  |
| [nvidia_mcp](skills/nvidia_mcp/SKILL.md) | MCP local que conecta na API trial gratuita da NVIDIA (build.nvidia.com/NIM) com a chave do usuário só no cofre seguro/ambiente NVIDIA_API_KEY: status/limites, listar modelos, gera… |
| [offerwall_paid_acquisition](skills/offerwall_paid_acquisition/SKILL.md) |  |
| [poemas_cinematograficos](skills/poemas_cinematograficos/SKILL.md) | Sistema profissional de produção dos poemas cinematográficos virais da Página Seu Perfil de Poemas (@seu-perfil) para Facebook Reels — tela vertical preta com quadro horizontal de … |
| [publicador_mcp](skills/publicador_mcp/SKILL.md) | Servidor MCP nosso (stdio, 14 ferramentas, zero dependências) tipo WoopSocial: contas, mídia, posts multi-plataforma, agendamento, calendário e analytics em ~/workspace/<seu-projet… |
| [publicador_webapp](skills/publicador_webapp/SKILL.md) | Webapp próprio do usuário em ~/workspace/<seu-projeto>/ (Node zero dependências): UI tipo app.woopsocial.com, API REST, upload de mídia, posts/agendamento com worker, calendário, a… |
| [referral_earning_directory](skills/referral_earning_directory/SKILL.md) |  |
| [sistema_juridico_mcp](skills/sistema_juridico_mcp/SKILL.md) | Sistema Seu Sistema Jurídico do Sua Agência Web: servidor MCP (stdio, 15 ferramentas) + painel admin + área do cliente sobre a Edge Function webbuilder-pedidos (rotas /seu-sistema-… |
| [techforge_engineer](skills/techforge_engineer/SKILL.md) | Fábrica profissional de tecnoprodutos do usuário (Sua Fábrica de Tecnoprodutos): transforma ideia simples em produto real e pronto para produção em pequena ou grande escala — SaaS/… |
| [venda_de_leads](skills/venda_de_leads/SKILL.md) | Venda de leads verificados para empresas compradoras (qualificação, precificação por qualidade/exclusividade, proposta, contrato/entrega, pós-venda, ligando à Mente Magna). Funcion… |
| [video_imovel_pro](skills/video_imovel_pro/SKILL.md) | Método do vídeo enviado pelo usuário (Claude + Lupa MCP + Airbnb) adaptado com travas: achar acomodação de diária alta, gerar prévia de vídeo profissional a partir das fotos do anú… |
| [video_viral_engine_ai](skills/video_viral_engine_ai/SKILL.md) |  |
| [web_builder_conteudo](skills/web_builder_conteudo/SKILL.md) |  |
| [web_builder_criacao](skills/web_builder_criacao/SKILL.md) |  |
| [web_builder_prospeccao](skills/web_builder_prospeccao/SKILL.md) |  |
| [web_builder_vendas](skills/web_builder_vendas/SKILL.md) |  |
| [web_release_real_conditions_check](skills/web_release_real_conditions_check/SKILL.md) |  |
| [whatsapp_cloud_api_onboarding](skills/whatsapp_cloud_api_onboarding/SKILL.md) |  |
| [youtube-upload](skills/youtube-upload/SKILL.md) | Envia, agenda e publica vídeos no YouTube (um ou vários canais) pela API oficial. Use sempre que o usuário pedir para postar, subir, agendar ou publicar um vídeo ou Short no YouTub… |

## Licença

MIT — use, copie, modifique e distribua livremente, mantendo o crédito. Veja [LICENSE](LICENSE).
