---
name: cloudflare_d1_memoria
title: "Cloudflare D1 Memória — banco e memória compartilhada dos agentes"
description: "Banco D1 'agentes' do usuário na Cloudflare como memória compartilhada dos agentes: tabelas agentes (nome, funcao) e memoria (agente, chave, valor), leitura/escrita via API do conector seu-conector-cloudflare ou pelas rotas do Worker agentes-exemplo. Provado em 2026-12-26: criação do banco, tabelas e 12 agentes inseridos e conferidos por SELECT, tudo HTTP 200. Free: 5 GB no total, até 10 bancos de 500 MB, 5 milhões de linhas lidas e 100 mil gravadas por dia. Não substitui o Supabase dos projetos principais; é a memória leve dos agentes."
category: "Work and knowledge"
include_in_prompt: true
---

# Cloudflare D1 Memória

## Banco

- Nome: `agentes`. Id: <uuid>.
- Tabelas: `agentes(id, nome UNIQUE, funcao, criado_em)` e
  `memoria(id, agente, chave, valor, atualizado_em,
  UNIQUE(agente, chave))`.

## Acesso

- Via API (helper do conector):
  `POST /accounts/{id}/d1/database/{dbid}/query` com {sql, params}.
- Via Worker: `GET /memoria?agente=NOME` lê;
  `POST /memoria` com header `x-chave` grava.

## Regras

- Memória de agente é fato curto e reutilizável (estado, última
  checagem, decisão), não transcrição nem segredo.
- Nunca gravar senha, token ou chave na memória do D1.
- Escrita sempre com upsert por (agente, chave) para não duplicar.
- Antes de afirmar que gravou, ler de volta com SELECT/GET.

## Available connectors

- [Cloudflare](~/workspace/<seu-projeto>/)
