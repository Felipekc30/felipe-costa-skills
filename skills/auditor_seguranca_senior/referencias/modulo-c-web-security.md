# Módulo C — WEB SECURITY (autorizado/lab)

Sondas **não-destrutivas de confirmação**, com rate-limit e teto de requisições:

- **SQL Injection baseada em erro**: aspa simples no parâmetro de busca;
  erro de banco exposto confirma concatenação. Nenhum dado é extraído.
- **XSS refletido**: marcador único dentro de `<script>`; reflexão sem escape
  confirma. Não executa nada no navegador de terceiros.
- **CSRF**: formulário POST sem campo csrf/_token/authenticity_token.
- **SSRF**: parâmetro `url` buscando recurso interno do próprio alvo
  autorizado (`/internal`); conteúdo não é armazenado, só o marcador.
- **IDOR/falha de autorização**: IDs sequenciais retornando registros
  distintos sem autenticação (valores não armazenados).
- **Sessão**: flags de cookie (módulo B) + cabeçalhos de proteção.

Ausência de achado não prova segurança: as sondas cobrem padrões conhecidos
em rotas/parâmetros comuns, não uma auditoria manual completa.
