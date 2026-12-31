# A — Engenharia de Software

## Fundamentos
- Separar responsabilidades: apresentação (frontend), regras (backend/serviço), dados (banco), integração (APIs). Regra de negócio crítica nunca só no frontend.
- Estado tem dono: quem escreve, quem lê, o que acontece em concorrência. Idempotência em pagamento/webhook (mesma chamada 2x = mesmo resultado).
- Erro é caminho normal: timeout, retry com backoff, fila, mensagem honesta ao usuário; nunca sucesso fingido.
- Segurança por desenho: menor privilégio, validação no servidor, segredo fora do cliente.

## Arquitetura
- Escolher o mais simples que resolve: monolito modular antes de microsserviços; site estático + API serverless antes de servidor próprio.
- Registrar decisões (ADR curto: contexto, decisão, alternativa descartada, consequência).
- Diagrama mínimo: atores → entrada → serviços → dados → integrações externas, com fronteira de confiança marcada.
- Escala: medir antes de otimizar; cache, índice e paginação resolvem a maioria; fila para trabalho pesado/assíncrono.

## Frontend
- Mobile primeiro, carregamento progressivo, orçamento de peso por página; imagem dimensionada/comprimida; JS sob demanda.
- Acessibilidade básica: lang, título, alt, contraste, foco, aria onde muda estado.
- Estado de UI honesto: carregando / vazio / erro / sucesso — os quatro sempre desenhados.

## Backend e APIs
- Contrato explícito: rota, método, entrada validada, saída, códigos de erro; versionar quando quebra cliente.
- Autenticação (quem é) ≠ autorização (o que pode): validar papel no servidor/banco, nunca confiar em metadata editável pelo cliente.
- Webhook: verificar assinatura, conferir valor/moeda/estado na fonte, idempotente, registrar evento bruto.

## Banco de dados
- SQL para relação e transação; NoSQL para documento/flexibilidade real — não por moda.
- RLS/permissões revisadas antes de qualquer alteração; backup antes; migration versionada e reversível quando possível.
- Índice para consulta quente; evitar N+1; paginar lista; nunca expor tabela sensível sem policy.

## Testes e bugs
- Pirâmide: unidade (regra), integração (API/banco), ponta a ponta (fluxo do usuário). Regressão para todo bug corrigido.
- Bug: reproduzir → isolar causa raiz → corrigir → provar com o mesmo caminho que falhava → registrar lição.
- Teste nas condições reais: aparelho fraco, rede instável, cache velho, volume, primeiro toque.

## DevOps e implantação
- Deploy reproduzível (script/comando único), ambiente separado de produção, rollback conhecido.
- Logs sem segredo; monitoramento de erro e de saúde; alerta só do que exige ação.
- Publicar = provar no endereço real depois do deploy, não confiar no "build ok".

## Checklist de entrega de software
- [ ] Requisitos e critério de aceite escritos
- [ ] Arquitetura e decisões registradas
- [ ] Auth/autorização provados com duas contas (dono e comum)
- [ ] Erros tratados e honestos; idempotência onde há dinheiro/estado
- [ ] Testes executados com evidência; regressão dos bugs
- [ ] Desempenho medido no aparelho/rede reais
- [ ] Backup e rollback definidos; documentação atualizada

## Problemas comuns
- "Funciona na minha máquina" → provar no ambiente real. - Chave secreta no frontend → mover para servidor e rotacionar. - Permissão só escondendo botão → validar no banco/servidor. - Deploy sem conferir o código ao vivo → verificar versão publicada. - Otimizar sem medir → medir primeiro.
