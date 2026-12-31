# Módulo A — INTELLIGENCE (passivo)

Somente informação pública, sem autenticação e sem sondas invasivas.

- **DNS**: cliente UDP próprio (`app/seu-auditor/dns_client.py`) para
  A/AAAA/MX/TXT/NS/CNAME, com parsing de compressão de nomes. Servidor padrão
  8.8.8.8; erro de rede é registrado, nunca inventado.
- **TLS**: protocolo, cifra, emissor, sujeito, SANs e validade do certificado
  (`ssl` da stdlib, verificação padrão ligada).
- **HTTP público**: status e cabeçalhos da página inicial, presença/ausência
  dos 6 cabeçalhos de segurança acompanhados.
- **Fingerprint**: assinaturas de tecnologias (WordPress, Laravel, Django,
  Express, PHP, ASP.NET, React/Next, Vue, Angular, Cloudflare, nginx, Apache,
  Supabase, Vercel) em cabeçalhos/corpo público. Heurística de triagem.
- **robots.txt / security.txt**: arquivos públicos por definição; o conteúdo
  pode revelar rotas e canal de contato de segurança do responsável.
- **Infraestrutura relacionada**: IPs resolvidos + hosts de MX/NS/CNAME.

Uso: `python3 app/cli.py passive <domínio>` ou dashboard → Investigar/auditar.
