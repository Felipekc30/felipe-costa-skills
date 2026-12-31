# Instalação

Requisito único: **Python 3.12** (biblioteca padrão apenas — nada para instalar).

```bash
cd ~/workspace/<seu-projeto>/

# 1) Conferir os testes
python3 -m unittest discover -s tests -v

# 2) Subir a plataforma (dashboard)
python3 app/cli.py serve --port 8766
# Abra http://127.0.0.1:8766 e crie o administrador na tela de setup
# (não existe senha padrão; guarde a senha que você criar).

# 3) (Opcional, em outro terminal) laboratório vulnerável local
python3 app/cli.py lab --port 8765
```

- Banco SQLite criado automaticamente em `seu-auditor.db` na raiz da skill
  (troque com `--db caminho`). Apagar o arquivo zera a plataforma e reabre o setup.
- Portas padrão: dashboard 8766, laboratório 8765 — ambas só em 127.0.0.1.
- Para encerrar: Ctrl+C no terminal de cada servidor.
