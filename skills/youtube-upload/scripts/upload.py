#!/usr/bin/env python3
import argparse
import re
import sys
from pathlib import Path
from google.auth.exceptions import RefreshError
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload

BASE = Path.home() / ".youtube-upload"
SCOPES = ["https://www.googleapis.com/auth/youtube.upload"]

def login(canal):
    if not re.fullmatch(r"[a-z0-9][a-z0-9_-]*", canal):
        sys.exit("Nome de canal invalido: use letras minusculas, numeros, - ou _ (ex.: ncat, word-universy, tubegenfc).")
    BASE.mkdir(parents=True, exist_ok=True)
    BASE.chmod(0o700)
    secret = BASE / "client_secret.json"
    if not secret.is_file():
        sys.exit("Falta ~/.youtube-upload/client_secret.json (credencial OAuth 'App para computador' do projeto Google). Nada foi enviado.")
    token = BASE / f"token-{canal}.json"
    cred = Credentials.from_authorized_user_file(str(token), SCOPES) if token.exists() else None
    if cred and cred.expired and cred.refresh_token:
        try:
            cred.refresh(Request())
        except RefreshError:
            cred = None
    if not cred or not cred.valid:
        flow = InstalledAppFlow.from_client_secrets_file(str(BASE / "client_secret.json"), SCOPES)
        cred = flow.run_local_server(port=0, prompt="consent")
    token.write_text(cred.to_json())
    token.chmod(0o600)
    return build("youtube", "v3", credentials=cred)

def main():
    p = argparse.ArgumentParser()
    p.add_argument("video", nargs="?")
    p.add_argument("--verificar", action="store_true", help="so confere a configuracao, nao envia nada")
    p.add_argument("--canal", default="principal")
    p.add_argument("--titulo")
    p.add_argument("--descricao", default="")
    p.add_argument("--tags", default="")
    p.add_argument("--privacidade", choices=["private", "unlisted", "public"], default="private")
    p.add_argument("--agendar")
    p.add_argument("--miniatura")
    p.add_argument("--infantil", action="store_true")
    p.add_argument("--sintetico", action="store_true")
    a = p.parse_args()
    if a.verificar:
        BASE.mkdir(parents=True, exist_ok=True)
        secret = BASE / "client_secret.json"
        tokens = sorted(t.name for t in BASE.glob("token-*.json"))
        print(f"client_secret.json: {'presente' if secret.is_file() else 'FALTANDO'}")
        print(f"canais autorizados: {', '.join(tokens) if tokens else 'nenhum ainda'}")
        return
    if not a.video or not a.titulo:
        p.error("informe o video e --titulo (ou use --verificar)")
    for f in [a.video, a.miniatura]:
        if f and not Path(f).is_file():
            p.error(f"arquivo não encontrado: {f}")
    status = {"privacyStatus": a.privacidade, "selfDeclaredMadeForKids": a.infantil,
              "containsSyntheticMedia": a.sintetico}
    if a.agendar:
        status.update(privacyStatus="private", publishAt=a.agendar)
    body = {"snippet": {"title": a.titulo, "description": a.descricao, "categoryId": "22",
                        "tags": [t.strip() for t in a.tags.split(",") if t.strip()]},
            "status": status}
    yt = login(a.canal)
    req = yt.videos().insert(part="snippet,status", body=body,
                             media_body=MediaFileUpload(a.video, chunksize=8 * 1024 * 1024, resumable=True))
    resp = None
    while resp is None:
        _, resp = req.next_chunk(num_retries=5)
    print(f"Enviado: https://youtu.be/{resp['id']} ({resp['status']['privacyStatus']})")
    if a.miniatura:
        yt.thumbnails().set(videoId=resp["id"], media_body=a.miniatura).execute()
        print("Miniatura aplicada")

if __name__ == "__main__":
    main()
