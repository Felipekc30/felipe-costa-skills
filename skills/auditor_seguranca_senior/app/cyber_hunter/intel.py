"""Módulo A — INTELLIGENCE passiva: DNS, TLS, cabeçalhos, fingerprint, robots/security.txt.

Somente informação pública, sem autenticação e sem sondas invasivas.
"""
import re
import socket
import ssl
from urllib.parse import urlparse

from . import dns_client
from .http_util import RateLimitedClient

TECH_SIGNATURES = [
    ("WordPress", [r"wp-content", r"wp-includes", r'name="generator" content="WordPress']),
    ("Laravel", [r"laravel_session", r"XSRF-TOKEN"]),
    ("Django", [r"csrftoken", r"__admin__"]),
    ("Express/Node.js", [r"X-Powered-By: Express", r"connect\.sid"]),
    ("PHP", [r"X-Powered-By: PHP", r"PHPSESSID", r"\.php(\?|$)"]),
    ("ASP.NET", [r"X-AspNet-Version", r"ASP\.NET_SessionId", r"__VIEWSTATE"]),
    ("React", [r"data-reactroot", r"react-dom", r"_next/static"]),
    ("Next.js", [r"_next/static", r"__NEXT_DATA__"]),
    ("Vue.js", [r"vue\.js", r"data-v-app", r"__NUXT__"]),
    ("Angular", [r"ng-version", r"angular\.js"]),
    ("Cloudflare", [r"cloudflare", r"cf-ray"]),
    ("nginx", [r"Server: nginx"]),
    ("Apache", [r"Server: Apache"]),
    ("Supabase", [r"supabase\.co"]),
    ("Vercel", [r"x-vercel-id", r"Server: Vercel"]),
]

SECURITY_HEADERS = ["Strict-Transport-Security", "Content-Security-Policy",
                    "X-Content-Type-Options", "X-Frame-Options", "Referrer-Policy",
                    "Permissions-Policy"]


def normalize_target(target: str) -> tuple[str, str]:
    """Retorna (host, base_url). Aceita domínio ou URL."""
    target = target.strip()
    if "://" not in target:
        host = target.split("/")[0].split(":")[0]
        return host, f"https://{target.rstrip('/')}"
    parsed = urlparse(target)
    return parsed.hostname or "", f"{parsed.scheme}://{parsed.netloc}"


def tls_info(host: str, port: int = 443, timeout: float = 6.0) -> dict:
    ctx = ssl.create_default_context()
    try:
        with socket.create_connection((host, port), timeout=timeout) as sock:
            with ctx.wrap_socket(sock, server_hostname=host) as tls:
                cert = tls.getpeercert()
                issuer = dict(x[0] for x in cert.get("issuer", ()))
                subject = dict(x[0] for x in cert.get("subject", ()))
                sans = [v for k, v in cert.get("subjectAltName", ()) if k == "DNS"]
                return {"ok": True, "protocol": tls.version(), "cipher": tls.cipher()[0],
                        "issuer": issuer.get("organizationName") or issuer.get("commonName", ""),
                        "subject": subject.get("commonName", ""), "sans": sans,
                        "not_before": cert.get("notBefore", ""), "not_after": cert.get("notAfter", "")}
    except (OSError, ssl.SSLError) as exc:
        return {"ok": False, "error": str(exc)}


def fingerprint(headers: dict, body: str) -> list[str]:
    haystack = "\n".join(f"{k}: {v}" for k, v in headers.items()) + "\n" + body[:200_000]
    found = []
    for tech, patterns in TECH_SIGNATURES:
        if any(re.search(p, haystack, re.I) for p in patterns):
            found.append(tech)
    return found


def passive_intel(target: str, client: RateLimitedClient | None = None,
                  dns_server: str = "8.8.8.8") -> dict:
    host, base = normalize_target(target)
    client = client or RateLimitedClient()
    is_local = host in ("localhost", "127.0.0.1", "::1")
    result = {"target": target, "host": host, "base_url": base, "mode": "passivo"}

    # DNS público (não se aplica a localhost)
    result["dns"] = {} if is_local else dns_client.query_all(host, server=dns_server)
    # IPs relacionados
    try:
        infos = socket.getaddrinfo(host, None)
        result["ips"] = sorted({i[4][0] for i in infos})
    except OSError as exc:
        result["ips"] = []
        result["ips_error"] = str(exc)
    # TLS (só https público)
    parsed = urlparse(base)
    if parsed.scheme == "https" and not is_local:
        result["tls"] = tls_info(host, parsed.port or 443)
    else:
        result["tls"] = {"ok": False, "error": "não aplicável (http/localhost)"}
    # Página inicial pública: cabeçalhos + fingerprint
    home = client.fetch(base + "/")
    result["http"] = {"status": home["status"],
                      "headers": {k: v for k, v in home["headers"].items()},
                      "error": home.get("error", "")}
    result["technologies"] = fingerprint(home["headers"], home["body"])
    result["security_headers_present"] = [h for h in SECURITY_HEADERS
                                          if any(k.lower() == h.lower() for k in home["headers"])]
    result["security_headers_missing"] = [h for h in SECURITY_HEADERS
                                          if h not in result["security_headers_present"]]
    # robots.txt / security.txt (arquivos públicos por definição)
    for name, path in (("robots_txt", "/robots.txt"),
                       ("security_txt", "/.well-known/security.txt")):
        resp = client.fetch(base + path)
        result[name] = {"status": resp["status"],
                        "excerpt": resp["body"][:1500] if resp["status"] == 200 else ""}
    # Infraestrutura relacionada a partir do DNS
    related = set()
    for qtype in ("MX", "NS", "CNAME"):
        for rec in result["dns"].get(qtype, []):
            related.add(rec["value"].split()[-1].rstrip("."))
    result["related_infrastructure"] = sorted(related)
    return result
