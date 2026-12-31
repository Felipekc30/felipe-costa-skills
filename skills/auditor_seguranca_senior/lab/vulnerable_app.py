#!/usr/bin/env python3
"""LABORATÓRIO ISOLADO — aplicação intencionalmente vulnerável, SÓ localhost.

Dados 100% fictícios. Vulnerabilidades plantadas para validar a auditoria
autorizada: SQLi baseada em erro, XSS refletido, IDOR, /admin exposto sem
auth, API sem auth com dados fictícios, SSRF, formulário sem CSRF, cookie
sem flags, cabeçalhos de segurança ausentes, OpenAPI exposta.
NUNCA exponha este laboratório na internet.
"""
import json
import sqlite3
import urllib.request
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlparse

USERS = [
    {"id": 1, "name": "Usuario Ficticio Um", "email": "um@exemplo-ficticio.local",
     "cpf": "000.000.000-00", "balance": 1234.56},
    {"id": 2, "name": "Usuario Ficticio Dois", "email": "dois@exemplo-ficticio.local",
     "cpf": "111.111.111-11", "balance": 78.90},
]
PRODUCTS = [("Produto Ficticio A", 10.0), ("Produto Ficticio B", 20.0)]


def _db():
    conn = sqlite3.connect(":memory:")
    conn.execute("CREATE TABLE products(name TEXT, price REAL)")
    conn.executemany("INSERT INTO products VALUES(?,?)", PRODUCTS)
    return conn


class LabHandler(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def _send(self, status, body, ctype="text/html; charset=utf-8", extra=None):
        data = body.encode() if isinstance(body, str) else body
        self.send_response(status)
        self.send_header("Content-Type", ctype)
        self.send_header("Server", "LabVulneravel/1.0")
        self.send_header("X-Powered-By", "PHP/8.0-ficticio")
        for k, v in (extra or {}).items():
            self.send_header(k, v)
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        parsed = urlparse(self.path)
        path, qs = parsed.path, parse_qs(parsed.query)
        if path == "/":
            self._send(200, """<html><head><title>Lab Ficticio</title></head><body>
            <h1>Plataforma Ficticia (laboratorio)</h1>
            <form action="/search"><input name="q"><button>Buscar</button></form>
            </body></html>""",
                       extra={"Set-Cookie": "session=valor-ficticio-de-sessao; Path=/"})
        elif path == "/search":
            q = qs.get("q", [""])[0]
            conn = _db()
            try:
                # VULNERÁVEL DE PROPÓSITO: concatenação direta (SQLi baseada em erro).
                rows = conn.execute(
                    f"SELECT name, price FROM products WHERE name LIKE '%{q}%'").fetchall()
                items = "".join(f"<li>{n} — R$ {p}</li>" for n, p in rows)
                # VULNERÁVEL DE PROPÓSITO: reflexão sem escape (XSS refletido).
                self._send(200, f"<html><body><h2>Resultados para: {q}</h2><ul>{items}</ul></body></html>")
            except sqlite3.Error as exc:
                self._send(200, f"<html><body>sqlite3.OperationalError: {exc}</body></html>")
        elif path == "/admin":
            # VULNERÁVEL DE PROPÓSITO: painel admin sem autenticação (dados fictícios).
            self._send(200, "<html><body><h1>Painel Administrativo Ficticio</h1>"
                            "<p>Total de usuarios ficticios: 2</p></body></html>")
        elif path == "/login":
            self._send(200, '<html><body><form method="post" action="/login">'
                            '<input name="user"><input type="password" name="pass">'
                            '<button>Entrar</button></form></body></html>')
        elif path == "/transfer":
            # VULNERÁVEL DE PROPÓSITO: POST sem token CSRF.
            self._send(200, '<html><body><form method="post" action="/transfer">'
                            '<input name="amount"><button>Transferir</button></form></body></html>')
        elif path == "/fetch":
            url = qs.get("url", [""])[0]
            try:
                # VULNERÁVEL DE PROPÓSITO: SSRF sem validação de destino.
                with urllib.request.urlopen(url, timeout=4) as resp:
                    self._send(200, resp.read().decode("utf-8", "replace"))
            except Exception as exc:
                self._send(502, f"erro ao buscar: {exc}")
        elif path == "/internal":
            self._send(200, "INTERNAL-MARKER recurso interno ficticio", "text/plain")
        elif path == "/openapi.json":
            self._send(200, json.dumps({"openapi": "3.0.0",
                                        "info": {"title": "API Ficticia", "version": "1"},
                                        "paths": {"/api/users": {"get": {}}}}),
                       "application/json")
        elif path == "/api/users":
            # VULNERÁVEL DE PROPÓSITO: API sem autenticação com dados fictícios.
            self._send(200, json.dumps(USERS), "application/json")
        elif path.startswith("/api/users/"):
            try:
                uid = int(path.rsplit("/", 1)[1])
            except ValueError:
                return self._send(400, "id invalido")
            user = next((u for u in USERS if u["id"] == uid), None)
            if not user:
                return self._send(404, "nao encontrado")
            # VULNERÁVEL DE PROPÓSITO: IDOR sem autenticação/autorização.
            self._send(200, json.dumps(user), "application/json")
        elif path == "/robots.txt":
            self._send(200, "User-agent: *\nDisallow: /admin\n", "text/plain")
        else:
            self._send(404, "nao encontrado")

    def do_POST(self):
        self._send(200, "ok (laboratorio ficticio)")


def make_server(port=8765):
    return ThreadingHTTPServer(("127.0.0.1", port), LabHandler)


if __name__ == "__main__":
    import sys
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8765
    print(f"Lab vulneravel (ficticio) em http://127.0.0.1:{port} — somente localhost")
    make_server(port).serve_forever()
