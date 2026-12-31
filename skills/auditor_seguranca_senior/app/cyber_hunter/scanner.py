"""Módulos B/C/D — auditoria ATIVA somente com autorização registrada ou lab local.

Trava em código: sem registro de autorização vigente para o domínio (ou alvo
localhost/127.0.0.1), a operação é bloqueada e a tentativa vai para o audit log.
Sondas não-destrutivas, com rate-limit. Nenhuma coleta/teste/uso de credenciais:
painel admin exposto é apenas REGISTRADO (rota/status/evidência), nunca acessado
com credencial de terceiro nem explorado além da confirmação de exposição.
"""
import re
import secrets
from urllib.parse import quote, urlparse

from . import db
from .cvss import cvss31_base_score, severity_for_score
from .http_util import RateLimitedClient
from .intel import SECURITY_HEADERS, normalize_target

LOCAL_HOSTS = {"localhost", "127.0.0.1", "::1"}
ADMIN_PATHS = ["/admin", "/admin/login", "/wp-admin", "/login", "/dashboard",
               "/painel", "/admin/panel", "/administrador"]
API_DOC_PATHS = ["/openapi.json", "/swagger.json", "/.well-known/openapi.json",
                 "/api/openapi.json", "/api/docs", "/swagger-ui", "/docs"]
API_PATHS = ["/api/users", "/api/admin", "/api/admin/users", "/api/config",
             "/api/usuarios", "/api/clientes"]

SQL_ERRORS = [r"you have an error in your sql", r"sqlite3\.operationalerror",
              r"unrecognized token", r"syntax error.{0,30}sql", r"pg_query\(\)",
              r"mysql_fetch", r"ora-\d{5}", r"microsoft ole db", r"sqlstate"]
SENSITIVE_PATTERNS = [
    ("e-mail", re.compile(r"[\w.+-]+@[\w-]+\.[\w.]+")),
    ("CPF (formato)", re.compile(r"\b\d{3}\.\d{3}\.\d{3}-\d{2}\b")),
    ("chave de API atribuída", re.compile(r"(?i)(api[_-]?key|secret|access[_-]?token)\s*[:=]\s*[\"'][^\"']{8,}[\"']")),
    ("JWT", re.compile(r"eyJ[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{5,}")),
    ("chave privada", re.compile(r"-----BEGIN (RSA |EC )?PRIVATE KEY-----")),
    ("cartão (formato)", re.compile(r"\b(?:\d[ -]?){13,16}\b")),
]


class AuthorizationBlocked(Exception):
    pass


def check_authorization(conn, host: str, actor: str):
    """Retorna ('lab-local'|'autorizacao', registro|None) ou levanta bloqueio."""
    host = (host or "").lower()
    if host in LOCAL_HOSTS:
        return "lab-local", None
    record = db.find_authorization(conn, host)
    if record:
        return "autorizacao", record
    db.log(conn, actor, "scan_ativo_BLOQUEADO",
           f"alvo={host} sem autorização vigente registrada")
    raise AuthorizationBlocked(
        f"BLOQUEADO: testes ativos contra '{host}' exigem registro de autorização "
        "vigente (domínio/escopo/responsável/limites/prazo) ou laboratório local. "
        "Use o modo passivo ou cadastre a autorização.")


def finding(module, title, vector, location, description, evidence, recommendation):
    score = cvss31_base_score(vector) if vector else 0.0
    return {"module": module, "title": title, "severity": severity_for_score(score),
            "cvss_vector": f"CVSS:3.1/{vector}" if vector else None, "cvss_score": score,
            "location": location, "description": description,
            "evidence": evidence[:1500], "recommendation": recommendation}


def _has_login_form(body: str) -> bool:
    return bool(re.search(r'type\s*=\s*["\']password["\']', body, re.I))


def _cookie_issues(set_cookies):
    issues = []
    for cookie in set_cookies:
        name = cookie.split("=")[0].strip()
        low = cookie.lower()
        missing = [f for f, pat in (("Secure", "secure"), ("HttpOnly", "httponly"),
                                    ("SameSite", "samesite")) if pat not in low]
        if missing:
            issues.append((name, missing))
    return issues


def sensitive_hits(body: str, location: str):
    """Reporta só tipo + local. O valor do segredo nunca é armazenado/exibido."""
    hits = []
    for kind, pattern in SENSITIVE_PATTERNS:
        if pattern.search(body or ""):
            hits.append({"type": kind, "location": location})
    return hits


