# Web Builder — Fábrica de Sites Completos

Fábrica de entrega do **Sua Agência Web** (seu-dominio.com.br): a partir do briefing — ou da configuração que o cliente montou na prévia ao vivo (seu-dominio.com.br/previa.html) — produzir o site **completo, publicado e 100% funcional** do cliente, de qualquer ramo, dentro do plano contratado. O relógio do prazo (2h Landing Page, 4h Site Completo, 6h App Web) só corre com **briefing completo + pagamento combinado**.

## Planos e escopo (não entregar fora do plano sem o o usuário aprovar)

- **Landing Page — R$ <seu-preço>**: página única responsiva, botão de WhatsApp com mensagem pronta, formulário de contato, SEO básico. Não inclui sistema de pedidos/cardápio online completo, páginas extras, blog nem login. (Itens com "pedir no WhatsApp" por item são contato, não sistema de pedidos.)
- **Site Completo — R$ <seu-preço>**: até 5 páginas (início, serviços, sobre, galeria, contato), blog, galeria, WhatsApp + formulário, SEO avançado com dados estruturados de negócio local. Não inclui pedidos com pagamento online nem login de clientes.
- **App Web — R$ <seu-preço>**: login/cadastro, banco de dados, painel administrativo, integração via API, código-fonte entregue. Segurança obrigatória: nenhuma chave secreta no frontend, painel restrito por papel no banco, testar como usuário comum e como admin antes de entregar. App Web nunca é "automático sem conferência".
- **Manutenção — R$ <seu-preço>/mês** opcional, cancelável sem multa. Mudança maior fora da manutenção: preço fechado combinado antes.

## Entrada: briefing ou prévia

Briefing mínimo: nome do negócio, ramo, cidade/bairro atendido, WhatsApp de pedidos, logo (ou autorização para texto-logo simples), fotos reais, cardápio/serviços com preços, horário, endereço, Instagram, domínio existente ou a registrar **no nome do cliente**. Se veio da prévia, a configuração (plano, nome, nicho, cor, cidade, horário, itens) é a base — confirmar fotos, preços e domínio antes de construir. Faltando item essencial, pedir uma vez só em lista curta. Nunca inventar preço, horário, endereço nem usar foto de banco como se fosse do negócio.

## Módulos por ramo (montar conforme o nicho, sempre funcionais)

- **Restaurante/lanchonete/pizzaria**: cardápio por categorias com preços, item com botão de pedir, montagem do pedido que cai formatada no WhatsApp do dono, horário, endereço com mapa, área de entrega se informada.
- **Loja/varejo**: catálogo por categorias, produto com foto/preço/botão de pedir no WhatsApp, promoções, formas de pagamento aceitas (informadas pelo cliente, sem checkout online fora do App Web).
- **Barbearia/salão/estética**: serviços com preço e duração, agendamento pelo WhatsApp com mensagem pronta (serviço + dia/hora desejados), galeria de trabalhos, profissionais se informados.
- **Pet shop/veterinária**: serviços (banho, tosa, consulta), produtos em destaque, agendamento pelo WhatsApp, emergência se houver.
- **Clínica/saúde**: especialidades, profissionais, convênios somente se confirmados pelo cliente, agendamento pelo WhatsApp/formulário, endereço e horário. Nenhuma promessa de resultado de tratamento.
- **Serviços em geral** (oficina, eletricista, frete, limpeza etc.): serviços, área atendida, orçamento pelo WhatsApp com mensagem que já pergunta o essencial, antes/depois somente com fotos reais autorizadas.
- **Outro ramo**: adaptar os blocos acima ao que o negócio vende e à ação principal (pedir, agendar, orçar ou chamar).

## Componentes funcionais padrão

- Botão flutuante de WhatsApp sempre visível, mensagem pré-preenchida com contexto da página/item.
- Formulário de contato que entrega de verdade (WhatsApp formatado ou e-mail do cliente) com confirmação visível ao enviar — formulário que não entrega é defeito, não entrega.
- Mobile primeiro: maioria chega pelo celular via Instagram/WhatsApp. Carregamento rápido, texto legível sem zoom, botões grandes.
- Identidade do cliente (cores/logo dele), nunca clone do site do usuário nem de outro cliente. Nada de texto de preenchimento, foto quebrada ou link morto.
- SEO: title/description por página, Open Graph com imagem, dados estruturados de negócio local no Site Completo, sitemap e robots. Nunca prometer posição no Google.
- Acessibilidade básica: contraste legível, alt nas imagens, navegação por teclado nos elementos principais.

## Construção e publicação

1. Construir em pasta própria do cliente em ~/workspace/<seu-projeto>/<nome-do-negocio>/ (fontes guardadas para manutenção).
2. Publicar na Vercel (padrão atual) e ligar o domínio do cliente; conferir HTTPS e www redirecionando. Domínio sempre no nome do cliente — ele nunca fica refém.
3. Sem domínio ainda: entregar em link temporário funcional e deixar o passo do domínio combinado com o o usuário, dizendo isso com clareza na entrega.

## Conferência 100% funcional (antes de declarar entregue)

Testar no endereço real publicado, não só no arquivo:
- Todas as páginas e links abrem; menu e navegação funcionam no celular e no computador.
- Botão de WhatsApp abre conversa no número certo, com a mensagem certa, em cada item/página.
- Formulário envia e a confirmação aparece; pedido montado chega formatado.
- Preços, horário, endereço e telefone batem com o briefing, caractere por caractere.
- Título/descrição aparecem certos ao compartilhar o link; imagem de compartilhamento carrega.
- App Web: login, cadastro, painel e permissões testados com usuário comum e admin; nenhuma chave secreta no código do navegador.
Só declarar entregue depois dessa conferência. Site "pronto" no arquivo não é site entregue.

## Entrega e registro

- Entregar ao usuário: link final no ar, plano entregue, o que entrou e o que ficou de fora do plano (para repassar ao cliente sem surpresa), e pendências do cliente (fotos, domínio, textos) se houver.
- Ajustes de texto/foto na entrega fazem parte. Depois: manutenção de R$ <seu-preço>/mês se contratada, ou mudança com preço fechado.
- Registrar cliente, ramo, plano, domínio, data de entrega e pasta das fontes para follow-up, manutenção e pedido de indicação.
- Cross-sell natural depois da entrega: Sua Plataforma SaaS (atendimento automático no WhatsApp) — sem prometer como funcionando enquanto o atendimento real não estiver provado.

## Efeitos nomeados e micro-UX (2026-12-30)
Catálogo chamável pelo nome + regras de velocidade percebida na skill `efeitos_nomeados_web` (10 efeitos: vista explodida, antes e depois, modo lanterna, distorção líquida, botão venom, vidro estilhaçado, rastro de fotos, retrato de partículas, scroll que enche, paralaxe 3D; mais barras de menu, 20 coisas de sistema, 10 detalhes de design e 9 regras pra parecer rápido). A prévia e o site do cliente já carregam `efeitos-nomeados.js/css`: cada um dos 25 nichos tem um efeito-assinatura próprio depois do hero, sem mudar plano/preço. Site de cliente novo: escolher a assinatura do nicho (ou o efeito que ele pedir pelo nome) e aplicar as micro-regras (botão responde em 0,1s, validação na hora, Lei de Postel no telefone, revelar com máscara).
