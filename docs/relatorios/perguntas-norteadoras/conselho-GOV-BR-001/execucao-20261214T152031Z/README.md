# PILOTO — conselho sintético do HRAI-GO, GOV-BR-001, 14/12/2026, 15:20 UTC

> **Este é o piloto.** Só R1 e R2 estão completas; 45 turnos caíram por crédito (HTTP 402). Não use os números daqui como resultado do conselho. O consolidado vigente é o da execução `20261214T174641Z-curador-det`, em `../README.md`.

Consolidação das perspectivas da execução `20261214T152031Z-stratified-weighted` (run `GOV-BR-001-stratified-weighted-r1-845915c0`). A saída bruta está nesta mesma pasta.

> Simulação deliberativa sintética sobre um Brasil fictício. Os assentos são perspectivas geradas por modelos de linguagem; não representam pessoas, órgãos ou grupos reais. Números marcados como fictícios no pacote de mundo (por exemplo, 140 fiscais de IA e 2 de 37 sistemas federais com canal de contestação humana) são inventados. Nada aqui é parecer jurídico, consulta pública ou previsão.

## 1. A execução

| Item | Valor |
|---|---|
| Pergunta | O que o modelo nacional de governança de IA deveria considerar e não considera (omissão), o que considera e não deveria (excesso) e que especificidades brasileiras deveriam orientar o desenho (vantagem) |
| Assentos | 20, em 8 estratos, 5 por provedor (Anthropic, OpenAI, Google, xAI), 8 modelos |
| Réplicas | 1 |
| Duração | 15:20 a 15:39 UTC, cerca de 18 minutos e meio |
| Custo registrado | US$ 6,07 (teto configurado: US$ 9) |
| Término | `stoppedReason: null` — o protocolo foi até a R7; o teto de custo não foi atingido |
| Eventos | 414, com cadeia de hashes íntegra (`ledgerIntact: true`) |

### O problema que mais pesa: 45 turnos perdidos por crédito, não por modelo

Todos os 45 turnos sem resposta foram erros HTTP 402 do OpenRouter: a conta não tinha crédito livre para as chamadas em paralelo (`in_flight_budget_exhausted`). Nenhum turno falhou por recusa ou JSON inválido.

| Rodada | Assentos que responderam | Assentos que só falharam |
|---|---|---|
| R1 Expectativas às cegas | 20 | 0 |
| R2 Revisão do modelo | 20 | 0 |
| R3 Exame cruzado | 14 | 6 |
| R4 Revisão por evidência | 1 | 4 |
| R5 Propostas de mudança | 5 | 15 |
| R6 Estresse de contexto | 3 | 17 |
| R7 Minoria e auditoria | 1 | 3 |

Consequências:

- R1 e R2 estão completas e são a base mais sólida desta consolidação.
- R3 está parcial; R4 a R7 são finas demais para sustentar conclusões sobre revisão, emendas, robustez a cenários ou dissenso.
- A coluna "JSON válido" do relatório do runtime trata o 402 como falha do provedor. Ela não mede a qualidade dos modelos nesta execução.

## 2. O que o conselho concluiu

Na R2, os 20 assentos produziram 78 teses: 44 de omissão, 15 de excesso e 19 de vantagem. O runtime consolidou 28 propostas de mudança (M001 a M028). Apoio abaixo é contagem interna de assentos sintéticos, nunca percentual de pessoas.

### 2.1 Omissão — o que falta no modelo

1. **Contestação humana acessível no serviço público (GM-20, IA Brasil).** É o eixo mais forte da execução: 14 teses tocam GM-20, e a proposta M001 é a única apoiada por assentos dos quatro provedores (5 assentos, 4 estratos). Pede comunicação compreensível, canal também fora do meio digital, responsável identificado e revisão humana nas decisões desfavoráveis. Variantes: M011 (canal presencial), M013 (contestação e explicação em linguagem simples em GM-10).
2. **Medir resultados, não só execução orçamentária (GM-16).** M002, 4 assentos (regulação, pesquisa, trabalho). Liga-se ao tema mais citado na lente de omissão, a continuidade do financiamento depois de 2028.
3. **Fiscalização escalonada com capacidade verificável (GM-02, GM-05).** M012 e M026 pedem triagem por risco e publicação da capacidade disponível, sem esperar o SIA do PL 2338. A tensão-semente T5 (auditoria × capacidade de fiscalizar) concentrou 26 achados.
4. **Lacunas que nenhum componente do modelo cobre.** Na R1, os assentos esperaram três temas sem nenhum componente correspondente: energia e meio ambiente (M010), desigualdade regional (M004 e M023, requalificação com prioridade regional) e participação social (M024, comitê de participação). Outros quatro temas estão cobertos só por componentes propostos ou inferidos: classificação de risco, avaliação de impacto, responsabilização e trabalho.

