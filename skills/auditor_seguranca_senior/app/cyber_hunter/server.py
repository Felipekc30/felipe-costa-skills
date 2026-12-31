"""Servidor da plataforma: dashboard + API JSON (http.server, só stdlib)."""
import json
import os
import re
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlparse

from . import auth, db, fraud, intel, report, scanner

DASHBOARD = os.path.join(os.path.dirname(__file__), "dashboard.html")


def run_passive(conn, target, actor):
    audit_id = db.create_audit(conn, target, "passivo", ["A"], actor)
    try:
        result = intel.passive_intel(target)
        db.touch_domain(conn, result["host"])
        summary = (f"Intel passivo de {result['host']}: HTTP {result['http']['status']}, "
                   f"tecnologias: {', '.join(result['technologies']) or 'não identificadas'}, "
                   f"cabeçalhos de segurança ausentes: {len(result['security_headers_missing'])}.")
        if result["security_headers_missing"] and result["http"]["status"]:
            db.add_finding(conn, audit_id, scanner.finding(
                "A", "Cabeçalhos de segurança ausentes (observação passiva)",
                "AV:N/AC:L/PR:N/UI:R/S:U/C:L/I:N/A:N", result["base_url"] + "/",
                "Observado em resposta pública, sem sondas invasivas.",
                "Ausentes: " + ", ".join(result["security_headers_missing"]),
                "Adicionar os cabeçalhos de segurança recomendados."))
        db.finish_audit(conn, audit_id, "concluida", summary, result)
        db.log(conn, actor, "scan_passivo", target)
        return audit_id, result, summary
    except Exception as exc:
        db.finish_audit(conn, audit_id, "erro", str(exc), {})
        raise


def run_active(conn, target, actor):
    # A trava roda antes de criar a auditoria: bloqueio não vira "auditoria".
    host, _ = intel.normalize_target(target)
    scanner.check_authorization(conn, host, actor)
    audit_id = db.create_audit(conn, target, "autorizado", ["B", "C", "D"], actor)
    try:
        result = scanner.active_scan(conn, target, actor)
        db.touch_domain(conn, result["host"])
        for f in result["findings"]:
            db.add_finding(conn, audit_id, f)
        by_sev = {}
        for f in result["findings"]:
            by_sev[f["severity"]] = by_sev.get(f["severity"], 0) + 1
        summary = (f"Auditoria autorizada de {result['target']} via {result['authorization']}: "
                   f"{len(result['findings'])} achados "
                   f"({', '.join(f'{k}={v}' for k, v in by_sev.items()) or 'nenhum'}), "
                   f"{result['requests']} requisições com rate-limit.")
        db.finish_audit(conn, audit_id, "concluida", summary,
                        {"checked": result["checked"], "authorization": result["authorization"],
                         "requests": result["requests"]})
        # Evidência forense automática do resultado (hash + custódia).
        payload = json.dumps(result, ensure_ascii=False, default=str).encode()
        db.add_evidence(conn, f"Resultado bruto da auditoria #{audit_id}", result["target"],
                        payload, actor, audit_id=audit_id)
        return audit_id, result, summary
    except Exception as exc:
        db.finish_audit(conn, audit_id, "erro", str(exc), {})
        raise


