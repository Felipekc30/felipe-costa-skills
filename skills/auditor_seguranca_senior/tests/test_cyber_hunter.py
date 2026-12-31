"""Testes automatizados da CYBER HUNTER — SENIOR EDITION (unittest, stdlib).

Rodar a partir da raiz da skill:
  python3 -m unittest discover -s tests -v
"""
import hashlib
import json
import os
import struct
import sys
import threading
import unittest
import urllib.request

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
sys.path.insert(0, os.path.join(ROOT, "app"))
sys.path.insert(0, os.path.join(ROOT, "lab"))

import vulnerable_app  # noqa: E402
from seu-auditor import auth, db, dns_client, fraud, intel, pdf, report, scanner, server  # noqa: E402
from seu-auditor.cvss import cvss31_base_score, severity_for_score  # noqa: E402
from seu-auditor.http_util import RateLimitedClient  # noqa: E402


class LabFixture(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.lab = vulnerable_app.make_server(0)
        cls.port = cls.lab.server_address[1]
        cls.base = f"http://127.0.0.1:{cls.port}"
        threading.Thread(target=cls.lab.serve_forever, daemon=True).start()

    @classmethod
    def tearDownClass(cls):
        cls.lab.shutdown()


class TestCVSS(unittest.TestCase):
    def test_vetores_conhecidos(self):
        casos = {
            "AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H": 9.8,   # RCE clássico
            "AV:N/AC:L/PR:N/UI:N/S:C/C:H/I:H/A:H": 10.0,  # escopo alterado
            "AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:N/A:N": 7.5,   # vazamento
            "AV:N/AC:L/PR:N/UI:R/S:C/C:L/I:L/A:N": 6.1,   # XSS refletido (FIRST)
            "AV:N/AC:L/PR:N/UI:N/S:U/C:N/I:N/A:N": 0.0,
            "CVSS:3.1/AV:L/AC:L/PR:L/UI:N/S:U/C:H/I:H/A:H": 7.8,
        }
        for vector, expected in casos.items():
            with self.subTest(vector=vector):
                self.assertEqual(cvss31_base_score(vector), expected)

    def test_gravidades(self):
        self.assertEqual(severity_for_score(0), "Informativo")
        self.assertEqual(severity_for_score(3.9), "Baixo")
        self.assertEqual(severity_for_score(6.9), "Médio")
        self.assertEqual(severity_for_score(8.9), "Alto")
        self.assertEqual(severity_for_score(9.0), "Crítico")


class TestAuthRBAC(unittest.TestCase):
    def setUp(self):
        self.conn = db.connect(":memory:")

    def test_senha_pbkdf2_e_sessao_hasheada(self):
        db.create_user(self.conn, "admin1", "senha-forte-123", "admin")
        stored = self.conn.execute("SELECT password_hash FROM users").fetchone()[0]
        self.assertTrue(stored.startswith("pbkdf2_sha256$"))
        self.assertNotIn("senha-forte-123", stored)
        self.assertIsNone(db.authenticate(self.conn, "admin1", "errada-errada"))
        result = db.authenticate(self.conn, "admin1", "senha-forte-123")
        self.assertIsNotNone(result)
        token_hash = self.conn.execute("SELECT token_hash FROM sessions").fetchone()[0]
        self.assertNotEqual(token_hash, result["token"])  # só o hash fica no banco
        self.assertEqual(db.user_for_token(self.conn, result["token"])["role"], "admin")

    def test_senha_curta_recusada(self):
        with self.assertRaises(ValueError):
            db.create_user(self.conn, "x", "curta", "admin")

    def test_rbac(self):
        self.assertTrue(auth.can("admin", "authorization_write"))
        self.assertTrue(auth.can("auditor", "scan_active"))
        self.assertFalse(auth.can("auditor", "authorization_write"))
        self.assertFalse(auth.can("visualizador", "scan_passive"))
        self.assertTrue(auth.can("visualizador", "read"))


class TestAuthorizationGate(LabFixture):
    def test_bloqueia_alvo_sem_autorizacao_e_registra(self):
        conn = db.connect(":memory:")
        with self.assertRaises(scanner.AuthorizationBlocked):
            scanner.active_scan(conn, "https://plataforma-estrangeira-exemplo.com", "tester")
        logs = db.rows(conn, "SELECT * FROM audit_log WHERE action='scan_ativo_BLOQUEADO'")
        self.assertEqual(len(logs), 1)
        self.assertIn("plataforma-estrangeira-exemplo.com", logs[0]["detail"])

    def test_autorizacao_expirada_nao_libera(self):
        conn = db.connect(":memory:")
        db.create_authorization(conn, "exemplo.com", "web", "Responsável", "sem DoS",
                                "2020-01-01", "tester")
        with self.assertRaises(scanner.AuthorizationBlocked):
            scanner.check_authorization(conn, "exemplo.com", "tester")

    def test_lab_local_liberado(self):
        conn = db.connect(":memory:")
        mode, _ = scanner.check_authorization(conn, "127.0.0.1", "tester")
        self.assertEqual(mode, "lab-local")


class TestPassiveIntel(LabFixture):
    def test_intel_contra_lab(self):
        result = intel.passive_intel(self.base, client=RateLimitedClient(min_interval=0))
        self.assertEqual(result["http"]["status"], 200)
        self.assertIn("PHP", result["technologies"])
        self.assertIn("Content-Security-Policy", result["security_headers_missing"])
        self.assertEqual(result["robots_txt"]["status"], 200)
        self.assertIn("127.0.0.1", result["ips"])

    def test_dns_parser(self):
        # Resposta DNS montada à mão: example.com A 93.184.216.34
        header = struct.pack(">HHHHHH", 1, 0x8180, 1, 1, 0, 0)
        qname = b"\x07example\x03com\x00"
        question = qname + struct.pack(">HH", 1, 1)
        answer = b"\xc0\x0c" + struct.pack(">HHIH", 1, 1, 300, 4) + bytes([93, 184, 216, 34])
        records = dns_client.parse_response(header + question + answer)
        self.assertEqual(records[0]["value"], "93.184.216.34")
        self.assertEqual(records[0]["type"], "A")


class TestActiveScanLab(LabFixture):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.conn = db.connect(":memory:")
        cls.result = scanner.active_scan(cls.conn, cls.base, "tester",
                                         client=RateLimitedClient(min_interval=0))
        cls.titles = " | ".join(f["title"] for f in cls.result["findings"])

    def test_detecta_vulnerabilidades_do_lab(self):
        for esperado in ("SQL Injection", "XSS refletido", "administrativa exposta",
                         "IDOR", "API sem autenticação", "Cookie de sessão sem flags",
                         "Cabeçalhos de segurança ausentes", "sem token CSRF",
                         "SSRF", "Documentação de API exposta", "Dado sensível"):
            with self.subTest(esperado=esperado):
                self.assertIn(esperado, self.titles)

    def test_nenhum_segredo_armazenado_nos_achados(self):
        blob = json.dumps(self.result["findings"], ensure_ascii=False)
        for segredo in ("um@exemplo-ficticio.local", "000.000.000-00",
                        "valor-ficticio-de-sessao", "1234.56"):
            self.assertNotIn(segredo, blob)

    def test_achados_tem_cvss_e_recomendacao(self):
        for f in self.result["findings"]:
            self.assertGreaterEqual(f["cvss_score"], 0)
            self.assertIn(f["severity"], ("Informativo", "Baixo", "Médio", "Alto", "Crítico"))
            self.assertTrue(f["recommendation"])


class TestFraudForensicsPdf(unittest.TestCase):
    def test_score_e_separacao_fato_suspeita(self):
        scored = fraud.fraud_score(["promessa_rentabilidade", "saque_condicionado_deposito"])
        self.assertEqual(scored["score"], 50)
        self.assertEqual(scored["level"], "alto")
        split = fraud.split_facts_suspicions(
            [{"kind": "fato"}, {"kind": "suspeita"}, {"kind": "fato"}])
        self.assertEqual(len(split["fatos_comprovados"]), 2)
        self.assertEqual(len(split["suspeitas"]), 1)

    def test_evidencia_hash_e_custodia(self):
        conn = db.connect(":memory:")
        content = b"evidencia ficticia"
        ev_id = db.add_evidence(conn, "Print fictício", "lab local", content, "tester")
        row = conn.execute("SELECT * FROM evidence WHERE id=?", (ev_id,)).fetchone()
        self.assertEqual(row["sha256"], hashlib.sha256(content).hexdigest())
        hist = db.rows(conn, "SELECT * FROM evidence_history WHERE evidence_id=?", (ev_id,))
        self.assertEqual(hist[0]["action"], "coleta")

    def test_pdf_valido(self):
        data = pdf.build_pdf("Título de teste", ["# Seção", "Linha de conteúdo."] * 60)
        self.assertTrue(data.startswith(b"%PDF-1.4"))
        self.assertIn(b"%%EOF", data)
        self.assertIn(b"/Type /Catalog", data)


class TestServerHTTP(LabFixture):
    """Setup/login/dashboard/RBAC/scan/relatório via HTTP real."""

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.conn = db.connect(":memory:")
        cls.srv = server.make_server(cls.conn, port=0)
        cls.sport = cls.srv.server_address[1]
        threading.Thread(target=cls.srv.serve_forever, daemon=True).start()
        cls.api = f"http://127.0.0.1:{cls.sport}"

    @classmethod
    def tearDownClass(cls):
        cls.srv.shutdown()
        super().tearDownClass()

    def _req(self, path, method="GET", body=None, cookie=None):
        req = urllib.request.Request(self.api + path, method=method,
                                     data=json.dumps(body).encode() if body is not None else None,
                                     headers={"Content-Type": "application/json",
                                              **({"Cookie": cookie} if cookie else {})})
        try:
            with urllib.request.urlopen(req, timeout=10) as resp:
                return resp.status, resp.headers, resp.read()
        except urllib.error.HTTPError as exc:
            return exc.code, exc.headers, exc.read()

    def test_fluxo_completo(self):
        status, _, body = self._req("/api/setup-status")
        self.assertTrue(json.loads(body)["needs_setup"])
        status, _, _ = self._req("/api/setup", "POST",
                                 {"username": "usuario", "password": "senha-do-admin-1"})
        self.assertEqual(status, 201)
        status, _, _ = self._req("/api/setup", "POST",
                                 {"username": "outro", "password": "senha-do-admin-2"})
        self.assertEqual(status, 409)  # setup só uma vez, sem senha padrão
        status, headers, body = self._req("/api/login", "POST",
                                          {"username": "usuario", "password": "senha-do-admin-1"})
        self.assertEqual(status, 200)
        cookie = headers["Set-Cookie"].split(";")[0]
        self.assertIn("HttpOnly", headers["Set-Cookie"])
        status, _, body = self._req("/")
        self.assertEqual(status, 200)
        self.assertIn(b"CYBER", body)
        # visualizador não cria autorização (RBAC via HTTP)
        self._req("/api/users", "POST",
                  {"username": "leitor", "password": "senha-leitor-123", "role": "visualizador"},
                  cookie)
        _, headers, _ = self._req("/api/login", "POST",
                                  {"username": "leitor", "password": "senha-leitor-123"})
        leitor = headers["Set-Cookie"].split(";")[0]
        status, _, _ = self._req("/api/authorizations", "POST",
                                 {"domain": "x.com", "scope": "s", "responsible": "r",
                                  "limits": "l", "valid_until": "2030-01-01"}, leitor)
        self.assertEqual(status, 403)
        # scan ativo sem autorização -> bloqueado 403
        status, _, body = self._req("/api/scans/active", "POST",
                                    {"target": "https://sem-autorizacao-exemplo.com"}, cookie)
        self.assertEqual(status, 403)
        self.assertTrue(json.loads(body)["blocked"])
        # scan do lab -> achados + relatório PDF
        status, _, body = self._req("/api/scans/active", "POST", {"target": self.base}, cookie)
        self.assertEqual(status, 201)
        data = json.loads(body)
        self.assertGreaterEqual(len(data["findings"]), 8)
        status, _, body = self._req(f"/api/reports/{data['audit_id']}.pdf", cookie=cookie)
        self.assertEqual(status, 200)
        self.assertTrue(body.startswith(b"%PDF"))
        status, _, body = self._req(f"/api/reports/{data['audit_id']}.json", cookie=cookie)
        dossier = json.loads(body)
        self.assertTrue(dossier["evidence"])  # evidência automática com hash
        self.assertEqual(len(dossier["evidence"][0]["sha256"]), 64)


if __name__ == "__main__":
    unittest.main()
