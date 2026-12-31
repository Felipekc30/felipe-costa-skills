# Exemplo real — auditoria autorizada do laboratório (Módulos B/C/D)

Execução real em 2026-12-21: laboratório vulnerável fictício em
`http://127.0.0.1:8765` + plataforma em `http://127.0.0.1:8766`, via curl
(setup do admin → login → registro de autorização → scan → relatório PDF).

Antes do scan do lab, a trava foi provada: scan ativo contra domínio sem
autorização retornou **HTTP 403** ("BLOQUEADO: testes ativos exigem registro
de autorização vigente...") e a tentativa ficou no audit log
(`scan_ativo_BLOQUEADO`).

Resultado do scan autorizado do lab — **12 achados, 25 requisições com rate-limit**:

```
[Médio]   (B) Cabeçalhos de segurança ausentes — CVSS 4.3
[Médio]   (B) Cookie de sessão sem flags (session) — CVSS 5.4
[Crítico] (B) Painel/rota administrativa exposta sem autenticação (/admin) — CVSS 9.1
[Médio]   (C) XSS refletido no parâmetro de busca — CVSS 6.1
[Crítico] (C) SQL Injection baseada em erro (parâmetro de busca) — CVSS 9.8
[Médio]   (C) Formulário POST sem token CSRF (/transfer) — CVSS 4.3
[Alto]    (C) SSRF: servidor busca URL arbitrária — CVSS 8.6
[Alto]    (C) Falha de autorização/IDOR sem autenticação — CVSS 7.5
[Médio]   (D) Documentação de API exposta (/openapi.json) — CVSS 5.3
[Alto]    (D) Endpoint de API sem autenticação (/api/users) — CVSS 7.5
[Alto]    (D) Dado sensível em resposta pública: e-mail — CVSS 7.5
[Alto]    (D) Dado sensível em resposta pública: CPF (formato) — CVSS 7.5
```

Nenhum valor sensível foi armazenado (só tipo + local). O painel /admin
exposto foi apenas registrado (rota/status/SHA-256) — nenhuma credencial
coletada, testada ou usada. Evidência automática do resultado bruto com
SHA-256 e cadeia de custódia vinculada à auditoria.

Relatórios gerados pela plataforma:
`relatorios/relatorio-auditoria-lab.pdf` (+ `.json`) e, do módulo E,
`relatorios/dossie-caso-fraude-ficticio.pdf` (+ `.json`, score 70/alto,
fato × suspeita separados).

Comandos equivalentes:

```bash
python3 app/cli.py lab --port 8765
python3 app/cli.py serve --port 8766
python3 app/cli.py active http://127.0.0.1:8765
python3 app/cli.py report 1 --format pdf --out relatorio.pdf
```
