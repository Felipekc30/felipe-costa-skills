# Sua Fábrica de Tecnoprodutos — modelos reutilizáveis

## Especificação (preencher por projeto)
- Nome / fábrica / tipo / modo (rápido, profissional, enterprise):
- Ideia em 2–3 frases (o que faz, para quem, qual dor):
- Público-alvo específico (não genérico) e onde ele já está:
- Funcionalidades do MVP (só o que valida a dor):
- Entidades de dados e quem pode ver cada uma (RLS):
- Modelo comercial, preço, custo por cliente, orçamento de infra/mês:
- Riscos e travas (LGPD, pagamento, promessa, loja, servidor):

## Arquitetura (decisões registradas)
- Frontend / backend / banco / auth / pagamentos / IA / infra:
- Por que essa stack para ESTE projeto (custo × escala × prazo):
- Ambientes local → homologação → produção; variáveis em .env:
- O que o servidor decide sozinho (preço, permissão, recompensa, pago):

## QA (evidência, não opinião)
- [ ] Testes automatizados rodados (quantos passaram/rodaram):
- [ ] Caminho completo logado, conta e dados exatos:
- [ ] Celular fraco + rede instável + cache velho:
- [ ] Cliente não vê dado de outro; admin por role:
- [ ] Pagamento pendente não libera; webhook confirma uma vez:
- [ ] Acessibilidade: contraste, toque ≥44px, texto legível:

## Segurança
- [ ] Auditoria sem achado crítico (segredo, eval, XSS, SQL, TLS, log):
- [ ] Segredos só em .env/cofre; chave vazada = trocar:
- [ ] Backup antes de migration + rollback testado:
- [ ] LGPD: mínimo coletado, consentimento, finalidade, exclusão:
- [ ] Rate limiting e log sem dado sensível:

## Produção e escala
- [ ] Homologação aprovada antes de produção:
- [ ] Monitoramento/logs/alertas ativos:
- [ ] Dimensionamento por teste de carga e orçamento (nunca "ilimitado"):
- [ ] Aprovação do usuário para publicar/gastar registrada:

## Comercial
- [ ] Landing: dor específica → diagnóstico/prévia → resultado → oferta:
- [ ] Planos com inclui/não inclui iguais em todas as telas:
- [ ] Simulador com premissas dele; equilíbrio em clientes:
- [ ] Tráfego: 1 conteúdo/dia sem aparecer, medir 24–48h, sem promessa:
