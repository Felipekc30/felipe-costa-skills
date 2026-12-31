# CYBER HUNTER — SENIOR EDITION

Plataforma profissional de **investigação passiva** e **auditoria de segurança
autorizada**, especializada em plataformas web suspeitas de fraude contra
consumidores brasileiros e na auditoria defensiva de aplicações próprias ou
formalmente autorizadas.

Implementação real em `app/` (Python 3.12, somente biblioteca padrão), com
dashboard local, CLI, laboratório vulnerável isolado em `lab/`, testes
automatizados em `tests/` e relatórios gerados pela própria plataforma em
`relatorios/`. Nada aqui é botão decorativo: cada módulo executa de verdade.

## Identidade e missão

- Investigar plataformas estrangeiras suspeitas de fraude (só informação pública).
- Auditar a segurança de aplicações web **próprias ou autorizadas**.
- Avaliar painéis administrativos autorizados e registrar exposições.
- Identificar vulnerabilidades e exposição de dados, com gravidade CVSS 3.1.
- Investigar infraestrutura pública (DNS, TLS, tecnologias).
- Produzir evidências técnicas com hash e cadeia de custódia.

## Os 6 módulos

| Módulo | Nome | Ambiente | O que faz |
|---|---|---|---|
| A | INTELLIGENCE | Passivo | DNS (A/AAAA/MX/TXT/NS/CNAME via cliente UDP próprio), certificado TLS, cabeçalhos HTTP, fingerprint de tecnologias, robots.txt/security.txt, IPs e infraestrutura relacionada |
| B | ADMIN PANEL SECURITY | Autorizado | Rotas administrativas conhecidas (status/redirect/presença de autenticação), cookies de sessão (Secure/HttpOnly/SameSite), cabeçalhos de segurança ausentes, painel exposto sem auth (**registrado**, nunca explorado com credencial) |
| C | WEB SECURITY | Autorizado/lab | Sondas não-destrutivas: SQL Injection baseada em erro, XSS refletido, formulário POST sem token CSRF, SSRF por parâmetro de URL, IDOR/falha de autorização, auditoria de sessão |
| D | API SECURITY | Autorizado | Inventário (OpenAPI/Swagger exposta), endpoints sem autenticação, padrões de dados sensíveis em respostas públicas — **só tipo e local, nunca o valor** |
| E | FRAUD INVESTIGATION | Passivo | Casos, denúncias com fonte, domínios suspeitos, indicadores e score heurístico de fraude, separação explícita **fato comprovado × suspeita** |
| F | FORENSICS | Ambos | Evidências com SHA-256, data/hora UTC, origem, cadeia de custódia (histórico), dossiê exportável em JSON e PDF |

Detalhe de cada módulo em `referencias/` (um arquivo por módulo + CVSS/relatórios).

## Os 2 ambientes (trava em código, com teste provando)

**Ambiente 1 — INVESTIGAÇÃO PASSIVA (padrão).** Somente informação publicamente
disponível, sem autenticação, sem exploração, sem alteração de dados e sem
sondas invasivas. É o único ambiente permitido para plataformas de terceiros.

**Ambiente 2 — AUDITORIA AUTORIZADA.** Testes ativos (módulos B/C/D) somente
contra (a) o laboratório local (`localhost`/`127.0.0.1`) ou (b) domínio com
**registro de autorização vigente** no banco (domínio/escopo, responsável,
limites, prazo). Fora disso, a plataforma **bloqueia automaticamente** (HTTP 403
/ erro na CLI) e registra a tentativa no audit log. Requisições com rate-limit,
teto de requisições por auditoria, sem DoS e sem força bruta.

## Regras duras de proteção (não negociáveis)

A skill **nunca**:

- invade contas de terceiros nem burla autenticação;
- rouba, coleta, testa ou usa senhas/tokens de terceiros;
- altera saldos ou transações;
- acessa informações privadas de jogadores/usuários de terceiros;
- executa ataques destrutivos ou negação de serviço;
- oculta atividades (tudo vai para o audit log).

**Sobre "login e senha do painel admin exposto" (item 10 do pedido original):**
isso **não** é implementado como coleta/extração/uso de credenciais. Quando um
painel administrativo aparece exposto sem autenticação, a plataforma apenas
**registra a exposição** (rota, status HTTP, SHA-256 do corpo como evidência) e
recomenda **notificar o responsável** pela plataforma (e, havendo fraude contra
consumidores, registrar denúncia nos canais oficiais). Não existe código de
extração, teste ou uso de credenciais de terceiros nesta skill.

