# Apresentação "HRAI-GO no Polis"

Página da apresentação do HRAI-GO: Human-centred Regulatory AI, Governance Observatory para a disciplina de Ética em Inteligência Artificial (CIn-UFPE, 17/12/2026). Mostra as 31 perguntas que o Polis gerou sobre as três perguntas norteadoras (27 na lente especulativa) e a sala do conselho GOV-BR-001 com o replay dos 394 eventos reais da execução de 14/12/2026.

## Como abrir

Abra `index.html` direto no navegador. Tudo é local: `vendor/three.min.js` (r128), `vendor/motion.js` e as fontes em `fonts/`. Não há CDN nem chamada de rede.

## Arquivos

| Arquivo | Conteúdo |
|---|---|
| `index.html` | Página, com 29 seções em rolagem vertical |
| `app.js` | Interação, gráficos e sala 3D do conselho |
| `data.js` | Perguntas e tensões do Polis (snapshot público do contexto, v 1136ca4e, 14/12/2026) e dados do mundo fictício |
| `council.js` | Resultado consolidado e eventos da execução `20261214T152031Z` (fonte: `../conselho-GOV-BR-001/`) |

## Limites

- As perguntas do Polis são geradas por modelo e ninguém as avaliou ainda. São hipóteses, não evidência.
- O conselho é um piloto: 45 turnos falharam por falta de crédito no provedor e as rodadas R3 a R7 ficaram incompletas. Ver `../conselho-GOV-BR-001/README.md`.
- A página não foi conferida em navegador real, só por verificação de sintaxe e um teste com DOM simulado.
