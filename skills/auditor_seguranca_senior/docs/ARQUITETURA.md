# Arquitetura — CYBER HUNTER — SENIOR EDITION

Python 3.12, **somente biblioteca padrão** (sem pip, sem serviço pago, tudo local).

```
seu-auditor_senior/
├── skill.yaml / SKILL.md          # identidade da skill
├── referencias/                   # 1 arquivo por módulo (A–F) + CVSS/relatórios
├── app/
│   ├── cli.py                     # CLI: serve | lab | passive | active | authorize | report | audits
│   └── seu-auditor/
│       ├── server.py              # dashboard + API JSON (http.server), RBAC, rotas
│       ├── dashboard.html         # frontend responsivo dark (sem emoji como ícone)
│       ├── db.py                  # SQLite: usuários, sessões, autorizações, domínios,
│       │                          # auditorias, achados, casos, denúncias, evidências, audit log
│       ├── auth.py                # PBKDF2-HMAC-SHA256, token de sessão hasheado, RBAC
│       ├── intel.py               # Módulo A: DNS/TLS/cabeçalhos/fingerprint/robots/security.txt
│       ├── dns_client.py          # cliente DNS mínimo via UDP (A/AAAA/MX/TXT/NS/CNAME)
│       ├── scanner.py             # Módulos B/C/D + trava de autorização + rate-limit
│       ├── fraud.py               # Módulo E: indicadores, score, fato × suspeita
│       ├── report.py              # Módulo F: dossiê/relatório JSON + linhas do PDF
│       ├── pdf.py                 # gerador de PDF 1.4 válido sem biblioteca externa
│       ├── cvss.py                # calculadora CVSS 3.1 base (spec FIRST)
│       └── http_util.py           # cliente HTTP com rate-limit e teto de requisições
├── lab/vulnerable_app.py          # laboratório vulnerável intencional (só 127.0.0.1, dados fictícios)
├── tests/test_seu-auditor.py     # unittest: CVSS, trava, intel, scan do lab, RBAC, sessão, hash, PDF, HTTP
├── exemplos/                      # execuções reais documentadas
└── relatorios/                    # relatórios demonstrativos gerados pela plataforma (PDF + JSON)
```

## Decisões de segurança da própria plataforma

- Senhas com PBKDF2-HMAC-SHA256 (260 mil iterações, salt aleatório); mínimo 10 caracteres.
- Sessões: token aleatório no cookie (HttpOnly, SameSite=Strict); no banco só o SHA-256 do token; expira em 12h.
- RBAC: admin / auditor / visualizador; autorização de auditoria ativa e gestão de usuários só para admin.
- Primeiro acesso cria o admin pela tela de setup; **não há senha padrão** e o setup fecha após o primeiro usuário.
- Audit log de logins, scans, bloqueios, permissões negadas, autorizações e evidências.
- Servidor escuta em 127.0.0.1 por padrão; nada é publicado na internet.
- Trava de autorização em `scanner.check_authorization`: lab local ou registro
  vigente; caso contrário bloqueia e registra a tentativa.
- Sondas ativas com rate-limit (intervalo mínimo entre requisições) e teto por auditoria; sem DoS, sem força bruta.
- Valores sensíveis nunca são armazenados nos achados (só tipo + local); há teste provando.