class Handler(BaseHTTPRequestHandler):
    conn = None  # injetado por make_server

    def log_message(self, *args):
        pass

    # ---------- helpers ----------
    def _send(self, status, body, ctype="application/json", extra=None):
        data = body if isinstance(body, bytes) else (
            json.dumps(body, ensure_ascii=False).encode() if ctype == "application/json"
            else body.encode())
        self.send_response(status)
        self.send_header("Content-Type", ctype)
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("X-Frame-Options", "DENY")
        self.send_header("Referrer-Policy", "no-referrer")
        for k, v in (extra or {}).items():
            self.send_header(k, v)
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def _body(self):
        length = int(self.headers.get("Content-Length") or 0)
        raw = self.rfile.read(length) if length else b"{}"
        try:
            return json.loads(raw or b"{}")
        except json.JSONDecodeError:
            return {}

    def _token(self):
        cookie = self.headers.get("Cookie") or ""
        m = re.search(r"ch_session=([^;]+)", cookie)
        return m.group(1) if m else None

    def _user(self):
        return db.user_for_token(self.conn, self._token())

    def _require(self, permission):
        user = self._user()
        if not user:
            self._send(401, {"error": "não autenticado"})
            return None
        if not auth.can(user["role"], permission):
            db.log(self.conn, user["username"], "permissao_negada", permission)
            self._send(403, {"error": f"papel '{user['role']}' sem permissão '{permission}'"})
            return None
        return user

    # ---------- rotas ----------
    def do_GET(self):
        path = urlparse(self.path).path
        if path == "/":
            with open(DASHBOARD, encoding="utf-8") as fh:
                return self._send(200, fh.read(), "text/html; charset=utf-8")
        if path == "/api/setup-status":
            return self._send(200, {"needs_setup": db.user_count(self.conn) == 0})
        if path == "/api/me":
            user = self._user()
            return self._send(200 if user else 401, user or {"error": "não autenticado"})
        m = re.match(r"^/api/reports/(\d+)\.(pdf|json)$", path)
        if m:
            if not self._require("report_export"):
                return
            audit_id, fmt = int(m.group(1)), m.group(2)
            try:
                if fmt == "pdf":
                    return self._send(200, report.report_pdf(self.conn, audit_id),
                                      "application/pdf",
                                      {"Content-Disposition":
                                       f'attachment; filename="seu-auditor-auditoria-{audit_id}.pdf"'})
                return self._send(200, report.audit_report_data(self.conn, audit_id))
            except ValueError as exc:
                return self._send(404, {"error": str(exc)})
        m = re.match(r"^/api/cases/(\d+)/dossier\.(pdf|json)$", path)
        if m:
            if not self._require("report_export"):
                return
            try:
                dossier = report.case_dossier(self.conn, int(m.group(1)))
            except ValueError as exc:
                return self._send(404, {"error": str(exc)})
            if m.group(2) == "json":
                return self._send(200, dossier)
            from .pdf import build_pdf
            lines = [report.DISCLAIMER, "", f"Caso: {dossier['case']['title']}",
                     f"Status: {dossier['case']['status']}", "", "# Fatos comprovados"]
            lines += [f"- [{c['source']}] {c['description']} ({c['reference']})"
                      for c in dossier["fatos_comprovados"]] or ["Nenhum."]
            lines += ["", "# Suspeitas (não comprovadas)"]
            lines += [f"- [{c['source']}] {c['description']} ({c['reference']})"
                      for c in dossier["suspeitas"]] or ["Nenhuma."]
            lines += ["", "# Domínios suspeitos"]
            lines += [f"- {d['domain']} score={d['fraud_score']} indicadores={d['indicators']}"
                      for d in dossier["suspicious_domains"]] or ["Nenhum."]
            lines += ["", "# Evidências"]
            lines += [f"- #{e['id']} {e['title']} SHA-256={e['sha256']} origem={e['origin']}"
                      for e in dossier["evidence"]] or ["Nenhuma."]
            return self._send(200, build_pdf("CYBER HUNTER — Dossiê de caso", lines),
                              "application/pdf")
        if path.startswith("/api/"):
            if not self._require("read"):
                return
            return self._api_get(path)
        return self._send(404, {"error": "rota não encontrada"})

    def _api_get(self, path):
        c = self.conn
        if path == "/api/stats":
            sev = {r["severity"]: r["c"] for r in c.execute(
                "SELECT severity, COUNT(*) c FROM findings GROUP BY severity")}
            return self._send(200, {
                "domains": c.execute("SELECT COUNT(*) c FROM domains").fetchone()["c"],
                "audits": c.execute("SELECT COUNT(*) c FROM audits").fetchone()["c"],
                "findings": c.execute("SELECT COUNT(*) c FROM findings").fetchone()["c"],
                "findings_by_severity": sev,
                "evidence": c.execute("SELECT COUNT(*) c FROM evidence").fetchone()["c"],
                "cases": c.execute("SELECT COUNT(*) c FROM cases").fetchone()["c"],
                "authorizations": c.execute(
                    "SELECT COUNT(*) c FROM authorizations WHERE active=1").fetchone()["c"]})
        routes = {
            "/api/domains": "SELECT * FROM domains ORDER BY last_seen DESC",
            "/api/audits": "SELECT id,target,mode,modules,status,summary,created_by,created_at,finished_at FROM audits ORDER BY id DESC",
            "/api/findings": "SELECT * FROM findings ORDER BY cvss_score DESC, id DESC LIMIT 300",
            "/api/evidence": "SELECT id,audit_id,case_id,title,origin,sha256,size,collected_at,collected_by FROM evidence ORDER BY id DESC",
            "/api/authorizations": "SELECT * FROM authorizations ORDER BY id DESC",
            "/api/cases": "SELECT * FROM cases ORDER BY id DESC",
            "/api/complaints": "SELECT * FROM complaints ORDER BY id DESC",
            "/api/suspicious-domains": "SELECT * FROM suspicious_domains ORDER BY fraud_score DESC",
            "/api/users": "SELECT id,username,role,created_at FROM users ORDER BY id",
        }
        if path == "/api/audit-log":
            if not self._require("audit_log_read"):
                return
            return self._send(200, db.rows(c, "SELECT * FROM audit_log ORDER BY id DESC LIMIT 300"))
        if path in routes:
            return self._send(200, db.rows(c, routes[path]))
        return self._send(404, {"error": "rota não encontrada"})

    def do_POST(self):
        path = urlparse(self.path).path
        data = self._body()
        c = self.conn
        try:
            if path == "/api/setup":
                if db.user_count(c) > 0:
                    return self._send(409, {"error": "setup já concluído"})
                uid = db.create_user(c, data["username"], data["password"], "admin")
                db.log(c, data["username"], "setup_admin_criado")
                return self._send(201, {"id": uid, "role": "admin"})
            if path == "/api/login":
                result = db.authenticate(c, data.get("username", ""), data.get("password", ""))
                if not result:
                    return self._send(401, {"error": "credenciais inválidas"})
                cookie = (f"ch_session={result['token']}; Path=/; HttpOnly; "
                          "SameSite=Strict; Max-Age=43200")
                return self._send(200, {"user": result["user"]}, extra={"Set-Cookie": cookie})
            if path == "/api/logout":
                db.destroy_session(c, self._token())
                return self._send(200, {"ok": True},
                                  extra={"Set-Cookie": "ch_session=; Path=/; Max-Age=0"})
            if path == "/api/users":
                user = self._require("user_write")
                if not user:
                    return
                uid = db.create_user(c, data["username"], data["password"], data["role"])
                db.log(c, user["username"], "usuario_criado", data["username"])
                return self._send(201, {"id": uid})
            if path == "/api/authorizations":
                user = self._require("authorization_write")
                if not user:
                    return
                aid = db.create_authorization(c, data["domain"], data["scope"],
                                              data["responsible"], data["limits"],
                                              data["valid_until"], user["username"])
                return self._send(201, {"id": aid})
            if path == "/api/scans/passive":
                user = self._require("scan_passive")
                if not user:
                    return
                audit_id, result, summary = run_passive(c, data["target"], user["username"])
                return self._send(201, {"audit_id": audit_id, "summary": summary, "result": result})
            if path == "/api/scans/active":
                user = self._require("scan_active")
                if not user:
                    return
                audit_id, result, summary = run_active(c, data["target"], user["username"])
                return self._send(201, {"audit_id": audit_id, "summary": summary,
                                        "findings": result["findings"],
                                        "checked": result["checked"]})
            if path == "/api/cases":
                user = self._require("case_write")
                if not user:
                    return
                cur = c.execute("INSERT INTO cases(title,status,summary,created_by,created_at) "
                                "VALUES(?,?,?,?,?)", (data["title"], data.get("status", "aberto"),
                                                      data.get("summary", ""), user["username"],
                                                      db.now_iso()))
                c.commit()
                return self._send(201, {"id": cur.lastrowid})
            if path == "/api/complaints":
                user = self._require("case_write")
                if not user:
                    return
                if data.get("kind") not in ("fato", "suspeita"):
                    return self._send(400, {"error": "kind deve ser 'fato' ou 'suspeita'"})
                cur = c.execute("INSERT INTO complaints(case_id,source,reference,description,kind,created_at) "
                                "VALUES(?,?,?,?,?,?)",
                                (data.get("case_id"), data["source"], data.get("reference", ""),
                                 data["description"], data["kind"], db.now_iso()))
                c.commit()
                return self._send(201, {"id": cur.lastrowid})
            if path == "/api/suspicious-domains":
                user = self._require("case_write")
                if not user:
                    return
                scored = fraud.fraud_score(data.get("indicators", []))
                cur = c.execute("INSERT INTO suspicious_domains(case_id,domain,indicators,fraud_score,created_at) "
                                "VALUES(?,?,?,?,?)",
                                (data.get("case_id"), data["domain"],
                                 json.dumps(data.get("indicators", [])), scored["score"], db.now_iso()))
                c.commit()
                return self._send(201, {"id": cur.lastrowid, **scored})
            if path == "/api/evidence":
                user = self._require("evidence_write")
                if not user:
                    return
                content = (data.get("content_text") or "").encode()
                ev_id = db.add_evidence(c, data["title"], data["origin"], content,
                                        user["username"], audit_id=data.get("audit_id"),
                                        case_id=data.get("case_id"),
                                        content_text=data.get("content_text", ""))
                row = c.execute("SELECT sha256 FROM evidence WHERE id=?", (ev_id,)).fetchone()
                return self._send(201, {"id": ev_id, "sha256": row["sha256"]})
            if path == "/api/cvss":
                if not self._require("read"):
                    return
                from .cvss import cvss31_base_score, severity_for_score
                score = cvss31_base_score(data["vector"])
                return self._send(200, {"score": score, "severity": severity_for_score(score)})
        except scanner.AuthorizationBlocked as exc:
            return self._send(403, {"error": str(exc), "blocked": True})
        except (KeyError, ValueError) as exc:
            return self._send(400, {"error": f"dados inválidos: {exc}"})
        return self._send(404, {"error": "rota não encontrada"})


def make_server(conn, host="127.0.0.1", port=8766):
    handler = type("BoundHandler", (Handler,), {"conn": conn})
    return ThreadingHTTPServer((host, port), handler)


def serve(db_path, host="127.0.0.1", port=8766):
    conn = db.connect(db_path)
    server = make_server(conn, host, port)
    print(f"CYBER HUNTER — SENIOR EDITION em http://{host}:{port} (banco: {db_path})")
    print("Primeiro acesso: abra o endereço e crie o administrador na tela de setup.")
    server.serve_forever()
