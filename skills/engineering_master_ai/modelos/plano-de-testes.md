# Modelo — Plano de Testes
- **Escopo**: fluxos críticos e o que fica fora.
- **Ambiente e condições**: aparelho, rede, contas (dono/comum/deslogado), dados/volume, cache.
- **Casos** (tabela): id · fluxo · passo · resultado esperado · resultado observado · evidência · status.
- **Categorias obrigatórias**: caminho feliz, erro esperado, abuso/duplicação, permissão, desempenho, regressão de bug conhecido.
- **Critério de aceite**: o que precisa passar para publicar; o que pode ir como pendência declarada.
- **Registro**: data, versão testada, quem testou, defeitos abertos com severidade.
