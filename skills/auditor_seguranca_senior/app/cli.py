#!/usr/bin/env python3
"""CLI da CYBER HUNTER — SENIOR EDITION (somente biblioteca padrão).

Exemplos:
  python3 app/cli.py serve --port 8766
  python3 app/cli.py lab --port 8765
  python3 app/cli.py passive example.com
  python3 app/cli.py active http://127.0.0.1:8765
  python3 app/cli.py authorize cliente.com.br --scope "..." --responsible "..." \
      --limits "..." --valid-until 2027-01-31
  python3 app/cli.py report 1 --format pdf --out relatorio.pdf
"""
import argparse
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "lab"))

from seu-auditor import db, report, scanner, server  # noqa: E402

DEFAULT_DB = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "seu-auditor.db")


def main(argv=None):
    parser = argparse.ArgumentParser(prog="seu-auditor",
                                     description="CYBER HUNTER — SENIOR EDITION")
    parser.add_argument("--db", default=DEFAULT_DB, help="caminho do banco SQLite")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("serve", help="sobe o dashboard (primeiro acesso cria o admin)")
    p.add_argument("--host", default="127.0.0.1")
    p.add_argument("--port", type=int, default=8766)

    p = sub.add_parser("lab", help="sobe o laboratório vulnerável (só localhost)")
    p.add_argument("--port", type=int, default=8765)

    p = sub.add_parser("passive", help="investigação passiva (módulo A)")
    p.add_argument("target")

    p = sub.add_parser("active", help="auditoria ativa (B/C/D) — exige autorização ou lab local")
    p.add_argument("target")

    p = sub.add_parser("authorize", help="registra autorização de auditoria ativa")
    p.add_argument("domain")
    p.add_argument("--scope", required=True)
    p.add_argument("--responsible", required=True)
    p.add_argument("--limits", required=True)
    p.add_argument("--valid-until", required=True, help="AAAA-MM-DD")

    p = sub.add_parser("report", help="exporta relatório de uma auditoria")
    p.add_argument("audit_id", type=int)
    p.add_argument("--format", choices=("pdf", "json"), default="pdf")
    p.add_argument("--out", required=True)

    p = sub.add_parser("audits", help="lista auditorias")
    args = parser.parse_args(argv)
    conn = db.connect(args.db)

    if args.cmd == "serve":
        server.serve(args.db, args.host, args.port)
    elif args.cmd == "lab":
        import vulnerable_app
        print(f"Lab vulneravel (ficticio) em http://127.0.0.1:{args.port} — somente localhost")
        vulnerable_app.make_server(args.port).serve_forever()
    elif args.cmd == "passive":
        audit_id, result, summary = server.run_passive(conn, args.target, "cli")
        print(summary)
        print(json.dumps(result, ensure_ascii=False, indent=2))
        print(f"Auditoria #{audit_id} registrada.")
    elif args.cmd == "active":
        try:
            audit_id, result, summary = server.run_active(conn, args.target, "cli")
        except scanner.AuthorizationBlocked as exc:
            print(str(exc), file=sys.stderr)
            return 2
        print(summary)
        for f in result["findings"]:
            print(f"[{f['severity']}] ({f['module']}) {f['title']} — CVSS {f['cvss_score']}")
        print(f"Auditoria #{audit_id} registrada.")
    elif args.cmd == "authorize":
        aid = db.create_authorization(conn, args.domain, args.scope, args.responsible,
                                      args.limits, args.valid_until, "cli")
        print(f"Autorização #{aid} registrada para {args.domain} até {args.valid_until}.")
    elif args.cmd == "report":
        if args.format == "pdf":
            data = report.report_pdf(conn, args.audit_id)
            with open(args.out, "wb") as fh:
                fh.write(data)
        else:
            with open(args.out, "w", encoding="utf-8") as fh:
                json.dump(report.audit_report_data(conn, args.audit_id), fh,
                          ensure_ascii=False, indent=2)
        print(f"Relatório salvo em {args.out}")
    elif args.cmd == "audits":
        for row in db.rows(conn, "SELECT id,target,mode,status,summary,created_at "
                                 "FROM audits ORDER BY id DESC"):
            print(f"#{row['id']} [{row['mode']}/{row['status']}] {row['target']} — {row['summary']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
