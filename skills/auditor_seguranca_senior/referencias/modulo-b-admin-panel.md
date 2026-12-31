# Módulo B — ADMIN PANEL SECURITY (autorizado)

Exige autorização registrada vigente ou laboratório local.

- **Rotas administrativas conhecidas**: /admin, /admin/login, /wp-admin,
  /login, /dashboard, /painel, /admin/panel, /administrador — registra status,
  redirect e presença de formulário de autenticação.
- **Painel exposto sem auth**: rota administrativa respondendo 200 sem exigir
  autenticação vira achado Alto/Crítico com evidência = rota + status +
  SHA-256 do corpo. A plataforma **não** coleta, testa nem usa credenciais;
  recomenda notificar o responsável e revisar logs de acesso.
- **Cookies de sessão**: flags Secure/HttpOnly/SameSite (valor nunca registrado).
- **Cabeçalhos de segurança ausentes**: HSTS, CSP, X-Content-Type-Options,
  X-Frame-Options, Referrer-Policy, Permissions-Policy.
