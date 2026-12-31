# Módulo F — FORENSICS

- **Evidência**: título, origem (URL/fonte), SHA-256 do conteúdo, tamanho,
  data/hora UTC da coleta e quem coletou.
- **Cadeia de custódia**: histórico de alterações por evidência
  (`evidence_history`), começando no evento de coleta com origem e hash.
- **Evidência automática**: toda auditoria ativa registra o resultado bruto
  como evidência hasheada vinculada à auditoria.
- **Dossiê exportável**: JSON e PDF por auditoria (`/api/reports/<id>.pdf|json`)
  e por caso de fraude (`/api/cases/<id>/dossier.pdf|json`), com achados,
  gravidades, evidências e custódia.
- Integridade: qualquer alteração no conteúdo muda o SHA-256; confira o hash
  antes de anexar a uma denúncia.
