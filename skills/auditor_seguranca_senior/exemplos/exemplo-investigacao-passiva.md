# Exemplo real — investigação passiva (Módulo A)

Execução real em 2026-12-21 contra o domínio público neutro **example.com**,
pela API da plataforma (`POST /api/scans/passive`), somente informação pública.

Resultado retornado:

```
Intel passivo de example.com: HTTP 200, tecnologias: Cloudflare,
cabeçalhos de segurança ausentes: 6.
```

- HTTP da página inicial: 200; fingerprint: Cloudflare.
- Cabeçalhos de segurança ausentes: os 6 acompanhados (observação passiva,
  virou 1 achado Médio no relatório).
- Limites observados neste ambiente de execução: a consulta DNS via UDP/53
  não retornou registros e a conexão TLS direta falhou
  (`WRONG_VERSION_NUMBER`), porque a rede deste ambiente passa por proxy —
  a plataforma registrou os erros em vez de inventar dados. Em rede comum,
  DNS e TLS respondem diretamente.
- Relatório gerado pela plataforma:
  `relatorios/relatorio-passivo-example-com.pdf` (+ `.json`).

Comando equivalente na CLI:

```bash
python3 app/cli.py passive example.com
```
