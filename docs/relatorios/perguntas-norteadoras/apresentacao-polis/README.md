# Apresentação "HRAI-GO no Polis"

Página da apresentação do HRAI-GO: Human-centred Regulatory AI, Governance Observatory para a disciplina de Ética em Inteligência Artificial (CIn-UFPE, 17/12/2026). Mostra as 31 perguntas que o Polis gerou sobre as três perguntas norteadoras (27 na lente especulativa) e a sala do conselho GOV-BR-001 com o replay dos eventos reais da execução completa de 14/12/2026 (R1 a R7). Entre as rodadas, feixes em leque mostram o motor recolhendo as respostas e enviando o contexto da rodada seguinte.

## Como abrir

Abra `index.html` direto no navegador. Tudo é local: `vendor/three.min.js` (r128), `vendor/motion.js` e as fontes em `fonts/`. Não há CDN nem chamada de rede.

Para a turma participar pelo celular, siga `ao-vivo/README.md`: o servidor acrescenta três slides (37 no total). Aberta como arquivo, a apresentação não muda.

## Arquivos

| Arquivo | Conteúdo |
|---|---|
| `index.html` | Página, com 34 seções em rolagem vertical (4 criadas por `app.js`) |
| `app.js` | Interação, gráficos e sala 3D do conselho |
| `data.js` | Perguntas e tensões do Polis (snapshot público do contexto, v 1136ca4e, 14/12/2026) e dados do mundo fictício |
| `council.js` | Resultado consolidado e eventos da execução `20261214T174641Z-curador-det` (fonte: `../conselho-GOV-BR-001/`); gerado por `scripts/build_apresentacao_conselho.py`, não edite à mão. Inclui as 129 chamadas do registro HTTP (horário, provedor, assento, tokens e custo; nunca cabeçalhos nem textos enviados) e as contagens de indivíduos de `ontologies/scse/conselho/GOV-BR-001.ttl` |
| `ao-vivo/` | Sala ao vivo: telão, celular e moderação (servidor em `scripts/ao_vivo/servidor.py`) |
| `vendor/qrcode.js` | qrcode-generator 2.0.4, Kazuhiko Arase, licença MIT |

## Limites

- As perguntas do Polis são geradas por modelo e ninguém as avaliou ainda. São hipóteses, não evidência.
- O conselho rodou uma réplica só, e o crítico achou 108 de 152 afirmações além do que as fontes sustentam. Ver `../conselho-GOV-BR-001/README.md`.
- Conferida em 14/12/2026 no Google Chrome, aberta de `file://` com a rede desligada, em 1440×810, 390×844 e com movimento reduzido. Não foi testada no projetor da sala nem em Safari ou Firefox.