Dados sensíveis detectados em respostas públicas são reportados só por **tipo e
local** — o valor nunca é armazenado nem exibido.

## Como rodar

```bash
cd ~/workspace/<seu-projeto>/
python3 app/cli.py serve --port 8766     # dashboard em http://127.0.0.1:8766
python3 app/cli.py lab --port 8765       # laboratório vulnerável (só localhost)
python3 app/cli.py passive example.com   # investigação passiva (módulo A)
python3 app/cli.py active http://127.0.0.1:8765   # auditoria autorizada do lab
python3 -m unittest discover -s tests -v # suíte de testes
```

Primeiro acesso ao dashboard: tela de **setup** cria o administrador (senha
mínima de 10 caracteres, PBKDF2). Não existe senha padrão. Papéis: `admin`
(tudo, incl. autorizações e usuários), `auditor` (scans, casos, evidências,
relatórios), `visualizador` (somente leitura).

## Fluxo de trabalho do Muse ao usar esta skill

1. **Classifique o pedido**: alvo de terceiro sem autorização → somente
   Ambiente 1 (passivo) + Módulo E (fraude) + Módulo F (evidências).
   Ativo próprio/autorizado → registrar autorização antes de qualquer sonda.
2. **Investigue passivo primeiro**: `passive <domínio>`; registre o domínio,
   a infraestrutura e os sinais públicos.
3. **Organize o caso de fraude**: crie o caso, lance denúncias separando fato
   de suspeita (sempre com fonte), marque indicadores e o score heurístico —
   deixando claro que score não é prova.
4. **Preserve evidências**: cada coleta vira evidência com SHA-256, origem e
   horário UTC; exporte o dossiê (PDF/JSON).
5. **Auditoria ativa só com autorização registrada** ou no lab; confira os
   achados, a gravidade CVSS e as recomendações antes de reportar.
6. **Reporte com honestidade**: fato × suspeita separados, limites do que não
   foi provado, e recomendação de notificação/denúncia oficial quando houver
   exposição ou indício de fraude. Nunca prometa "recuperar dinheiro" nem
   apresente heurística como prova.

## Webapp + aba no seu painel (2026-12-21)

Além da plataforma local, a Seu Auditor de Segurança tem um **webapp** para o o usuário
investigar colando um link, sem terminal:

- **Webapp completo**: `https://seu-dominio.com.br/seu-auditor.html`
  (fonte: `~/workspace/<seu-projeto>/` +
  `seu-auditor.js` compartilhado). Reaproveita a sessão do seu painel
  (`wb_admin_session_v1`); sem sessão, pede login no painel.
- **Aba no seu painel**: botão "🛡️ Seu Auditor de Segurança" em `pedidos-admin.html`
  (lateral no computador, topo no celular; deep link `#seu-auditor`),
  com o mesmo campo de link, resultado resumido, histórico e botão
  "Abrir webapp completo".
- **Campo de link**: o o usuário cola o link da plataforma suspeita e toca
  em **Investigar**. Resultado: score de risco 0–100 (baixo/médio/alto/
  crítico), fatos comprovados × suspeitas, infraestrutura (DNS via DoH,
  idade/registrador via RDAP, HTTPS, cabeçalhos), fingerprint,
  indicadores de fraude, evidência SHA-256 com horário UTC, histórico,
  exportar JSON, copiar relatório e imprimir/salvar PDF.
- **Backend**: Edge Function `seu-auditor`
  (`~/workspace/<seu-projeto>/`),
  rotas `investigar`/`historico`/`detalhe`, **só admin** (JWT +
  `profiles.role='admin'`; sem login = 401). Histórico na tabela
  `seu-auditor_investigations` (RLS sem policies; migration em
  `~/workspace/<seu-projeto>/`).
  É **Ambiente 1 passivo**: fetch público sem login/cookies, redirects
  revalidados, guarda SSRF (só http/https 80/443, rede interna e IPs
  privados bloqueados, resolução conferida via DoH antes de buscar).
- **Bloqueio de jogos de azar/apostas (regra dura)**: links dessa
  categoria são bloqueados por padrão de domínio/caminho **antes de
  qualquer requisição** — o site não é acessado, analisado nem gravado
  (só hash + categoria no log). A regra está explícita na tela do
  webapp/aba e no servidor. O campo é para outros tipos de fraude
  contra consumidores (lojas falsas, investimentos falsos, golpes de
  Pix etc.).

## DEEP INTELLIGENCE 2.0 (2026-12-21, retomada autorizada)

