"""Banco de dados SQLite da plataforma CYBER HUNTER."""
import hashlib
import json
import os
import sqlite3
from datetime import datetime, timedelta, timezone

from . import auth

SCHEMA = """
CREATE TABLE IF NOT EXISTS users(
  id INTEGER PRIMARY KEY, username TEXT UNIQUE NOT NULL, password_hash TEXT NOT NULL,
  role TEXT NOT NULL CHECK(role IN ('admin','auditor','visualizador')),
  created_at TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS sessions(
  id INTEGER PRIMARY KEY, user_id INTEGER NOT NULL REFERENCES users(id),
  token_hash TEXT UNIQUE NOT NULL, expires_at TEXT NOT NULL, created_at TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS authorizations(
  id INTEGER PRIMARY KEY, domain TEXT NOT NULL, scope TEXT NOT NULL,
  responsible TEXT NOT NULL, limits TEXT NOT NULL, valid_until TEXT NOT NULL,
  created_by TEXT, created_at TEXT NOT NULL, active INTEGER NOT NULL DEFAULT 1);
CREATE TABLE IF NOT EXISTS domains(
  id INTEGER PRIMARY KEY, domain TEXT UNIQUE NOT NULL, first_seen TEXT NOT NULL,
  last_seen TEXT NOT NULL, notes TEXT DEFAULT '');
CREATE TABLE IF NOT EXISTS audits(
  id INTEGER PRIMARY KEY, target TEXT NOT NULL, mode TEXT NOT NULL
  CHECK(mode IN ('passivo','autorizado')), modules TEXT NOT NULL,
  status TEXT NOT NULL, summary TEXT DEFAULT '', result_json TEXT DEFAULT '{}',
  created_by TEXT, created_at TEXT NOT NULL, finished_at TEXT);
CREATE TABLE IF NOT EXISTS findings(
  id INTEGER PRIMARY KEY, audit_id INTEGER REFERENCES audits(id), module TEXT NOT NULL,
  title TEXT NOT NULL, severity TEXT NOT NULL, cvss_vector TEXT, cvss_score REAL,
  location TEXT DEFAULT '', description TEXT DEFAULT '', evidence TEXT DEFAULT '',
  recommendation TEXT DEFAULT '', created_at TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS cases(
  id INTEGER PRIMARY KEY, title TEXT NOT NULL, status TEXT NOT NULL DEFAULT 'aberto',
  summary TEXT DEFAULT '', created_by TEXT, created_at TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS complaints(
  id INTEGER PRIMARY KEY, case_id INTEGER REFERENCES cases(id), source TEXT NOT NULL,
  reference TEXT DEFAULT '', description TEXT NOT NULL,
  kind TEXT NOT NULL CHECK(kind IN ('fato','suspeita')), created_at TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS suspicious_domains(
  id INTEGER PRIMARY KEY, case_id INTEGER REFERENCES cases(id), domain TEXT NOT NULL,
  indicators TEXT DEFAULT '[]', fraud_score INTEGER DEFAULT 0, created_at TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS evidence(
  id INTEGER PRIMARY KEY, audit_id INTEGER, case_id INTEGER, title TEXT NOT NULL,
  origin TEXT NOT NULL, sha256 TEXT NOT NULL, size INTEGER NOT NULL,
  content_text TEXT DEFAULT '', collected_at TEXT NOT NULL, collected_by TEXT);
CREATE TABLE IF NOT EXISTS evidence_history(
  id INTEGER PRIMARY KEY, evidence_id INTEGER NOT NULL REFERENCES evidence(id),
  action TEXT NOT NULL, detail TEXT DEFAULT '', actor TEXT, created_at TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS audit_log(
  id INTEGER PRIMARY KEY, actor TEXT, action TEXT NOT NULL, detail TEXT DEFAULT '',
  created_at TEXT NOT NULL);
"""


