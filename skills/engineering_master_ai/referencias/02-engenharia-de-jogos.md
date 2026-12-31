# B — Engenharia de Jogos

## Fundamentos
- Jogo é loop: entrada → simulação → renderização → feedback, em orçamento de frame (60fps = 16,6ms; celular fraco manda no orçamento).
- Diversão primeiro em protótipo jogável; sistema bonito sem loop divertido é custo.
- Cliente mostra, servidor decide o que vale dinheiro/ranking: economia e pontuação nunca confiadas ao cliente.

## Engines e escolha
- **Three.js/WebGL**: jogo web instantâneo, sem instalar, link compartilhável — ideal para captação orgânica; cuidado com peso de download e WebGL ausente.
- **Godot**: 2D/3D leve, gratuito, exporta PC/celular/web; bom para equipe pequena.
- **Unity**: ecossistema enorme, celular forte; custo/licença e peso maiores.
- **Unreal**: visual AAA, PC/console; pesado para celular fraco e web.
- Escolher pela plataforma do jogador e pelo aparelho real dele, não pela engine da moda.

## Sistemas de gameplay
- Personagem: movimento, câmera, colisão, animação (estados: parado/andar/correr/pular/ação), feedback sonoro/visual.
- IA de NPC: máquina de estados/rotina, percepção simples, diálogo por contexto; simulação declarada, nunca "consciência" vendida.
- Missões: objetivo, progresso, recompensa declarada, anti-farm (limite diário, validação no servidor).
- Mundo: mapas sob demanda (streaming/chunk), LOD, objetos reutilizados (pooling), luz barata para celular.
- Física: só onde diverte; colisão simples (AABB/cápsula) antes de física completa.

## Multiplayer
- Presença/broadcast (ex.: Supabase Realtime) serve para social leve; não é autoritativo.
- Autoritativo: servidor valida movimento/pontuação/economia; cliente prevê e reconcilia. Custo de hospedagem e latência entram no plano antes de prometer.
- Anti-trapaça proporcional ao prêmio: sem prêmio real, validação leve; com dinheiro/ranking, servidor manda.
- Testar com 2 aparelhos reais e rede ruim antes de anunciar "multiplayer".

## Economia virtual e monetização
- Moedas: fonte (ganha) × ralo (gasta) balanceados; moeda paga separada da gratuita; preço ancorado e testado.
- Loja: pagamento real só com webhook provado e crédito idempotente; nunca creditar por retorno do navegador.
- Anúncio premiado/offerwall: recompensa declarada, limite diário, rede aprovada; ponto não é token nem promessa de ganho.
- Ética: sem dark pattern, sem gasto de criança induzido, sem promessa financeira.

## Otimização PC/celular
- Orçamento: download inicial mínimo, assets comprimidos, texturas dimensionadas, draw calls contados.
- Loader resiliente: poucos downloads simultâneos, retomada, sem timeout total que mata rede fraca; modo leve automático em aparelho fraco.
- Medir FPS e tempo de entrada no aparelho real mais fraco disponível.

## Testes
- Jogabilidade (loop entende em 30s?), desempenho (FPS/entrada), estabilidade (sessão longa), rede (queda/reconexão), economia (saldo nunca negativo/duplicado), regressão por fase com backup antes.

## Checklist de fase de jogo
- [ ] Backup antes; fase testada separada; captura/vídeo de prova
- [ ] Roda no celular fraco e na rede instável
- [ ] Economia/pagamento intocados em melhoria visual
- [ ] Recompensa e limites declarados; sem promessa de ganho
- [ ] Aprovação do dono antes de avançar de fase
