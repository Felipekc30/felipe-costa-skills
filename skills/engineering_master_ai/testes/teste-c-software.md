# TESTE C — Software: auditoria real (executado na criação da skill)

**Alvo:** site do Sua Agência Web, arquivos em `~/workspace/<seu-projeto>/` (leitura apenas; nenhuma alteração em produção).
**Método:** inventário de arquivos/tamanhos, checagens automatizadas de viewport/lang/title/description/Open Graph/aria, busca por `console.log`/TODO/debugger, URLs `http://`, imagens sem `alt` e padrões de chave no frontend. Módulos: Security Auditor + Quality Assurance, consolidados pelo Chief Engineer.

## Evidência coletada
- Páginas: index 60 KB, pedidos-admin 83 KB (1.525 linhas), site 52 KB, previa 49 KB + previa.js 94 KB (1.338 linhas, 59 funções), pedido 30 KB, acompanhar 13 KB, pagamento 5 KB, offline 1 KB.
- Todas as páginas com `viewport`, `lang="pt-BR"` e `<title>` próprio — exceto `site.html` com título genérico "Site do negócio".
- `description` ausente em pagamento.html, pedidos-admin.html e offline.html; Open Graph só em site.html (7 tags) — index/previa sem OG.
- Nenhum `console.log`/`debugger`/TODO real (só a palavra "TODOS" em comentários); nenhum `http://` inseguro; imagens do index todas com `alt`.
- Frontend contém apenas chave **publishable** do Supabase (esperado e seguro atrás de RLS); **nenhum `service_role`** no frontend.

## Achados
1. **Médio — peso/manutenção:** páginas monolíticas grandes (admin 83 KB, previa.js 94 KB) aumentam tempo de abertura em celular fraco e risco de regressão ao editar. Correção proposta: extrair JS/CSS compartilhado e carregar sob demanda por aba do painel; validar medindo abertura antes/depois em rede estrangulada.
2. **Baixo — compartilhamento:** index e previa sem Open Graph; link compartilhado no WhatsApp pode sair sem imagem/título ricos. Correção: adicionar og:title/description/image nas páginas públicas; validar colando o link num chat de teste.
3. **Baixo — título genérico:** `site.html` com "Site do negócio" prejudica aba/busca do site gerado do cliente. Correção: título dinâmico com nome do negócio; validar gerando um site de teste.
4. **Baixo — description ausente** em pagamento/admin/offline: impacto pequeno (páginas utilitárias), completar por consistência.

## Pontos fortes verificados
Sem segredo no frontend, sem HTTP inseguro, sem debug esquecido, acessibilidade básica presente (lang, alt, aria no index/previa), títulos próprios nas páginas principais.

## Validação
Correções **propostas, não aplicadas** (produção só muda com autorização do dono). Cada correção tem validação definida acima; nível alcançado: auditoria completa com evidência — **Nível 4 Validação do diagnóstico**, correções aguardando autorização.

## Não verificado
Backend/Edge Functions, RLS no banco ao vivo, desempenho real em aparelho e fluxo de pagamento — fora do escopo desta leitura de arquivos; exigiriam acesso e testes próprios.
