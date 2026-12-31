"""Autenticação: PBKDF2-HMAC-SHA256, sessões com token hasheado, RBAC."""
import hashlib
import hmac
import secrets

ITERATIONS = 260_000
ROLES = ("admin", "auditor", "visualizador")

# Permissões por papel. visualizador = somente leitura.
PERMISSIONS = {
    "admin": {"read", "scan_passive", "scan_active", "case_write", "evidence_write",
              "authorization_write", "user_write", "report_export", "audit_log_read"},
    "auditor": {"read", "scan_passive", "scan_active", "case_write", "evidence_write",
                "report_export"},
    "visualizador": {"read"},
}


def can(role: str, permission: str) -> bool:
    return permission in PERMISSIONS.get(role, set())


def hash_password(password: str) -> str:
    if len(password) < 10:
        raise ValueError("senha deve ter pelo menos 10 caracteres")
    salt = secrets.token_bytes(16)
    dk = hashlib.pbkdf2_hmac("sha256", password.encode(), salt, ITERATIONS)
    return f"pbkdf2_sha256${ITERATIONS}${salt.hex()}${dk.hex()}"


def verify_password(password: str, stored: str) -> bool:
    try:
        algo, iters, salt_hex, hash_hex = stored.split("$")
        if algo != "pbkdf2_sha256":
            return False
        dk = hashlib.pbkdf2_hmac("sha256", password.encode(),
                                 bytes.fromhex(salt_hex), int(iters))
        return hmac.compare_digest(dk.hex(), hash_hex)
    except (ValueError, AttributeError):
        return False


def new_session_token() -> str:
    return secrets.token_urlsafe(32)


def hash_token(token: str) -> str:
    return hashlib.sha256(token.encode()).hexdigest()
