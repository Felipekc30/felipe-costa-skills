# TESTE B — Jogo multiplayer 3D (executado na criação da skill)

**Ideia recebida:** jogo multiplayer 3D web de corrida de canoas em rio amazônico, até 8 jogadores por sala, rodando no celular pelo link, sem instalar.

**Equipe acionada:** Chief Engineer, Game Engineer, Project Architect, Security Auditor, Quality Assurance, Financial Engineer (monetização).

## Arquitetura produzida
- **Cliente:** Three.js/WebGL, mapas e assets sob demanda, modo leve automático, orçamento de download inicial < 1,5 MB, 30fps mínimos em celular fraco.
- **Servidor:** salas autoritativas leves (Node + WebSocket) validando posição/tempo de chegada; cliente prevê movimento e reconcilia. Presença/chat podem usar realtime gerenciado; corrida valendo ranking, não.
- **Dados:** contas, ranking e economia em Postgres com RLS; pontuação só via função no servidor com limites anti-farm; moeda paga separada da gratuita.
- **Anti-trapaça proporcional:** validação de velocidade/posição no servidor, tempo de volta plausível, limite diário de recompensa.

## Sistemas e funcionalidades
Lobby e sala por código; contagem regressiva sincronizada; física simples de canoa (aceleração, curva, correnteza, obstáculo); argolas/atalhos; minimapa; chat rápido; missões diárias; progressão por nível; loja de skins (cosmético) e gemas com pagamento provado por webhook; anúncio premiado opcional com limite diário. Ética: sem promessa de ganho, ponto não é token.

## Etapas (cada uma jogável e aprovada antes da próxima)
1. Protótipo solo: rio, canoa, tempo de volta. 2. Sala multiplayer 2 jogadores provada em 2 celulares reais. 3. Até 8 jogadores + ranking no servidor. 4. Missões/economia. 5. Loja e monetização provadas com compra real pequena. 6. Otimização e lançamento orgânico com métricas de retenção.

## Testes técnicos planejados
Desempenho (FPS/entrada em celular fraco e rede instável), sincronização (latência, queda e reconexão no meio da corrida), economia (saldo nunca duplica/negativa), permissão (jogador comum não escreve ranking), regressão por fase com backup antes.

**Validação do teste:** arquitetura, sistemas, funcionalidades, etapas e testes produzidos — nível **1 Conceito + 2 Arquitetura**. Nada declarado jogável: a prova começa no protótipo solo da etapa 1. Custo de servidor autoritativo é decisão do dono antes da etapa 2.
