# Conselho sintético do HRAI-GO — GOV-BR-001, execução completa de 14/12/2026

Consolidação da execução `20261214T174641Z-curador-det` (run `GOV-BR-001-curador-det-r1-978f4bdd`) do HRAI-GO: Human-centred Regulatory AI, Governance Observatory. É a primeira execução do cenário que percorre R1 a R7 sem perder turno. Saída bruta em `execucao-20261214T174641Z-curador-det/`.

O **piloto** do mesmo dia (`execucao-20261214T152031Z/`, só R1 e R2 completas) fica guardado como piloto e não é o resultado.

> Simulação deliberativa sintética sobre um Brasil fictício. Os assentos são perspectivas geradas por modelos de linguagem; não representam pessoas, órgãos ou grupos reais. Números fictícios do pacote (140 fiscais de IA, 37 sistemas federais, 85% de computação em nuvem estrangeira) são inventados. Nada aqui é parecer jurídico, consulta pública ou previsão.

## 1. A execução

| Item | Valor |
|---|---|
| Assentos | 20, em 8 estratos, 5 por provedor (Anthropic, OpenAI, Google, xAI), 8 modelos |
| Réplicas | 1 |
| Duração | 17:46 a 18:19 UTC, cerca de 33 minutos |
| Custo registrado | US$ 11,89 (teto: US$ 12, checado só entre rodadas) |
| Término | `status: completed`, `stopReason: null`, última rodada R7 |
| Turnos sem resposta | 0 de 111 |
| Curadoria | determinística (agrupamento em código), 5 contextos curados, R3 a R7; o hash de cada um está no registro de eventos, que é encadeado |
| Eventos | 587, cadeia de hashes íntegra |

| Rodada | Turnos | O que saiu |
|---|---|---|
| R1 Expectativas às cegas | 20 | temas esperados, sem ver o modelo |
| R2 Revisão do modelo | 20 | 77 teses: 41 de omissão, 17 de excesso, 19 de vantagem |
| R3 Exame cruzado | 20 | 38 contestações, 29 apoios |
| R4 Revisão por evidência | 10 (só quem foi contestado) | 12 teses revistas, nenhuma retirada |
| R5 Propostas de mudança | 20 | 75 emendas, 4 apoios, 1 contestação |
| R6 Estresse de contexto | 20 | 80 avaliações, 4 ramos por assento |
| R7 Minoria e auditoria | 1 (só quem tinha contestação aberta) | 1 opinião minoritária |

## 2. O que o conselho concluiu

28 propostas de mudança consolidadas (M001 a M028). Apoio é contagem interna de assentos sintéticos, nunca percentual de pessoas.

### 2.1 Omissão (QN3): o que falta

1. **Contestação multicanal diante da desigualdade regional (M001).** É a proposta mais apoiada: 6 assentos, 3 estratos, 3 provedores. Canal presencial, telefone e linguagem simples para sistemas públicos que decidem direitos sociais. Nenhum componente do modelo trata de desigualdade regional.
2. **Compras públicas de IA com saída de fornecedor (M002, 4 assentos; M009).** O modelo trata a IA no setor público só como fomento; faltam portabilidade, acesso a logs e responsabilidade do gestor.
3. **Financiamento depois de 2028 (M003, 3 assentos).** O PBIA é um envelope de ciclo, não uma regra que sobreviva ao fim do plano.
4. **Três temas sem nenhum componente**, iguais aos do piloto: energia e meio ambiente, desigualdade regional e participação social. Cinco temas só têm cobertura proposta ou inferida: classificação de risco, avaliação de impacto, responsabilização, trabalho, inovação e sandbox.

### 2.2 Excesso (QN2): o que está e não deveria, ou não assim

1. **Contar projeto de lei como cobertura vigente (M006, M021).** GM-05 e GM-10 são propostos; tratá-los como cobertura dá proteção de papel.
2. **Localização como garantia de soberania (M007).** Controle contratual, jurisdição, interoperabilidade e fornecedores de chips pesam mais que o lugar do servidor.
3. **Operar o alto risco amplo em saúde antes de haver capacidade (M020)** e **implantar IA pública antes do canal de contestação (M023).**

### 2.3 Vantagem (QN1): o que é brasileiro e deveria orientar o desenho

1. **gov.br como protocolo único da contestação, não como porta única (M005).** Era "canal único"; duas contestações lembraram quem não tem acesso digital, e o assento refez a proposta: qualquer via abre o mesmo protocolo rastreável.
2. **A matriz renovável, sozinha, deixou de ser vantagem.** Dois assentos (C0196-R4 e C0201-R4) aceitaram a contestação de que ela é replicável por países de perfil semelhante e depende de transmissão. Isso tensiona o item 3 da QN1 em `../relatorio-QN.md`. É argumento de modelo, não evidência; a decisão é do autor.

3. **O grafo deu 8 especificidades; o conselho deu mais peso a outras três, por verificar:** controle externo e cultura de contestação (CF-13, 17 das 77 teses da R2), infraestrutura pública digital (CF-01, 15) e desigualdade regional (CF-11, 14). O conselho escolheu entre os 14 traços do cenário, que são hipóteses; não os descobriu. Detalhe no RT-VIS-03, seção "Especificidades do grafo e do conselho sintético".

### 2.4 A deliberação mudou posições

