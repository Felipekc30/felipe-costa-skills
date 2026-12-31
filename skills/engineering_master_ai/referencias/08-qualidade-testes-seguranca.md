# Qualidade, Testes e Segurança

## Cinco níveis de qualidade
1. **Conceito** — objetivo, cliente/jogador, escopo e critério de sucesso escritos.
2. **Arquitetura** — desenho, decisões, riscos e custos registrados.
3. **Implementação** — funcionalidade construída e integrada.
4. **Validação** — testes executados com evidência (comando/saída, captura, número, conta usada).
5. **Produção** — no ar e provado nas condições reais do usuário (aparelho, rede, conta, volume, primeiro uso).

Declarar sempre o nível alcançado. Pular nível sem registrar é dívida assumida conscientemente, não atalho invisível.

## Plano de testes
- Por fluxo crítico: caminho feliz, erro esperado, abuso (duplicar, voltar, expirar), permissão (dono × comum × deslogado).
- Regressão: todo bug corrigido vira teste; suíte roda antes de publicar.
- Condições reais: celular fraco, rede instável, cache velho, dados em volume, destino com limite (ex.: texto de post, tamanho de arquivo).
- Critério de aceite por etapa antes de executar, não depois.

## Segurança — checklist mínimo
- [ ] Segredo só em cofre/variável de servidor; nada secreto no frontend, chat ou artefato
- [ ] Autorização validada no servidor/banco (RLS/policy), testada com conta comum
- [ ] Entrada validada e escapada; upload com tipo/tamanho limitados
- [ ] Webhook com assinatura + conferência na fonte + idempotência
- [ ] Dado pessoal mínimo, finalidade declarada, consentimento (LGPD)
- [ ] Backup antes de alteração importante; rollback conhecido
- [ ] Log sem dado sensível; alerta do que exige ação

## Desempenho — checklist mínimo
- [ ] Medido antes de otimizar; orçamento de peso/tempo definido
- [ ] Carregamento progressivo e sob demanda; imagem/asset dimensionado
- [ ] Consulta quente indexada; lista paginada; cache onde não quebra verdade
- [ ] Provado no aparelho/rede reais mais fracos disponíveis

## Evidência
Toda afirmação de qualidade acompanha: o que foi testado, como, em que condição, resultado observado e o que ainda falta provar. Sem evidência, a frase certa é "preparado, ainda não provado".
