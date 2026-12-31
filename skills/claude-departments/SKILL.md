# Departamentos Claude

## O que este pacote é

- Leia este índice antes de usar qualquer departamento abaixo.
- Use este pacote como um catálogo de referências do carrossel "Sua equipe inteira no Claude", do Instagram um criador de conteúdo, com 7 departamentos e 42 entradas.
- Entenda o limite principal. Estes não são skills do Muse e a maioria nem é skill do Claude Code. São repositórios do GitHub, e muitos são bibliotecas, listas curadas ou ferramentas comuns.
- Não instale nada a partir daqui sem ler o README do repositório original.
- Saiba que só 19 das 42 entradas conferem com o nome exato no GitHub. As outras 23 estão com nome errado, dono errado ou sem nenhuma evidência. O detalhe está em VERIFICACAO.md e em cada departamento.
- Trate as estrelas do post como desatualizadas. Várias estão muito abaixo ou muito acima do número atual, e o mesmo repositório n8n-io/n8n aparece duas vezes no carrossel com números diferentes.

## Departamentos

- Leia `01-desenvolvimento/SKILL.md` para desenvolvimento com skills, docs e memória.
- Leia `02-design/SKILL.md` para interfaces, artefatos web e diagramas.
- Leia `03-marketing/SKILL.md` para SEO, CRO, anúncios e psicologia de marketing. Nenhum nome deste departamento foi confirmado.
- Leia `04-conteudo-social/SKILL.md` para captura de conteúdo, copy, vídeo e e-mail.
- Leia `05-financas-operacoes/SKILL.md` para finanças, operações, projetos e suporte.
- Leia `06-automacao-agentes/SKILL.md` para agentes, MCP, n8n e bots de Slack, Discord e Telegram.
- Leia `07-dev/SKILL.md` para Claude Code, terminal, Docker, Python e APIs públicas.

## Como usar um repositório deste pacote

- Identifique o departamento e a tarefa do usuário antes de abrir qualquer link.
- Confira o campo de verificação da entrada. Use só entradas marcadas como verificadas sem ressalva, ou use a correção indicada quando houver uma.
- Nunca use um nome marcado como não verificado como se existisse. Diga ao usuário que o nome não foi confirmado e ofereça a alternativa indicada.
- Busque o README no GitHub antes de afirmar como a ferramenta funciona. O padrão é `https://github.com/<dono>/<repositorio>`.
- Leia o README com `browser.open` na página do repositório. Se precisar do texto puro, use `https://raw.githubusercontent.com/<dono>/<repositorio>/main/README.md` e troque `main` por `master` quando a primeira tentativa falhar.
- Aplique só o que o README diz. Não invente conteúdo de SKILL.md, comandos de instalação ou arquivos do repositório.
- Avise o usuário quando o item for uma lista awesome, uma biblioteca ou um site, e não uma skill. Uma lista serve para escolher ferramentas. Uma biblioteca serve para usar no código. Uma skill serve para guiar o agente.
- Separe o que é do Claude Code do que é do Muse. Skills e plugins do Claude Code não são instalados no Muse. Aqui eles servem como referência de método e de documentação.

## O que é skill de verdade neste pacote

- Use como skill real, com SKILL.md próprio, os projetos confirmados na verificação. São eles obra/superpowers, upstash/context7, anthropics/skills, obsidianmd/obsidian-skills, thedotmack/claude-mem e automazeio/ccpm.
- Use como ferramenta ou biblioteca todo o resto que foi verificado, como microsoft/playwright, shadcn-ui/ui, yt-dlp/yt-dlp, n8n-io/n8n e anthropics/claude-code.
- Use como lista de referência os awesome lists verificados, como vinta/awesome-python, docker/awesome-compose e public-apis/public-apis.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.
- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Websites

- [GitHub](https://github.com/) for abrir a página de cada repositório e ler o README antes de usar a ferramenta.
- [Anthropic Agent Skills](https://github.com/anthropics/skills) for o repositório oficial de skills do Claude, que corrige vários nomes errados do carrossel.

## Alternatives for better results

- Prefira o repositório oficial anthropics/skills quando o post indicar um nome da Anthropic que não existe.
- Prefira a skill real de cada tema quando ela existir, em vez da biblioteca solta com o mesmo nome.
- Pergunte ao usuário qual departamento ele quer usar no projeto antes de sair buscando READMEs de todos os 42 itens.