38 das 39 contestações recaíram sobre 12 teses, e as 12 foram revistas. A mais contestada (8 vezes) foi a de supervisão automatizada ligada a gov.br, Pix e SUS. Por isso só resta **uma tensão aberta**: ciência aberta em camadas para modelos em português (C0205-R4) contra a falta de estimativa de capacidade, energia e custeio (C0244-R5). O autor da tese manteve a posição como minoria. Poucas tensões abertas não querem dizer consenso: o protocolo só dá uma rodada de resposta e os modelos tendem a ceder.

### 2.5 Estresse de contexto (R6)

Os 20 assentos avaliaram um achado em cada um dos 4 ramos. Na maioria, o achado continua válido com outra prioridade. Pelo menos três não passam inteiros: vincular à supervisão uma parcela do PBIA não resiste ao corte do plano (C0310-R6), e o arranjo de coordenação do MCTI e da IA Brasil não é tratado como estável numa mudança de governo (C0311-R6, C0323-R6). Quatro assentos declararam que não sabem avaliar. Essa leitura veio de busca por termos e leitura dos trechos, não de classificação completa das 80 avaliações.

## 3. Por que desconfiar

- **Fundamentação piorou um pouco.** O crítico revisou 152 afirmações: 107 extrapolam as fontes, 1 não tem apoio e 44 estão fundamentadas. São **108 de 152 (71%)** acima do que as fontes sustentam, contra 63 de 96 (66%) no piloto. Parte da diferença é composição: as emendas da R5 extrapolam mais (59 de 75) que as teses da R2 (41 de 65). A taxa de fundamentada por provedor do autor vai de 45% (xAI) a 14% (Google); Anthropic 23%, OpenAI 33%.
- **O crítico também é modelo** e ninguém conferiu os veredictos à mão.
- **Contestação concentrada.** 27 das 39 contestações miraram teses de assentos do Google.
- **Autoapoio.** 9 dos 33 apoios foram para o mesmo provedor: xAI 5 de 9, OpenAI 3 de 7, Anthropic 1 de 6, Google 0 de 9. Ao acaso, seria 1 em 4. As amostras são pequenas.
- **Uma réplica.** Comparada ao piloto por lente, mudança e alvo (`scse govern compare`), 20 das 28 propostas reaparecem, 8 somem e 8 são novas. É um sinal fraco de estabilidade: mesmos modelos, mesma semente e curadoria diferente.
- **O contexto curado trunca.** A partir da R3 os assentos leram trechos de até 280 caracteres, não os textos inteiros. O efeito disso nas contestações não foi medido.

## 4. Custo: a economia do curador se confirmou?

**Em valor absoluto, não.** A estimativa era US$ 9,4 (±35%, de 6,1 a 12,7). Saiu US$ 11,89: dentro da faixa, 27% acima do centro e praticamente igual aos US$ 12 estimados para rodar *sem* curador.

| Rodada | Chamadas | Entrada (tokens) | Saída (tokens) | US$ |
|---|---|---|---|---|
| R1 | 20 | 149.350 | 63.887 | 0,83 |
| R2 | 21 | 277.504 | 117.297 | 1,65 |
| R3 | 21 | 601.169 | 105.103 | 2,21 |
| R4 | 11 | 192.946 | 40.542 | 0,97 |
| R5 | 20 | 765.534 | 101.517 | 2,43 |
| R6 | 20 | 1.121.413 | 105.692 | 3,17 |
| R7 | 1 | 22.056 | 2.783 | 0,14 |
| Crítico | 15 | 105.150 | 62.365 | 0,51 |
| **Total** | **129** | **3.235.122** | **599.186** | **11,89** |

- **O curador encolhe a entrada.** O histórico que iria aos assentos tinha de 86 mil a 304 mil caracteres; o contexto curado ficou em 57% a 59% disso, e menos ainda na R4 e na R7, em que cada assento lê só os próprios grupos. Pelo preço médio de entrada de cada rodada, mandar o histórico inteiro custaria cerca de US$ 4,3 a mais (US$ 16,2 no total). É conta, não medição: nenhuma execução completa sem curador existe. Se estiver certa, o curador economizou 26%, e a estimativa de US$ 12 sem curador é que era baixa.
- **O curador não mexe na saída.** A saída custou US$ 5,28 (44% do total). Grok e Gemini respondem por US$ 4,08 disso: 77% do custo de saída e 34% da execução. 69% dos tokens de saída são raciocínio interno, não texto.
- **Onde cortar:** esforço de raciocínio de Grok e Gemini, e a R6, que é a rodada mais cara.

Reproduzir: `python3 scripts/scse_custo_por_rodada.py runs/GOV-BR-001/20261214T174641Z-curador-det` (precisa do rastro HTTP, que fica com o autor).

## 5. O que fazer a seguir

1. Decidir as propostas em `execucao-20261214T174641Z-curador-det/decisions.template.json`. O conselho só propõe.
2. Rodar a comparação com `--curator model`. Não foi feita: a execução consumiu o teto de US$ 12.
3. Rodar ao menos duas réplicas e uma execução sem curador, para medir estabilidade e economia.
4. Corrigir o ramo `pbia-funding-cut`: a hipótese fala em corte a partir de 2027, mas o patch altera só o financiamento pós-2028. Dois conselhos seguidos apontaram isso.

## 6. O que ficou de fora desta pasta

- `rep-01/http/openrouter-http.jsonl` (34 MB): rastro HTTP, fica com o autor.
- No `run-manifest.json` publicado, o caminho local de `configSource` foi trocado pelo caminho relativo. Nada mais foi alterado.
