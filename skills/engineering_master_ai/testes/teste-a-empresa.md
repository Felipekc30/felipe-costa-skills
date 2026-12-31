# TESTE A — Empresa (executado na criação da skill)

**Ideia recebida:** empresa que vende, para barbearias, um pacote "agenda cheia": site próprio com agendamento + funcionário de IA no WhatsApp que responde e agenda fora do horário comercial.

**Equipe acionada:** Chief Engineer coordena; Business Engineer, Financial Engineer, Market Intelligence, AI Automation Engineer, Product Manager.

## Estrutura produzida
- **Cliente e dor:** barbearia com 2–5 cadeiras que perde agendamento à noite/fim de semana e paga taxa/depende de Instagram. Dor quantificada na abordagem: horários vagos × ticket do corte.
- **Oferta:** implantação R$ <seu-preço> (site + agenda + IA configurada) + R$ <seu-preço>/mês (hospedagem, IA, suporte, relatório mensal de agendamentos). Garantia: só paga a implantação após ver a prévia funcionando com os dados da barbearia (posse antes de preço).
- **Aquisição:** prospecção 1 a 1 com prévia personalizada (reaproveita `web_builder_prospeccao`) + reels de nicho; teste inicial: 50 abordagens, meta de validação ≥3 reuniões e ≥1 venda — critério de parar/ajustar definido antes.
- **Operações:** captação → prévia → reunião curta → implantação em até 48h → treinamento do dono (15 min) → relatório mensal. Processo escrito com dono de cada etapa; gargalo esperado: implantação manual, mitigado com modelo de site por nicho.
- **Financeiro (premissas declaradas, cenário base):** custo variável por cliente ≈ R$ 35/mês (infra/IA proporcional); margem de contribuição da mensalidade ≈ R$ 162; custos fixos enxutos ≈ R$ 600/mês → ponto de equilíbrio ≈ 4 clientes recorrentes (sem contar implantação). CAC alvo ≤ R$ 150 (tempo de prospecção); LTV de 12 meses ≈ R$ <seu-preço> + 12×162 = R$ 2.641 de contribuição — payback no primeiro mês se a venda fechar. Cenário pessimista (churn alto, 2 clientes) não quebra: custo fixo baixo e nenhum serviço pago novo sem venda.
- **Tecnologia:** reaproveitar site/prévia/painel existentes e backend de WhatsApp quando provado; nenhuma promessa de atendimento real antes da prova em conversa real.
- **Implantação em etapas:** (1) oferta e prévia de barbearia; (2) 50 abordagens medidas; (3) primeira venda e implantação assistida; (4) relatório mensal automatizado; (5) só então escalar nicho/cidade.
- **KPIs semanais:** abordagens, respostas, reuniões, vendas, agendamentos gerados por cliente, churn.

**Validação do teste:** estrutura completa produzida com receita, operações e implantação; números são premissas de cenário, não resultado — nível de qualidade alcançado: **1 Conceito + 2 Arquitetura**. Próxima prova real seria o teste de 50 abordagens.
