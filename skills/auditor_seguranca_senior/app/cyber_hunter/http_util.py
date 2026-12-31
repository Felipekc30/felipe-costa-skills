"""Cliente HTTP mínimo com rate-limit (sem DoS, sem força bruta)."""
import ssl
import time
import urllib.error
import urllib.request

USER_AGENT = "CyberHunter-Senior/1.0 (auditoria autorizada; contato do responsavel no escopo)"


class RateLimitedClient:
    def __init__(self, min_interval=0.15, timeout=6.0, max_requests=120):
        self.min_interval = min_interval
        self.timeout = timeout
        self.max_requests = max_requests
        self.count = 0
        self._last = 0.0

    def fetch(self, url, method="GET", data=None, headers=None):
        if self.count >= self.max_requests:
            raise RuntimeError("limite de requisições da auditoria atingido")
        wait = self.min_interval - (time.monotonic() - self._last)
        if wait > 0:
            time.sleep(wait)
        self._last = time.monotonic()
        self.count += 1
        req = urllib.request.Request(url, data=data, method=method)
        req.add_header("User-Agent", USER_AGENT)
        for k, v in (headers or {}).items():
            req.add_header(k, v)

        class NoRedirect(urllib.request.HTTPRedirectHandler):
            def redirect_request(self, *a, **kw):
                return None

        opener = urllib.request.build_opener(NoRedirect)
        try:
            with opener.open(req, timeout=self.timeout) as resp:
                body = resp.read(512_000)
                return {"status": resp.status, "headers": dict(resp.headers.items()),
                        "set_cookies": resp.headers.get_all("Set-Cookie") or [],
                        "body": body.decode("utf-8", "replace"), "url": url}
        except urllib.error.HTTPError as exc:
            body = exc.read(512_000) if hasattr(exc, "read") else b""
            hdrs = dict(exc.headers.items()) if exc.headers else {}
            return {"status": exc.code, "headers": hdrs,
                    "set_cookies": exc.headers.get_all("Set-Cookie") or [] if exc.headers else [],
                    "body": body.decode("utf-8", "replace"), "url": url}
        except (urllib.error.URLError, ssl.SSLError, OSError) as exc:
            return {"status": 0, "headers": {}, "set_cookies": [], "body": "",
                    "url": url, "error": str(exc)}