def now_iso() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def connect(path: str) -> sqlite3.Connection:
    if path != ":memory:":
        os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    conn = sqlite3.connect(path, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys=ON")
    conn.executescript(SCHEMA)
    conn.commit()
    return conn


def log(conn, actor, action, detail=""):
    conn.execute("INSERT INTO audit_log(actor,action,detail,created_at) VALUES(?,?,?,?)",
                 (actor, action, str(detail)[:2000], now_iso()))
    conn.commit()


# ---------- usuários / sessões ----------
def user_count(conn) -> int:
    return conn.execute("SELECT COUNT(*) c FROM users").fetchone()["c"]


def create_user(conn, username, password, role):
    if role not in auth.ROLES:
        raise ValueError("papel inválido")
    cur = conn.execute(
        "INSERT INTO users(username,password_hash,role,created_at) VALUES(?,?,?,?)",
        (username.strip(), auth.hash_password(password), role, now_iso()))
    conn.commit()
    return cur.lastrowid


def authenticate(conn, username, password):
    row = conn.execute("SELECT * FROM users WHERE username=?", (username.strip(),)).fetchone()
    if not row or not auth.verify_password(password, row["password_hash"]):
        log(conn, username, "login_falhou")
        return None
    token = auth.new_session_token()
    expires = (datetime.now(timezone.utc) + timedelta(hours=12)).isoformat(timespec="seconds")
    conn.execute("INSERT INTO sessions(user_id,token_hash,expires_at,created_at) VALUES(?,?,?,?)",
                 (row["id"], auth.hash_token(token), expires, now_iso()))
    conn.commit()
    log(conn, username, "login_ok")
    return {"token": token, "user": {"id": row["id"], "username": row["username"], "role": row["role"]}}


def user_for_token(conn, token):
    if not token:
        return None
    row = conn.execute(
        "SELECT u.id,u.username,u.role,s.expires_at FROM sessions s JOIN users u ON u.id=s.user_id "
        "WHERE s.token_hash=?", (auth.hash_token(token),)).fetchone()
    if not row or row["expires_at"] < now_iso():
        return None
    return {"id": row["id"], "username": row["username"], "role": row["role"]}


def destroy_session(conn, token):
    conn.execute("DELETE FROM sessions WHERE token_hash=?", (auth.hash_token(token or ""),))
    conn.commit()


# ---------- autorizações ----------
def create_authorization(conn, domain, scope, responsible, limits, valid_until, created_by):
    cur = conn.execute(
        "INSERT INTO authorizations(domain,scope,responsible,limits,valid_until,created_by,created_at) "
        "VALUES(?,?,?,?,?,?,?)",
        (domain.strip().lower(), scope, responsible, limits, valid_until, created_by, now_iso()))
    conn.commit()
    log(conn, created_by, "autorizacao_criada", domain)
    return cur.lastrowid


def find_authorization(conn, host: str):
    host = (host or "").strip().lower()
    today = datetime.now(timezone.utc).date().isoformat()
    rows = conn.execute(
        "SELECT * FROM authorizations WHERE active=1 AND valid_until>=?", (today,)).fetchall()
    for row in rows:
        domain = row["domain"].strip().lower().lstrip("*.")
        if host == domain or host.endswith("." + domain):
            return dict(row)
    return None


# ---------- auditorias / achados ----------
def touch_domain(conn, domain):
    conn.execute(
        "INSERT INTO domains(domain,first_seen,last_seen) VALUES(?,?,?) "
        "ON CONFLICT(domain) DO UPDATE SET last_seen=excluded.last_seen",
        (domain, now_iso(), now_iso()))
    conn.commit()


def create_audit(conn, target, mode, modules, created_by):
    cur = conn.execute(
        "INSERT INTO audits(target,mode,modules,status,created_by,created_at) VALUES(?,?,?, 'executando',?,?)",
        (target, mode, ",".join(modules), created_by, now_iso()))
    conn.commit()
    return cur.lastrowid


def finish_audit(conn, audit_id, status, summary, result):
    conn.execute("UPDATE audits SET status=?,summary=?,result_json=?,finished_at=? WHERE id=?",
                 (status, summary, json.dumps(result, ensure_ascii=False), now_iso(), audit_id))
    conn.commit()


def add_finding(conn, audit_id, finding: dict):
    cur = conn.execute(
        "INSERT INTO findings(audit_id,module,title,severity,cvss_vector,cvss_score,location,"
        "description,evidence,recommendation,created_at) VALUES(?,?,?,?,?,?,?,?,?,?,?)",
        (audit_id, finding["module"], finding["title"], finding["severity"],
         finding.get("cvss_vector"), finding.get("cvss_score"), finding.get("location", ""),
         finding.get("description", ""), finding.get("evidence", "")[:2000],
         finding.get("recommendation", ""), now_iso()))
    conn.commit()
    return cur.lastrowid


# ---------- evidências (forense) ----------
def add_evidence(conn, title, origin, content: bytes, collected_by,
                 audit_id=None, case_id=None, content_text=""):
    digest = hashlib.sha256(content).hexdigest()
    cur = conn.execute(
        "INSERT INTO evidence(audit_id,case_id,title,origin,sha256,size,content_text,collected_at,collected_by) "
        "VALUES(?,?,?,?,?,?,?,?,?)",
        (audit_id, case_id, title, origin, digest, len(content), content_text[:20000],
         now_iso(), collected_by))
    ev_id = cur.lastrowid
    conn.execute("INSERT INTO evidence_history(evidence_id,action,detail,actor,created_at) VALUES(?,?,?,?,?)",
                 (ev_id, "coleta", f"origem={origin} sha256={digest}", collected_by, now_iso()))
    conn.commit()
    log(conn, collected_by, "evidencia_registrada", f"#{ev_id} {title}")
    return ev_id


def rows(conn, sql, params=()):
    return [dict(r) for r in conn.execute(sql, params).fetchall()]