### 2.2 Excesso — o que o modelo considera e não deveria

1. **Expansão de computação condicionada, sem buscar autossuficiência (GM-17).** M003, 3 assentos de 3 provedores. Comparar custo, uso, transmissão, água e emissões antes de ampliar.
2. **Autoavaliação governamental como único controle (GM-15).** M007 propõe auditoria independente; foi contestada por um assento de infraestrutura (tensão T002), que leu o pacote como insuficiente para afirmar que o controle é exclusivo do Executivo.
3. **IA Brasil como canal exclusivo, e IA no serviço público antes da contestação já exigível** (M008, C0102-R2).
4. **Alto risco em saúde (GM-07).** A tese empresarial de restringir o regime foi contestada por cinco assentos e revista na R4 (M021): manter o alto risco para decisão clínica e delimitar o que é suporte administrativo.

### 2.3 Vantagem — que especificidade brasileira deveria orientar o desenho

1. **Contestação auditável sobre a infraestrutura pública digital (gov.br, Pix) com controle externo atuante.** M006, M016, M017, M018 e M019. Os traços de contexto mais citados na R2 foram CF-13 (controle externo e cultura de contestação, 20 citações), CF-01 (infraestrutura pública digital, 16) e CF-11 (disparidade regional, 15).
2. **Avaliações linguísticas próprias em português, não apenas modelos (GM-18).** M005.
3. A tese de que subsidiar computação e contar com o mercado interno seria vantagem distintiva (C0128-R2) foi **retirada na R4** depois de contestações: os assentos a classificaram como política industrial comum e replicável.

### 2.4 Tensões e dissenso

O runtime registrou 5 tensões (T001 a T005), cada uma com uma única contestação. São fracas como sinal de conflito entre estratos.

A única opinião minoritária (C0096-R2, grupos afetados) sustenta que a desigualdade territorial, somada a gov.br, Pix e controle externo, pode fazer do Brasil o autor de um modelo de IA pública resiliente à baixa conectividade. A contestação (C0172-R3, operadores públicos) responde que a disparidade é restrição, não vantagem. Essa divergência é a mais interessante para a fala, porque é exatamente a fronteira entre a lente de omissão e a de vantagem.

### 2.5 Estresse de contexto (R6)

Só 3 assentos responderam, nos 4 ramos (PL 2338 aprovado sem vigência, PL parado, corte do PBIA a partir de 2027, novas prioridades de governo). Nos 12 casos, os achados continuaram válidos, mudando de prioridade ou de função; nenhum caiu. Um assento apontou uma inconsistência no ramo de corte do PBIA: a hipótese fala em corte a partir de 2027, mas o patch altera só o indicador de financiamento pós-2028. Vale corrigir no cenário.

## 3. Por que desconfiar

- **Fundamentação.** O crítico revisou 96 afirmações: 63 extrapolam as fontes e 33 estão fundamentadas nelas. Duas tiveram fundamentação insuficiente (C0170-R3, C0171-R3). A taxa de "fundamentada" do crítico varia muito por provedor: OpenAI 0,50, xAI 0,46, Anthropic 0,28, Google 0,05.
- **Autoapoio.** Os assentos da OpenAI deram 7 de seus 8 apoios a teses da própria OpenAI (a base esperada seria 1 em 4). Os da Google deram 2 de 3. Os da Anthropic, 0 de 7; os da xAI, 2 de 7. No total, 16 dos 25 apoios foram para teses da OpenAI. As amostras são pequenas, mas o consenso de R3 pode ser, em parte, afinidade entre modelos do mesmo provedor.
- **Uma réplica.** Sem réplicas não há como medir se as tensões e propostas se repetem; o índice de sobreposição de tensões ficou indefinido.
- **Mundo fictício.** Os números do pacote são inventados; a direção dos achados pode valer, a magnitude não.
- **Execução incompleta da R3 em diante,** pelo motivo da seção 1.

## 4. O que fazer a seguir

1. Rodar de novo com mais crédito livre no OpenRouter ou com menos chamadas em paralelo, para completar R3 a R7. Três réplicas permitiriam medir estabilidade.
2. Corrigir o ramo `pbia-funding-cut` para que a hipótese e o patch digam a mesma coisa.
3. Decidir as propostas em `decisions.template.json` (aceitar, modificar, rejeitar ou adiar). O conselho só propõe.

## 5. O que ficou de fora desta pasta

- `rep-01/http/openrouter-http.jsonl` (41 MB): rastro HTTP completo. As credenciais vêm marcadas como `[REDACTED]`, mas o arquivo é grande demais para o repositório. Fica com o autor.
- As duas execuções de 15/11/2026 com 8 assentos (`openrouter-8seat-r1` e `-validkey`), que vieram no mesmo pacote e não fazem parte desta análise.
- Arquivos `._*` do macOS.