def active_scan(conn, target: str, actor: str, client: RateLimitedClient | None = None) -> dict:
    host, base = normalize_target(target)
    # Se o alvo veio como URL completa, preserva esquema/porta/caminho base.
    if "://" in target:
        p = urlparse(target)
        base = f"{p.scheme}://{p.netloc}"
    mode, record = check_authorization(conn, host, actor)
    client = client or RateLimitedClient()
    findings, checked = [], []

    home = client.fetch(base + "/")
    checked.append({"path": "/", "status": home["status"]})

    # ---- Módulo B: painel admin, cookies, cabeçalhos ----
    missing_headers = [h for h in SECURITY_HEADERS
                       if not any(k.lower() == h.lower() for k in home["headers"])]
    if missing_headers and home["status"]:
        findings.append(finding(
            "B", "Cabeçalhos de segurança ausentes", "AV:N/AC:L/PR:N/UI:R/S:U/C:L/I:N/A:N",
            base + "/", "Resposta sem cabeçalhos de proteção do navegador.",
            "Ausentes: " + ", ".join(missing_headers),
            "Adicionar HSTS, CSP, X-Content-Type-Options, X-Frame-Options, Referrer-Policy e Permissions-Policy."))
    for name, missing in _cookie_issues(home["set_cookies"]):
        findings.append(finding(
            "B", f"Cookie de sessão sem flags ({name})", "AV:N/AC:L/PR:N/UI:R/S:U/C:L/I:L/A:N",
            base + "/", "Cookie emitido sem atributos de proteção.",
            f"Cookie '{name}' sem: {', '.join(missing)} (valor não registrado).",
            "Definir Secure, HttpOnly e SameSite=Lax/Strict nos cookies de sessão."))
    for path in ADMIN_PATHS:
        resp = client.fetch(base + path)
        checked.append({"path": path, "status": resp["status"]})
        location_hdr = resp["headers"].get("Location", "")
        if resp["status"] == 200 and not _has_login_form(resp["body"]) and path != "/login":
            # Exposição registrada apenas: rota/status/hash do corpo. Sem login,
            # sem coleta de credenciais, sem exploração adicional.
            import hashlib
            digest = hashlib.sha256(resp["body"].encode()).hexdigest()
            findings.append(finding(
                "B", f"Painel/rota administrativa exposta sem autenticação ({path})",
                "AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:N", base + path,
                "Rota administrativa responde 200 sem exigir autenticação. "
                "A plataforma registra a exposição e recomenda notificar o responsável; "
                "nenhuma credencial é coletada, testada ou utilizada.",
                f"GET {path} -> 200, sem formulário de login. SHA-256 do corpo: {digest}",
                "Exigir autenticação forte + autorização por papel, restringir por IP/VPN e revisar logs de acesso."))
        elif resp["status"] in (301, 302, 307, 308):
            checked[-1]["redirect"] = location_hdr

    # ---- Módulo C: sondas não-destrutivas ----
    marker = "chx" + secrets.token_hex(4)
    # XSS refletido
    payload = f"<script>{marker}</script>"
    resp = client.fetch(f"{base}/search?q={quote(payload)}")
    checked.append({"path": "/search (sonda XSS)", "status": resp["status"]})
    if resp["status"] == 200 and payload in resp["body"]:
        findings.append(finding(
            "C", "XSS refletido no parâmetro de busca", "AV:N/AC:L/PR:N/UI:R/S:C/C:L/I:L/A:N",
            f"{base}/search?q=", "Entrada do usuário refletida sem codificação HTML.",
            f"Marcador {marker} refletido dentro de <script> sem escape.",
            "Codificar saída (escape HTML) e aplicar CSP."))
    # SQL Injection baseada em erro (sonda com aspa; sem extração de dados)
    resp = client.fetch(f"{base}/search?q={quote(chr(39))}")
    checked.append({"path": "/search (sonda SQLi)", "status": resp["status"]})
    if any(re.search(p, resp["body"], re.I) for p in SQL_ERRORS):
        findings.append(finding(
            "C", "SQL Injection baseada em erro (parâmetro de busca)",
            "AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H", f"{base}/search?q=",
            "Aspa simples provoca erro de SQL exposto, indicando concatenação na consulta. "
            "Sonda não-destrutiva: nenhum dado foi extraído.",
            "Erro de banco de dados retornado na resposta (trecho omitido por segurança).",
            "Usar consultas parametrizadas/prepared statements e ocultar erros internos."))
    # CSRF: formulário POST sem token
    for path in ("/", "/transfer", "/settings", "/profile"):
        resp = client.fetch(base + path)
        forms = re.findall(r"<form[^>]*method\s*=\s*[\"']?post[^>]*>(.*?)</form>",
                           resp["body"], re.I | re.S)
        for form in forms:
            if not re.search(r"(csrf|_token|authenticity_token)", form, re.I):
                findings.append(finding(
                    "C", f"Formulário POST sem token CSRF ({path})",
                    "AV:N/AC:L/PR:N/UI:R/S:U/C:N/I:L/A:N", base + path,
                    "Formulário que altera estado sem token anti-CSRF.",
                    f"POST form em {path} sem campo csrf/_token.",
                    "Adicionar token CSRF por sessão e SameSite nos cookies."))
                break
    # SSRF: parâmetro de URL buscando recurso interno do próprio alvo autorizado
    resp = client.fetch(f"{base}/fetch?url={quote(base + '/internal')}")
    checked.append({"path": "/fetch (sonda SSRF)", "status": resp["status"]})
    if resp["status"] == 200 and "INTERNAL" in resp["body"]:
        findings.append(finding(
            "C", "SSRF: servidor busca URL arbitrária (recurso interno alcançado)",
            "AV:N/AC:L/PR:N/UI:N/S:C/C:H/I:N/A:N", f"{base}/fetch?url=",
            "Parâmetro de URL faz o servidor requisitar endereço interno sem validação.",
            "Resposta contém marcador do recurso interno /internal (conteúdo não armazenado).",
            "Allowlist de destinos, bloquear IPs privados/metadata e validar esquema."))
    # IDOR / falha de autorização: objetos sequenciais sem autenticação
    r1 = client.fetch(base + "/api/users/1")
    r2 = client.fetch(base + "/api/users/2")
    checked.append({"path": "/api/users/1..2 (sonda IDOR)", "status": r1["status"]})
    if r1["status"] == 200 and r2["status"] == 200 and r1["body"] != r2["body"]:
        findings.append(finding(
            "C", "Falha de autorização/IDOR: registros acessíveis por ID sequencial sem autenticação",
            "AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:N/A:N", base + "/api/users/{id}",
            "IDs 1 e 2 retornam registros distintos sem autenticação nem checagem de dono.",
            "GET /api/users/1 e /api/users/2 -> 200 com corpos distintos (valores não armazenados).",
            "Autenticação + autorização por objeto (dono/papel) em cada requisição."))

    # ---- Módulo D: API ----
    for path in API_DOC_PATHS:
        resp = client.fetch(base + path)
        checked.append({"path": path, "status": resp["status"]})
        if resp["status"] == 200 and re.search(r"(openapi|swagger)", resp["body"], re.I):
            findings.append(finding(
                "D", f"Documentação de API exposta ({path})", "AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:N/A:N",
                base + path, "Especificação OpenAPI/Swagger acessível sem autenticação.",
                f"GET {path} -> 200 com especificação da API.",
                "Restringir documentação em produção ou exigir autenticação."))
            break
    for path in API_PATHS:
        resp = client.fetch(base + path)
        checked.append({"path": path, "status": resp["status"]})
        if resp["status"] == 200 and len(resp["body"]) > 2:
            hits = sensitive_hits(resp["body"], base + path)
            findings.append(finding(
                "D", f"Endpoint de API sem autenticação ({path})",
                "AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:N/A:N", base + path,
                "Endpoint retorna dados sem exigir autenticação.",
                f"GET {path} -> 200 ({len(resp['body'])} bytes). Valores não armazenados.",
                "Exigir autenticação/autorização e minimizar dados retornados."))
            for hit in hits:
                findings.append(finding(
                    "D", f"Dado sensível em resposta pública: {hit['type']}",
                    "AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:N/A:N", hit["location"],
                    "Padrão de dado sensível detectado em resposta sem autenticação. "
                    "Somente tipo e local são registrados; o valor nunca é armazenado nem exibido.",
                    f"Tipo: {hit['type']} em {hit['location']} (valor omitido).",
                    "Remover o dado da resposta pública e rotacionar segredos expostos, se houver."))

    db.log(conn, actor, "scan_ativo_executado",
           f"alvo={base} via={mode} achados={len(findings)} requisicoes={client.count}")
    return {"target": base, "host": host, "mode": "autorizado", "authorization": mode,
            "authorization_record": record, "checked": checked, "findings": findings,
            "requests": client.count}
