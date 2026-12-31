# Web Builder — Prospecção de Empresas sem Site

Sistema de prospecção do **Sua Agência Web** (seu-dominio.com.br): encontrar empresas locais em qualquer estado do Brasil que ainda não têm site próprio, preparar a abordagem e fechar a venda — com o **site do usuário como intermediador de tudo**: a prévia personalizada encanta, o pedido entra pelo site, o pagamento cai pelo site. Sem o site, nada anda.

## Regras inegociáveis

- **Nunca enviar mensagem sem o o usuário aprovar texto e lista** (regra da web_builder_vendas). O sistema encontra, qualifica e prepara; quem envia é o o usuário, tocando no link pronto.
- **Nada de spam em massa nem automação de WhatsApp** que arrisque o número dele. Abordagem 1 a 1, personalizada, volume diário pequeno e humano (sugerido: até ~10/dia).
- **Só afirmar "sem site" com base nos dados retornados** (campo de links/site ausente, ou só Instagram/Facebook/linktree/iFood/marketplace). Ausência de dado = "não confirmado". Site improvisado (Canva, linktree) é categoria própria: oportunidade de upgrade, não "sem nada".
- Nunca inventar faturamento, nota, telefone ou dado da empresa. Preços só os oficiais (197/397/697, manutenção 97/mês opcional).

## Fluxo completo

1. **Escolher estado/cidade + nicho** com o o usuário (ex.: restaurantes em sua cidade, AC). Um estado por rodada, um nicho por lista.
2. **Buscar empresas**: busca de lugares (`local-search --query "<nicho>" --location "<cidade, UF>"`, complementar com browser.search) e detalhes dos candidatos (`places details <ids> --summary`) para telefone, links, nota e avaliações. Ver conector Places.
3. **Filtrar sem site próprio**: manter quem tem telefone (ideal celular/WhatsApp) e (a) nenhum link, (b) só rede social/linktree/marketplace, ou (c) site improvisado sem domínio próprio. Descartar fechados, fora do nicho e sem telefone (anotar à parte).
4. **Pontuar**: avaliações e nota (movimento aparente), presença social ativa, telefone celular, endereço em área comercial. Ordenar a lista da melhor para a pior oportunidade.
5. **Gerar abordagem com o site no meio**: para cada empresa, link de **prévia pré-preenchida** já montada com nome/nicho/cidade/WhatsApp dela:
   `https://seu-dominio.com.br/previa.html?nome=<nome>&nicho=<restaurante|loja|barbearia|petshop|clinica|servicos|outro>&cidade=<cidade - UF>&whats=<telefone>`
   (parâmetros opcionais: plano, slogan, horario). Mensagem curta de WhatsApp: apresentação do usuário, dor específica observada (sem site / só linktree / cardápio no Canva / taxa de marketplace), link da prévia, preço de entrada e pergunta aberta. Entregar como link `wa.me/<telefone>?text=<mensagem>` pronto para o o usuário tocar e enviar.
6. **Conversa**: respostas seguem o kit existente (~/workspace/<seu-projeto>/) e a skill web_builder_vendas (conta da perda, plano certo, objeções).
7. **Fechamento pelo site**: cliente convencido cai no fluxo do site — prévia → pedido.html (dados + fotos) → fábrica produz (web_builder_criacao) → aprovação em acompanhar.html → Mercado Pago → entrega. O o usuário é avisado por push a cada pedido/pagamento.
8. **Registro**: salvar cada rodada em ~/workspace/<seu-projeto>/<cidade>-<uf>-<nicho>.md com data, estado, nicho e status por empresa (a abordar / abordada em <data> / respondeu / fechou / sem interesse). Antes de nova rodada, conferir registros para **nunca abordar duas vezes** a mesma empresa.

## Limites honestos

- Dados de mapa podem estar desatualizados (empresa fechou, trocou de número, já fez site). Confirmar o essencial antes de abordar; se a empresa disser que já tem site, agradecer e registrar.
- Telefone do mapa nem sempre é WhatsApp; se não for, registrar e seguir para a próxima.
- Prévia é ilustrativa (itens/fotos de exemplo do nicho); dizer isso na conversa se perguntarem.
- Resultado não é garantido: prospecção é volume com personalização, medindo resposta por rodada para ajustar nicho/cidade/mensagem.
