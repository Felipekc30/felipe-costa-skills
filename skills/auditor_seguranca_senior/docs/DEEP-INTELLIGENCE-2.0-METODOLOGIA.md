# CYBER HUNTER — DEEP INTELLIGENCE 2.0 · Metodologia

Camada de investigação passiva profunda sobre a Seu Auditor de Segurança existente
(webapp + aba no seu painel). Somente informação pública, sem login no
alvo, sem sondas ativas, sem coleta/teste/uso de credenciais de
terceiros. Links de jogos de azar/apostas continuam bloqueados antes de
qualquer requisição e nunca são gravados (regra dura da skill).

## Módulos

- **A — Domain Intelligence:** RDAP (criação, expiração, atualização,
  registrador, status), DNS via DoH público (A, AAAA, MX, NS, TXT,
  CNAME, SOA), Certificate Transparency via crt.sh (subdomínios,
  emissores, primeira/última emissão, total de certificados),
  hospedagem identificável via RDAP do IP e mudanças observáveis em
  relação à investigação anterior do mesmo domínio no histórico.
- **B — Security Analysis:** HTTPS, HSTS, CSP, X-Frame-Options,
  X-Content-Type-Options, Referrer-Policy, Permissions-Policy, cookies
  (flags; nomes sim, valores nunca), cadeia de redirecionamentos,
  tecnologias identificáveis, campo de senha em HTTP e action de
  formulário insegura.
- **C — Fraud Intelligence:** fontes públicas de reputação com estado
  honesto por fonte (alerta, suspeita, sem alerta, não configurado ou
  indisponível — nunca resultado simulado): URLhaus, PhishTank, Google
  Safe Browsing e VirusTotal (todas hoje exigem chave gratuita
  configurada no servidor: URLHAUS_AUTH_KEY, PHISHTANK_APP_KEY,
  GOOGLE_SAFE_BROWSING_API_KEY, VIRUSTOTAL_API_KEY). Heurísticas de falsificação de marca
  (marca em subdomínio alheio, homógrafo, punycode), login/cadastro em
  domínio novo, registro manual de reclamações com fonte e data, e
  links de consulta manual (Consumidor.gov.br, Reclame Aqui) sem
  scraping.
- **D' — Transparência Empresarial e Regularidade (genérica):**
  identidade declarada (CNPJ só presença mascarada, contato, endereço,
  termos, privacidade, reembolso, cancelamento) e licença/autorização
  declarada na página, sempre rotulada **"declarado ≠ verificado"**.
  Não existe módulo de cassino/apostas.
- **E — Network Intelligence:** domínios relacionados por evidência
  pública (subdomínios/SANs de certificados, redirecionamentos,
  nameservers, MX), mapa de relacionamentos com evidência e confiança
  por aresta. Compartilhar CDN, hospedagem ou certificado **não prova
  mesma organização**. Reverse-IP sem fonte confiável gratuita é
  declarado indisponível.
- **F — Evidence Center:** toda descoberta vira evidência com URL
  investigada, data/hora UTC, fonte, observação, SHA-256 quando
  aplicável, método de coleta, nível de confiança e classificação
  (fato, suspeita ou não verificado), com filtros por categoria,
  período, gravidade e confiança.

## Achados diagnosticados

Gravidades **CRÍTICA, ALTA, MÉDIA, BAIXA, INFORMATIVA**. Cada achado
tem nome, descrição técnica, URL/componente público, evidência
observada, impacto potencial, gravidade, nível de confiança,
recomendação de correção e referência técnica. Ausência de cabeçalho
de segurança nunca é crítica nem alta (HSTS/CSP ausentes no máximo
média; demais no máximo baixa). Hipótese não é falha comprovada:
a classificação fato/suspeita/não verificado acompanha cada item.

## Score de risco (metodologia)

Score representa **risco**, não confiança: quanto maior, maior o risco.
Cinco subscores independentes de 0 a 100, formados pela soma dos
pontos dos indicadores de cada categoria (teto 100 por subscore):

| Subscore | Peso no geral | O que entra |
|---|---|---|
| Risco de fraude | 30% | promessa de ganho, urgência, Pix + promessa, domínio novo/descartável, falsificação de marca, login em domínio novo |
| Reputação pública | 25% | alertas/suspeitas das fontes, reclamações registradas |
| Segurança técnica | 20% | sem HTTPS, senha em HTTP, cabeçalhos/cookies fracos, chave exposta, form action insegura |
| Transparência empresarial | 15% | venda sem CNPJ/contato/termos/endereço, sem reembolso/cancelamento |
| Regularidade regulatória | 10% | licença declarada não verificada, registro de domínio não confirmado/expirando |

Score geral = média ponderada dos subscores (pesos acima, soma 1),
arredondada, entre 0 e 100.

### Faixas

| Faixa | Leitura |
|---|---|
| 0–19 | Poucos indicadores identificados |
| 20–39 | Atenção |
| 40–59 | Risco moderado |
| 60–79 | Risco elevado |
| 80–100 | Risco crítico |

**Ausência de evidências não significa ausência de fraude.** Score é
heurística de triagem a partir de informação pública: aponta onde
olhar, não prova fraude nem garante segurança, e não promete
recuperar dinheiro.

## Relatório

Cada investigação Deep produz relatório em 13 seções: identificação
do domínio, resumo executivo, segurança técnica, reputação pública,
identidade empresarial, regularidade regulatória, indicadores
positivos, indicadores suspeitos, fatos comprovados, informações não
verificadas, evidências e fontes, score e metodologia, conclusão
técnica. Exportável em JSON e PDF (impressão), com histórico
preservado (investigações padrão e Deep convivem; comparação entre
duas investigações no webapp).

## Controles

- Só admin (JWT + `profiles.role='admin'`); sem login = 401.
- Guarda SSRF: só http/https 80/443, sem credenciais na URL, rede
  interna/IP privado/metadata bloqueados, resolução conferida via DoH
  antes de buscar, redirects manuais revalidando categoria + SSRF.
- Rate-limit: 20 investigações por hora por admin.
- Timeout e erro por fonte: um módulo falhar vira "não confirmado",
  não derruba a investigação nem inventa resultado.
- Chaves de API (URLhaus/PhishTank/Safe Browsing/VirusTotal) só no servidor, nunca no
  frontend; sem chave, a fonte aparece como "não configurado".
