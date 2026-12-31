# Manual de utilização

## Dashboard (http://127.0.0.1:8766)

1. **Primeiro acesso**: crie o administrador (setup). Depois, login normal.
2. **Painel**: contadores, vulnerabilidades por gravidade e os 2 ambientes.
3. **Investigar/auditar**:
   - *Inteligência passiva* (módulo A): informe domínio/URL pública de
     qualquer plataforma — DNS, TLS, tecnologias, cabeçalhos, robots/security.txt.
   - *Auditoria autorizada* (B/C/D): URL do lab local ou domínio com
     autorização vigente. Sem autorização, o servidor bloqueia (403) e registra.
4. **Domínios / Auditorias e relatórios / Vulnerabilidades**: histórico com
   exportação PDF e JSON por auditoria.
5. **Fraude** (módulo E): crie o caso, registre denúncias com fonte separando
   **fato comprovado** de **suspeita**, cadastre domínios suspeitos e marque
   indicadores para o score heurístico. Exporte o dossiê do caso (PDF/JSON).
6. **Evidências** (módulo F): registre coletas com SHA-256 e cadeia de custódia.
7. **Autorizações** (admin): domínio, escopo, responsável, limites e validade —
   pré-requisito de qualquer teste ativo fora do lab.
8. **Configurações**: usuários/papéis, calculadora CVSS 3.1 e registro de atividades.

## CLI

```bash
python3 app/cli.py passive example.com
python3 app/cli.py active http://127.0.0.1:8765
python3 app/cli.py authorize cliente.com.br --scope "app web, módulos B/C/D" \
  --responsible "Nome de quem autorizou" --limits "sem DoS, horário comercial" \
  --valid-until 2027-01-31
python3 app/cli.py audits
python3 app/cli.py report 1 --format pdf --out relatorio.pdf
python3 app/cli.py report 1 --format json --out relatorio.json
```

## Regras de uso

- Terceiro sem autorização = **só passivo** (A + E + F).
- Painel admin exposto: a plataforma registra a exposição; **notifique o
  responsável**. Nunca tente login com credencial alheia.
- Score de fraude é triagem, não prova. Fato exige fonte verificável.
- Denúncia de fraude: canais oficiais (Procon, Consumidor.gov.br, delegacia/
  Polícia Civil, Banco Central quando aplicável), anexando o dossiê com hashes.
