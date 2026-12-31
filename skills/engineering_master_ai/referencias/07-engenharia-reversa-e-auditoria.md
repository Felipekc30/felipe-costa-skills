# G — Engenharia Reversa e Auditoria (legal)

## Regra central
Estudar comportamento, arquitetura e funcionalidade de sistema existente e **reimplementar de forma independente**. Nunca copiar código proprietário, arte, texto, marca ou dado de terceiros; nunca burlar proteção, login ou pagamento. Auditoria em sistema próprio ou com autorização do dono.

## Método de auditoria
1. Inventário: arquivos, rotas, tabelas, integrações, dependências, versões.
2. Fluxos críticos ponta a ponta (cadastro, pagamento, entrega) executados ou lidos no código.
3. Segurança: auth/autorização, permissões/RLS, segredos expostos, validação, LGPD.
4. Desempenho: peso, consultas, gargalos medidos — não estimados.
5. Qualidade: testes existentes, erros silenciosos, código morto, duplicação.
6. Achados classificados: crítico / alto / médio / baixo, cada um com evidência (arquivo:linha, saída, captura) e correção proposta com custo/risco.
7. Validação: correção provada no mesmo caminho do achado; regressão registrada.

## Engenharia reversa de funcionalidade
- Observar entrada → comportamento → saída (caixa-preta) e documentar a regra, não o código.
- Reproduzir a regra com implementação própria, nomes e visual próprios.
- Respeitar termos de uso e direitos: funcionalidade genérica é livre; expressão criativa alheia, não.

## Relatório
Usar `modelos/relatorio-de-auditoria.md`: escopo, método, achados com evidência, risco, correção, prova, pendências. Sem achado sem evidência; sem "corrigido" sem reteste.

## Checklist
- [ ] Autorização/escopo claros
- [ ] Evidência por achado
- [ ] Nenhum segredo reproduzido no relatório
- [ ] Correção validada e regressão coberta
- [ ] Nada copiado de proprietário
