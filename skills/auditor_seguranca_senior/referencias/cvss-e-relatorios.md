# Classificação de riscos, CVSS 3.1 e relatórios

Gravidades: **Informativo** (0), **Baixo** (0.1–3.9), **Médio** (4.0–6.9),
**Alto** (7.0–8.9), **Crítico** (9.0–10.0).

- Calculadora **CVSS 3.1 base** implementada conforme a especificação FIRST
  (`app/seu-auditor/cvss.py`), incluindo round-up oficial e PR dependente de
  escopo. Validada nos testes com vetores conhecidos (9.8, 10.0, 7.5, 6.1,
  7.8, 0.0). Disponível também no dashboard (Configurações) e via `POST /api/cvss`.
- Cada achado carrega vetor, score, gravidade, local, descrição, evidência
  (sem valores sensíveis) e recomendação.
- **Relatório PDF** gerado sem biblioteca externa (`app/seu-auditor/pdf.py`,
  PDF 1.4 multipágina com xref correto) e **JSON** equivalente, ambos com
  disclaimer de ambiente (passivo/autorizado) e cadeia de custódia.