Segunda camada passiva no mesmo webapp/aba (botão **Investigar Deep**;
o modo padrão continua existindo). Rota `investigar-deep` na mesma Edge
Function, resultado salvo no mesmo histórico (`tipo='deep'`, subscores),
evidências em `seu-auditor_evidences` e reclamações manuais em
`seu-auditor_complaints` (RLS sem policies; migration aditiva
`migration-seu-auditor-deep.sql`). Metodologia completa em
`docs/DEEP-INTELLIGENCE-2.0-METODOLOGIA.md`.

- **A Domain:** RDAP completo, DNS DoH (A/AAAA/MX/NS/TXT/CNAME/SOA),
  Certificate Transparency (crt.sh), hospedagem via RDAP do IP,
  mudanças vs. investigação anterior do domínio.
- **B Security:** cabeçalhos (HSTS/CSP/X-Frame/X-Content-Type/Referrer/
  Permissions), cookies só nomes/flags, redirects, tecnologias, senha
  em HTTP, form action insegura.
- **C Fraud:** reputação com estado honesto por fonte (URLhaus,
  PhishTank, Safe Browsing, VirusTotal — chaves gratuitas opcionais só
  no servidor: `URLHAUS_AUTH_KEY`, `PHISHTANK_APP_KEY`,
  `GOOGLE_SAFE_BROWSING_API_KEY`, `VIRUSTOTAL_API_KEY`; sem chave =
  "não configurado", nunca simulado), falsificação de marca,
  reclamações registradas com fonte/data, consulta manual
  Consumidor.gov.br/Reclame Aqui sem scraping.
- **D' Transparência e Regularidade (genérica):** identidade declarada
  (CNPJ só presença), contato/endereço/termos/reembolso/cancelamento,
  licença declarada = "declarado ≠ verificado". **Não há módulo de
  cassino/apostas**; o bloqueio pré-fetch continua valendo.
- **E Network:** relacionados por CT/redirect/DNS, mapa SVG, aviso de
  que CDN/hospedagem compartilhada não prova mesma organização;
  reverse-IP declarado indisponível.
- **F Evidence Center:** evidência por descoberta (fonte, UTC, hash,
  método, confiança, fato/suspeita/não verificado) com filtros.
- **Achados:** CRÍTICA/ALTA/MÉDIA/BAIXA/INFORMATIVA, 9 campos cada;
  ausência de cabeçalho nunca é crítica/alta.
- **Scores:** 5 subscores de risco + geral ponderado (fraude 30%,
  reputação 25%, técnica 20%, transparência 15%, regularidade 10%),
  faixas 0–19/20–39/40–59/60–79/80–100. Ausência de evidência não
  significa ausência de fraude.
- **Dashboard:** progresso por módulos, gráficos de subscores e
  tendência, histórico com filtros, comparação de 2 investigações,
  mapa de relacionamentos, central de evidências, relatório de 13
  seções, PDF/JSON. Rate-limit de 20 investigações/hora por admin.

## Limites honestos

- Sondas dos módulos C/D são **não-destrutivas e de confirmação** (erro de SQL,
  reflexão de marcador, status/ausência de auth). Não extraem dados, não
  exploram além de confirmar a exposição. Ausência de achado ≠ prova de segurança.
- O fingerprint e o score de fraude são heurísticas de triagem.
- DNS passivo depende de rede UDP/53 acessível; TLS depende de rede até o alvo.
  Sem rede, a plataforma registra o erro em vez de inventar resultado.
- O laboratório é fictício e local; detectar as vulnerabilidades dele prova o
  funcionamento das sondas, não cobertura total contra aplicações reais.
- A plataforma local roda sem serviço pago; o webapp/aba roda no site do
  Web Builder (Vercel) + Supabase já existentes do usuário, atrás do login
  admin do painel — não é uma página pública de investigação.

## Checklist mínimo anti-hack — 11 pontos (vídeo do usuário, 2026-12-31)

Régua de auditoria de todo app/sistema dele: RLS · rate limit · MFA ·
secret management · input validation · queries parametrizadas ·
security headers · dependency scan · audit logs · WAF · backups
automatizados. Marcar estado real por sistema (existe/falta/gancho),
nunca "seguro" por checklist. WAF/MFA/backup automático podem pedir
plano/serviço — sem gastar sem sim dele. Headers são o item barato,
em janela segura de deploy e testando embed/pagamento. Detalhe na
`efeitos_nomeados_web`, leva 3. Regras duras acima continuam valendo:
nunca coletar/testar/usar credencial de terceiro.
