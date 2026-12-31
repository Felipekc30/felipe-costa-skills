# Módulo D — API SECURITY (autorizado)

- **Inventário/documentação exposta**: /openapi.json, /swagger.json,
  /.well-known/openapi.json, /api/openapi.json, /api/docs, /swagger-ui, /docs.
- **Endpoints sem autenticação**: /api/users, /api/admin, /api/admin/users,
  /api/config, /api/usuarios, /api/clientes retornando dados sem auth.
- **Dados sensíveis em resposta pública**: padrões de e-mail, CPF (formato),
  chave de API atribuída, JWT, chave privada e cartão (formato).
  **Reporta só o tipo e o local — o valor nunca é armazenado nem exibido**
  (há teste garantindo que valores do lab não vazam para os achados).
- Recomendação padrão: autenticação + autorização por objeto, minimizar
  dados retornados, restringir documentação em produção e rotacionar
  segredos que tenham sido expostos.
