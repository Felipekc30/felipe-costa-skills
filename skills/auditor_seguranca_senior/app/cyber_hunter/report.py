"""Módulo F — FORENSICS + relatórios: dossiê JSON/PDF com cadeia de custódia."""
import json

from . import db
from .pdf import build_pdf

DISCLAIMER = ("Relatório gerado pela CYBER HUNTER — SENIOR EDITION. Investigação passiva usa "
              "somente informação pública. Testes ativos somente em laboratório local ou "
              "escopo com autorização registrada. Nenhuma credencial de terceiro foi coletada, "
              "testada ou utilizada; exposições são registradas para notificação ao responsável.")


def audit_report_data(conn, audit_id: int) -> dict:
    audit = conn.execute("SELECT * FROM audits WHERE id=?", (audit_id,)).fetchone()
    if not audit:
        raise ValueError("auditoria não encontrada")
    findings = db.rows(conn, "SELECT * FROM findings WHERE audit_id=? ORDER BY cvss_score DESC",
                       (audit_id,))
    evidence = db.rows(conn, "SELECT id,title,origin,sha256,size,collected_at,collected_by "
                             "FROM evidence WHERE audit_id=?", (audit_id,))
    for ev in evidence:
        ev["custody_history"] = db.rows(
            conn, "SELECT action,detail,actor,created_at FROM evidence_history "
                  "WHERE evidence_id=? ORDER BY id", (ev["id"],))
    by_severity = {}
    for f in findings:
        by_severity[f["severity"]] = by_severity.get(f["severity"], 0) + 1
    return {"platform": "CYBER HUNTER — SENIOR EDITION", "disclaimer": DISCLAIMER,
            "audit": {k: audit[k] for k in ("id", "target", "mode", "modules", "status",
                                            "summary", "created_by", "created_at", "finished_at")},
            "result": json.loads(audit["result_json"] or "{}"),
            "findings_by_severity": by_severity, "findings": findings, "evidence": evidence,
            "generated_at_utc": db.now_iso()}


def report_lines(data: dict) -> list[str]:
    a = data["audit"]
    lines = [DISCLAIMER, "",
             f"Auditoria #{a['id']} — alvo: {a['target']}",
             f"Modo: {a['mode']} | Módulos: {a['modules']} | Status: {a['status']}",
             f"Responsável: {a['created_by']} | Início (UTC): {a['created_at']} | "
             f"Fim (UTC): {a['finished_at']}",
             f"Resumo: {a['summary']}", "",
             "# Achados por gravidade",
             ", ".join(f"{k}: {v}" for k, v in data["findings_by_severity"].items()) or "Nenhum achado.",
             "", "# Achados"]
    if not data["findings"]:
        lines.append("Nenhum achado registrado nesta auditoria.")
    for f in data["findings"]:
        lines += [f"[{f['severity']}] Módulo {f['module']} — {f['title']}",
                  f"  Local: {f['location']}",
                  f"  CVSS: {f['cvss_score']} ({f['cvss_vector']})",
                  f"  Descrição: {f['description']}",
                  f"  Evidência: {f['evidence']}",
                  f"  Recomendação: {f['recommendation']}", ""]
    lines += ["# Evidências e cadeia de custódia"]
    if not data["evidence"]:
        lines.append("Nenhuma evidência anexada.")
    for ev in data["evidence"]:
        lines.append(f"#{ev['id']} {ev['title']} | origem: {ev['origin']} | "
                     f"SHA-256: {ev['sha256']} | {ev['size']} bytes | "
                     f"coletada em {ev['collected_at']} por {ev['collected_by']}")
        for h in ev["custody_history"]:
            lines.append(f"  - {h['created_at']} {h['action']} por {h['actor']}: {h['detail']}")
    lines += ["", "# Resultado bruto (resumo)",
              json.dumps(data["result"], ensure_ascii=False)[:4000]]
    return lines


def report_pdf(conn, audit_id: int) -> bytes:
    data = audit_report_data(conn, audit_id)
    return build_pdf(f"CYBER HUNTER — Relatório de auditoria #{audit_id}", report_lines(data))


def case_dossier(conn, case_id: int) -> dict:
    from .fraud import split_facts_suspicions
    case = conn.execute("SELECT * FROM cases WHERE id=?", (case_id,)).fetchone()
    if not case:
        raise ValueError("caso não encontrado")
    complaints = db.rows(conn, "SELECT * FROM complaints WHERE case_id=? ORDER BY id", (case_id,))
    domains = db.rows(conn, "SELECT * FROM suspicious_domains WHERE case_id=?", (case_id,))
    evidence = db.rows(conn, "SELECT id,title,origin,sha256,size,collected_at,collected_by "
                             "FROM evidence WHERE case_id=?", (case_id,))
    for ev in evidence:
        ev["custody_history"] = db.rows(
            conn, "SELECT action,detail,actor,created_at FROM evidence_history "
                  "WHERE evidence_id=? ORDER BY id", (ev["id"],))
    return {"platform": "CYBER HUNTER — SENIOR EDITION", "disclaimer": DISCLAIMER,
            "case": dict(case), **split_facts_suspicions(complaints),
            "suspicious_domains": domains, "evidence": evidence,
            "generated_at_utc": db.now_iso()}
