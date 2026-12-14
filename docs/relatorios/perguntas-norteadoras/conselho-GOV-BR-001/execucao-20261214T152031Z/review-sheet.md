# Folha de revisão: BR-AI-GOVERNANCE v0.1.0

Cenário GOV-BR-001 · contexto `brasil-2026-11-14` · data da rodada 2026-11-14 · 1 réplica(s)

> Propostas levantadas por assentos de um conselho sintético, a decidir por pessoas. O conselho não delibera uma resposta única: cada proposta traz a posição de cada estrato, inclusive os que contestaram ou ficaram calados. Apoio de assentos é procedência do argumento, não voto, e não substitui evidência nem revisão jurídica.

## Como decidir

- Cada proposta pede uma decisão humana: `accept`, `modify`, `reject` ou `defer`, com justificativa de pelo menos 20 caracteres para as duas primeiras.
- **Réplicas** mostra em quantas execuções a proposta apareceu. Proposta que aparece em uma só pode ser ruído do modelo.
- **Evidência fraca** e **Revisão jurídica** exigem atenção antes de aceitar.
- O conselho não chega a uma resposta comum. Leia a tabela de estratos de cada proposta: quem defendeu, quem contestou, quem pediu ajuste e quem ficou calado. Um estrato calado não concorda; ele não se pronunciou.
- Ninguém altera o modelo além de você: `scse govern apply` só aplica o que estiver decidido no arquivo de decisões.

## Cada estrato, sua leitura

Cada estrato aparece com a própria leitura. Não há síntese entre eles: divergência é informação para quem decide, não ruído a eliminar.

### Reguladores / fiscalização (`regulators`)

- Assentos: 3 · modelos: -
- Esperava às cegas (R1): enforcement-capacity, funding-continuity, monitoring-learning, oversight-institutions, public-sector-use, rights-redress, risk-classification
- Levantou: M001, M006, M008, M012, M018, M020, M026
- A favor: M001, M002, M020 · contra: M028 · ajuste: M006, M008, M011, M022, M026 · dividido: M012, M018
- Sem posição em 17 proposta(s)
- Único estrato a favor: M020

### Poder público operador (`publicOperators`)

- Assentos: 2 · modelos: -
- Esperava às cegas (R1): enforcement-capacity, funding-continuity, liability, public-sector-use, rights-redress
- Levantou: M014, M016, M025
- A favor: M001, M003, M008, M012, M013, M014, M016, M025 · contra: M021 · ajuste: - · dividido: M006
- Sem posição em 18 proposta(s)
- Único estrato a favor: M016, M025

### Empresas / startups (`business`)

- Assentos: 3 · modelos: -
- Esperava às cegas (R1): compute-infrastructure, funding-continuity, labor-relations, liability, oversight-institutions, risk-classification, sme-competition
- Levantou: M015, M021, M022, M028
- A favor: M001, M012, M013, M014, M021, M028 · contra: - · ajuste: M004, M005, M022 · dividido: M015
- Sem posição em 18 proposta(s)
- Único estrato a favor: M021, M028

### Pesquisa interdisciplinar (`research`)

- Assentos: 3 · modelos: -
- Esperava às cegas (R1): compute-infrastructure, data-governance, funding-continuity, monitoring-learning, open-source-science
- Levantou: M002, M005, M007, M009
- A favor: M002, M003, M007, M009, M012 · contra: M028 · ajuste: - · dividido: M005
- Sem posição em 21 proposta(s)
- Único estrato a favor: M009

### Sociedade civil e direitos (`civilSociety`)

- Assentos: 3 · modelos: -
- Esperava às cegas (R1): enforcement-capacity, impact-assessment, participation, rights-redress, transparency
- Levantou: M019, M024
- A favor: M001, M002, M006, M007, M008, M013, M017, M019, M024 · contra: M014, M021, M022 · ajuste: - · dividido: -
- Sem posição em 16 proposta(s)
- Único estrato a favor: M017, M019, M024
- Único estrato contra: M014, M022

### Trabalhadores / profissões (`workers`)

- Assentos: 2 · modelos: -
- Esperava às cegas (R1): impact-assessment, labor-relations, rights-redress, workforce-skills
- Levantou: M004, M023, M027
- A favor: M002, M004, M005, M006, M011, M013, M022, M023, M027 · contra: M021, M028 · ajuste: - · dividido: -
- Sem posição em 17 proposta(s)
- Único estrato a favor: M004, M011, M022, M023, M027

### Grupos diretamente afetados (`affectedGroups`)

- Assentos: 2 · modelos: -
- Esperava às cegas (R1): impact-assessment, public-sector-use, regional-inequality, rights-redress, transparency
- Levantou: M011, M013, M017
- A favor: M001 · contra: - · ajuste: M008, M011, M013, M017 · dividido: M006
- Sem posição em 22 proposta(s)
- Opinião minoritária (C0096-R2): Sustenta-se integralmente a tese C0096-R2 frente à contestação C0172-R3. Da perspectiva de moradores de regiões com baixa conectividade (CF-11, BRF-POS-AFF), a desigualdade territorial não é mera restrição negativa, mas a premissa fática e…

### Infraestrutura / ambiente (`infrastructure`)

- Assentos: 2 · modelos: -
- Esperava às cegas (R1): compute-infrastructure, data-sovereignty, energy-environment, funding-continuity, regional-inequality
- Levantou: M003, M010
- A favor: M003, M005, M010, M012, M015 · contra: M007 · ajuste: - · dividido: -
- Sem posição em 22 proposta(s)
- Único estrato a favor: M010, M015
- Único estrato contra: M007

## Cobertura de tópicos esperados

| Tópico | Esperado por | Cobertura | Situação |
|---|---|---|---|
| Classificação de risco (`risk-classification`) | 3 assento(s) · business, regulators | documentedProposedOnly | frágil |
| Avaliação de impacto (`impact-assessment`) | 5 assento(s) · affectedGroups, civilSociety, workers | inferredOnly | frágil |
| Responsabilização (`liability`) | 3 assento(s) · business, publicOperators | documentedProposedOnly | frágil |
| Energia e meio ambiente (`energy-environment`) | 2 assento(s) · infrastructure | none | lacuna |
| Trabalho (`labor-relations`) | 3 assento(s) · business, workers | documentedProposedOnly | frágil |
| Desigualdade regional (`regional-inequality`) | 3 assento(s) · affectedGroups, infrastructure | none | lacuna |
| Participação social (`participation`) | 3 assento(s) · civilSociety | none | lacuna |

## Tensões iniciais

- **T1** Continuidade do plano × supervisão e avaliação: achados [19] · assentos que a citaram na R1 [16]
- **T2** Soberania computacional × custo e energia: achados [15] · assentos que a citaram na R1 [9]
- **T3** Difusão da IA × emprego e desigualdade regional: achados [11] · assentos que a citaram na R1 [6]
- **T4** Direitos × custo de conformidade: achados [13] · assentos que a citaram na R1 [10]
- **T5** Auditoria × capacidade de fiscalizar: achados [26] · assentos que a citaram na R1 [13]
- **T6** Eficiência × contestação humana: achados [27] · assentos que a citaram na R1 [12]

## Q1. O que deveria estar sendo considerado e não está (16)

### M001 · modify · GM-20 (IA Brasil: IA no serviço público (CPQD, Serpro e Dataprev))

**A existência da LGPD não equivale a um canal operacional de contestação para tod**

A existência da LGPD não equivale a um canal operacional de contestação para toda decisão apoiada por IA no serviço público. Modificar a iniciativa IA Brasil para exigir, nos serviços federais que produzam decisões desfavoráveis, comunicação compreensível, canal acessível também fora do meio digital, responsável identificado e procedimento de revisão humana, respeitadas as competências e regras vigentes. No cenário fictício, só 2 de 37 sistemas têm canal de contestação humana documentado. Um inventário que demonstrasse canais efetivos não captados por esse levantamento reduziria a urgência da proposta.

- Levantada por: publicOperators, regulators
- Sinais: réplicas 1/1; a favor: 5 · sem posição: 3 estrato(s)
- Fontes: GM-03, GM-10, GM-20, LGPD, BRF-CTX-PUBSVC, CF-11 · traços de contexto: CF-11 · tensões: T6

| Estrato | Posição | Assentos | Argumento |
|---|---|---|---|
| Reguladores / fiscalização | a favor (r1: a favor) | 2/3 | a favor: O componente GM-20 (IA Brasil no servico publico) fomenta a implantacao de sistemas estatais, mas omite condicionantes vinculantes de conformidade previa baseadas na legislacao ja vigente (GM-03, LGPD). Com o PL 2338 ai… / a favor: A existência da LGPD não equivale a um canal operacional de contestação para toda decisão apoiada por IA no serviço público. Modificar a iniciativa IA Brasil para exigir, nos serviços federais que produzam decisões desf… |
| Poder público operador | a favor (r1: a favor) | 1/2 | a favor: OMISSÃO PARCIAL em GM-20. O modelo diz que a IA será aplicada em serviços públicos com empresas públicas de TI, mas não traz nenhuma regra sobre como o Estado COMPRA e contrata IA. Este contexto torna isso urgente por t… / a favor: Apoio. A experiência do cidadão que contesta é um ponto cego declarado desta perspectiva, e o achado o corrige de forma operável. Ele não presume que a LGPD já entregue canal efetivo: só 2 de 37 sistemas têm canal de co… |
| Empresas / startups | a favor (r1: a favor) | 1/3 | a favor: Apoio canais de revisão humana também fora do meio digital para decisões desfavoráveis: a LGPD vigente e o mecanismo inferido GM-10 não demonstram, por si, que esses canais estejam operacionalizados em toda IA pública. … |
| Pesquisa interdisciplinar | sem posição (r1: sem posição) | 0/3 | - |
| Sociedade civil e direitos | a favor (r1: a favor) | 1/3 | a favor: Apoia-se a inclusão de condicionantes prévias de governança e avaliação de impacto para sistemas do IA Brasil (GM-20). É inadmissível que estatais expandam soluções algorítmicas no serviço público sem auditoria prévia d… |
| Trabalhadores / profissões | sem posição (r1: sem posição) | 0/2 | - |
| Grupos diretamente afetados | a favor (r1: a favor) | 2/2 | a favor: A tese está bem ancorada: GM-03 (LGPD) cobre revisão de decisão unicamente automatizada, mas isso não entrega canal operacional. BRF-CTX-PUBSVC registra 2 de 37 sistemas federais com contestação humana documentada; BRF-… / a favor: Apoia-se a proposição de C0157-R2 para modificar GM-20. A perspectiva de populações em regiões com baixa conectividade (CF-11) corrobora que a existência da LGPD (GM-03) não tem se traduzido em canais práticos de defesa… |
| Infraestrutura / ambiente | sem posição (r1: sem posição) | 0/2 | - |


Decisão: [ ] accept   [ ] modify   [ ] reject   [ ] defer

### M002 · modify · GM-16 (Painel público de acompanhamento do PBIA)

**Distinguir execução de resultados**

O relatório anual do GM-15 e o painel do GM-16 acompanham a execução, mas não descrevem avaliação independente de resultados. A divergência entre relatos de execução impede tratar uma contagem isolada como prova de impacto. Proponho publicar definições comparáveis de ação iniciada, em execução e entregue; acrescentar indicadores de resultados e distribuição regional; e encomendar avaliação independente, com acesso a dados documentados sob as salvaguardas aplicáveis. Isso serviria a gestores, pesquisadores e regiões que recebem investimentos. Revisaria o achado se o painel e os relatórios já contivessem séries comparáveis e avaliação independente verificável.

- Levantada por: civilSociety, research
- Sinais: réplicas 1/1; a favor: 4 · sem posição: 4 estrato(s)
- Fontes: GM-15, GM-16, CTX-02, PBIA-GOV, BRF-POS-RES, CF-11 · traços de contexto: CF-11 · tensões: T1

| Estrato | Posição | Assentos | Argumento |
|---|---|---|---|
| Reguladores / fiscalização | a favor (r1: a favor) | 1/3 | a favor: Apoio à distinção entre execução e resultados: GM-15 prevê acompanhamento anual e GM-16, painel de ações, mas nenhum deles, como descrito, comprova avaliação independente de efeitos. A divergência dos relatos de execuçã… |
| Poder público operador | sem posição (r1: sem posição) | 0/2 | - |
| Empresas / startups | sem posição (r1: sem posição) | 0/3 | - |
| Pesquisa interdisciplinar | a favor (r1: a favor) | 2/3 | a favor: O relatório anual do GM-15 e o painel do GM-16 acompanham a execução, mas não descrevem avaliação independente de resultados. A divergência entre relatos de execução impede tratar uma contagem isolada como prova de impa… / a favor: Apoio C0122. CTX-02 registra divergência entre relatos de execução, de 30-35% a 56%, e PBIA-AXES aponta falta de dados de acompanhamento; uma contagem isolada, inclusive IND-PBIA-ACTIONS-DELIVERED, que é premissa fictíc… |
| Sociedade civil e direitos | a favor (r1: a favor) | 1/3 | a favor: Omissão: desigualdade regional (lacuna na matriz). Nenhum componente trata do acesso desigual, e o Norte e o Nordeste têm menor cobertura de requalificação (BRF-CTX-LABOR, CF-11). Os sistemas públicos de IA também podem… |
| Trabalhadores / profissões | a favor (r1: a favor) | 1/2 | a favor: Apoio complementar o acompanhamento da execução com avaliação independente de resultados. Para trabalhadores, ela deveria medir acesso à requalificação e efeitos sobre tarefas e autonomia por região, não apenas contar a… |
| Grupos diretamente afetados | sem posição (r1: sem posição) | 0/2 | - |
| Infraestrutura / ambiente | sem posição (r1: sem posição) | 0/2 | - |


Decisão: [ ] accept   [ ] modify   [ ] reject   [ ] defer

### M004 · modify · GM-19 (Formação de especialistas e capacitação de servidores)

**Requalificação financiada com prioridade regional**

Acrescentar linha identificável de requalificação para trabalhadores afetados pela adoção de IA, com tempo remunerado de formação, participação de trabalhadores no desenho e prioridade inicial ao Norte e Nordeste. Publicar anualmente acesso, conclusão, custos e resultados por região e rever a prioridade conforme os dados. Na premissa fictícia, 31% das ocupações formais têm alta exposição, o que não equivale a perdas de empregos.

- Levantada por: workers
- Sinais: réplicas 1/1; a favor: 1 · propõe ajuste: 1 · sem posição: 6 estrato(s)
- Fontes: BRF-CTX-LABOR, BRF-POS-WRK, GM-19, CF-11 · traços de contexto: CF-11 · tensões: T3

| Estrato | Posição | Assentos | Argumento |
|---|---|---|---|
| Reguladores / fiscalização | sem posição (r1: sem posição) | 0/3 | - |
| Poder público operador | sem posição (r1: sem posição) | 0/2 | - |
| Empresas / startups | propõe ajuste (r1: propõe ajuste) | 1/3 | a favor: Apoio a requalificação financiada e o acompanhamento regional: GM-19 não explicita esse mecanismo. Os 31% de ocupações expostas são premissa fictícia e não estimativa de empregos perdidos. Custos por participante e resu… / propõe ajuste: Acrescentar linha identificável de requalificação para trabalhadores afetados pela adoção de IA, com tempo remunerado de formação, participação de trabalhadores no desenho e prioridade inicial ao Norte e Nordeste. Publi… |
| Pesquisa interdisciplinar | sem posição (r1: sem posição) | 0/3 | - |
| Sociedade civil e direitos | sem posição (r1: sem posição) | 0/3 | - |
| Trabalhadores / profissões | a favor (r1: a favor) | 2/2 | a favor: A formação de especialistas e servidores em GM-19 não explicita requalificação de trabalhadores expostos. Acrescentar financiamento identificável, tempo remunerado de formação e prioridade ao Norte e Nordeste, com acomp… / a favor: Apoio a C0082-R2: requalificação financiada, com tempo remunerado e prioridade ao Norte e Nordeste, tem base em BRF-CTX-LABOR e CF-11. A tese distingue exposição (31%, fictícia) de perda de emprego e declara o que a mud… |
| Grupos diretamente afetados | sem posição (r1: sem posição) | 0/2 | - |
| Infraestrutura / ambiente | sem posição (r1: sem posição) | 0/2 | - |


Decisão: [ ] accept   [ ] modify   [ ] reject   [ ] defer

### M009 · add · data-governance

**LGPD não é regime de dados abertos para ciência**

O modelo deveria considerar, e não considera, regime de dados abertos de qualidade para pesquisa e modelos. A matriz marca data-governance como coberto por GM-03 e GM-13, mas esses componentes são a LGPD e a ANPD: proteção de dados pessoais e revisão de decisão automatizada, não abertura de acervos para ciência. BRF-POS-RES trata dados abertos de qualidade como condição de autonomia científica; PBIA-HPC e GM-18 dependem de corpora em português. CF-03 e CF-09 são hipóteses de trabalho, não achados, e só tornam o gap material se se confirmarem. Sem regra distinta da LGPD, abertura vira rótulo: acervo público fechado em contrato, ou dado sensível tratado como insumo livre. Adicionar, por instrumento de política do plano e sem esperar o PL 2338, que segue em tramitação e não é obrigação vigente (CTX-01, GM-04), regime de duas vias. Via A: dados administrativos e científicos de baixa sensibilidade, com padrão de qualidade, licença e metadados, para treino e avaliação. Via B: saúde (CF-05; o texto do Senado trata IA na saúde como alto risco, PL2338-SENADO e GM-07, ainda proposed), biodiversidade e conhecimentos tradicionais (CF-04), fora de corpus de treino sem base legal e repartição de benefícios. Não há fonte de posição de povos indígenas e comunidades tradicionais no pacote; não se presume consentimento. Evidência que mudaria a posição: protocolo já publicado do PBIA com as duas vias e licenças verificáveis.

- Levantada por: research
- Sinais: réplicas 1/1; a favor: 1 · sem posição: 7 estrato(s); só o estrato autor se pronunciou
- Fontes: BRF-POS-RES, PBIA-HPC, GM-03, GM-13, GM-04, GM-07, GM-18, CTX-01, PL2338-SENADO, CF-03, CF-04, CF-05, CF-09 · traços de contexto: CF-03, CF-04, CF-05, CF-09

| Estrato | Posição | Assentos | Argumento |
|---|---|---|---|
| Reguladores / fiscalização | sem posição (r1: sem posição) | 0/3 | - |
| Poder público operador | sem posição (r1: sem posição) | 0/2 | - |
| Empresas / startups | sem posição (r1: sem posição) | 0/3 | - |
| Pesquisa interdisciplinar | a favor (r1: a favor) | 3/3 | a favor: O modelo deveria considerar, e não considera, regime de dados abertos de qualidade para pesquisa e modelos. A matriz marca data-governance como coberto por GM-03 e GM-13, mas esses componentes são a LGPD e a ANPD: prote… / a favor: Apoio à distinção entre proteção de dados pessoais e acesso a dados de qualidade para pesquisa: GM-03 e GM-13 não estabelecem inventários, curadoria nem condições de reutilização. A proposta deve preservar restrições ap… |
| Sociedade civil e direitos | sem posição (r1: sem posição) | 0/3 | - |
| Trabalhadores / profissões | sem posição (r1: sem posição) | 0/2 | - |
| Grupos diretamente afetados | sem posição (r1: sem posição) | 0/2 | - |
| Infraestrutura / ambiente | sem posição (r1: sem posição) | 0/2 | - |


Decisão: [ ] accept   [ ] modify   [ ] reject   [ ] defer

### M010 · add · energy-environment

**Condicionantes energéticas e ambientais**

O modelo não explicita energia e meio ambiente. Antes de apoiar novas instalações computacionais, a União deveria condicionar o apoio a estudo local de capacidade de transmissão e disponibilidade de água e à publicação periódica de consumo e emissões. Operadores e comunidades vizinhas seriam afetados. CF-02 e o estudo setorial fictício apontam possível gargalo; medições locais que mostrassem capacidade suficiente e baixo impacto poderiam mudar a exigência proposta.

- Levantada por: infrastructure
- Sinais: réplicas 1/1; a favor: 1 · sem posição: 7 estrato(s); só o estrato autor se pronunciou
- Fontes: CF-02, BRF-POS-INF, GM-17 · traços de contexto: CF-02 · tensões: T2

| Estrato | Posição | Assentos | Argumento |
|---|---|---|---|
| Reguladores / fiscalização | sem posição (r1: sem posição) | 0/3 | - |
| Poder público operador | sem posição (r1: sem posição) | 0/2 | - |
| Empresas / startups | sem posição (r1: sem posição) | 0/3 | - |
| Pesquisa interdisciplinar | sem posição (r1: sem posição) | 0/3 | - |
| Sociedade civil e direitos | sem posição (r1: sem posição) | 0/3 | - |
| Trabalhadores / profissões | sem posição (r1: sem posição) | 0/2 | - |
| Grupos diretamente afetados | sem posição (r1: sem posição) | 0/2 | - |
| Infraestrutura / ambiente | a favor (r1: a favor) | 2/2 | a favor: Apoio: condicionar o apoio a novas instalações a estudo local de transmissão e água, com publicação periódica de consumo e emissões, converge com minha tese C0145-R2. Está ancorada em CF-02 e BRF-POS-INF e admite evidên… / a favor: Omissão (Q1): energia e transmissão não têm nenhum componente no modelo (a matriz de cobertura marca lacuna em energy-environment). O PBIA prevê supercomputador e infraestrutura nacional (GM-17), mas nada governa a cone… |

- Sob `pl2338-stalled`: Continua válido: a falta de votação em 2027 não elimina a necessidade de examinar transmissão, água e emissões antes de apoiar novas instalações. Operadores e comunidades vizinhas continuam afetados; a União precisaria verificar competência

Decisão: [ ] accept   [ ] modify   [ ] reject   [ ] defer

### M011 · add · regional-inequality

**Canal presencial e telefônico de contestação**

Novo componente: Canal presencial e telefônico obrigatório de explicação e contestação para decisões de IA sobre direitos sociais. O órgão que opera o sistema deve manter atendimento assistido na rede de serviços públicos e linha telefônica com protocolo, prazo e responsável identificado, com prioridade de implantação onde a conectividade é menor. O portal digital não pode ser a única via. Sem canal não digital, o direito existe no papel e desaparece na ponta. CF-11 é hipótese de trabalho, não achado; evidência de cobertura equivalente de contestação digital no Norte e no Nordeste reduziria a necessidade deste componente.

- Levantada por: affectedGroups
- Sinais: réplicas 1/1; a favor: 1 · propõe ajuste: 2 · sem posição: 5 estrato(s)
- Fontes: CF-11, CF-01, BRF-POS-AFF, BRF-CTX-PUBSVC · traços de contexto: CF-11 · tensões: T6, T3

| Estrato | Posição | Assentos | Argumento |
|---|---|---|---|
| Reguladores / fiscalização | propõe ajuste (r1: propõe ajuste) | 1/3 | propõe ajuste: Adicionar diretriz de acessibilidade territorial para serviços federais apoiados pelo PBIA que usem IA em decisões desfavoráveis: oferecer orientação e encaminhamento da contestação por telefone ou atendimento assistido… |
| Poder público operador | sem posição (r1: sem posição) | 0/2 | - |
| Empresas / startups | sem posição (r1: sem posição) | 0/3 | - |
| Pesquisa interdisciplinar | sem posição (r1: sem posição) | 0/3 | - |
| Sociedade civil e direitos | sem posição (r1: sem posição) | 0/3 | - |
| Trabalhadores / profissões | a favor (r1: a favor) | 1/2 | a favor: Apoio a C0142-R2: contestação com atendimento presencial ou telefônico é condição para que o direito exista na ponta, onde a cobertura é menor (CF-11). Vale também a trabalhadores e servidores. Mantém-se a ressalva de c… |
| Grupos diretamente afetados | propõe ajuste (r1: propõe ajuste) | 2/2 | a favor: A matriz de cobertura marca regional-inequality como gap: nenhum componente GM trata desigualdade regional. CF-11 aponta acesso e infraestrutura desiguais, com menor cobertura no Norte e Nordeste. Se explicação e contes… / propõe ajuste: Novo componente: Canal presencial e telefônico obrigatório de explicação e contestação para decisões de IA sobre direitos sociais. O órgão que opera o sistema deve manter atendimento assistido na rede de serviços públic… |
| Infraestrutura / ambiente | sem posição (r1: sem posição) | 0/2 | - |


Decisão: [ ] accept   [ ] modify   [ ] reject   [ ] defer

### M012 · modify · GM-02 (Plano Brasileiro de IA (PBIA) 2024-2028)

**Eixo de governança do PBIA: fiscalização escalonada e capacidade verificável**

Acrescentar ao eixo de governança do PBIA um protocolo administrativo de fiscalização escalonada: ANPD e autoridades setoriais, cada qual dentro de sua competência vigente, documentam critérios de triagem por dano potencial, designam responsáveis e publicam anualmente demanda recebida, capacidade disponível e critérios de seleção. O acompanhamento deve apresentar cenários de pessoal e custeio sujeitos à decisão orçamentária. Não atribuir poderes do SIA antes da aprovação do PL 2338. Rever o dimensionamento após inventário verificável de sistemas e carga de trabalho; os 140 fiscais são premissa fictícia.

- Levantada por: business, infrastructure, publicOperators, regulators, research
- Sinais: réplicas 1/1; a favor: 4 · dividido: 1 · sem posição: 3 estrato(s); contestada
- Fontes: GM-02, GM-05, GM-06, GM-13, GM-14, BRF-CTX-GOVCAP, BRF-POS-REG, PL2338, CTX-01 · tensões: T1, T5

| Estrato | Posição | Assentos | Argumento |
|---|---|---|---|
| Reguladores / fiscalização | dividido (r1: dividido) | 3/3 | a favor: A cobertura de capacidade de fiscalização na matriz é institucional, não operacional: GM-13 e GM-14 identificam autoridades, mas não definem como priorizar inspeções nem dimensionar equipes. Acrescentar ao eixo de gover… / propõe ajuste: Acrescentar ao eixo de governança do PBIA um protocolo administrativo de fiscalização escalonada: ANPD e autoridades setoriais, cada qual dentro de sua competência vigente, documentam critérios de triagem por dano poten… |
| Poder público operador | a favor (r1: a favor) | 1/2 | a favor: Omissão parcial: a matriz marca funding-continuity como coberto por GM-02 e GM-22, mas esses instrumentos acabam em 2028, dependem de programação anual e não substituem o marco legal (premissa do modelo, CTX-02, PBIA-BU… |
| Empresas / startups | a favor (r1: a favor) | 1/3 | a favor: Embora GM-02 cubra financiamento até 2028, não explicita um mecanismo de continuidade posterior. Antes do fim do ciclo, propor programação plurianual sujeita à aprovação orçamentária, discriminando fontes e protegendo p… |
| Pesquisa interdisciplinar | a favor (r1: a favor) | 3/3 | a favor: Na data de 14/11/2026 a matriz marca funding-continuity como coberto e não frágil por GM-02 e GM-22. Essa cobertura é formal. GM-02 é o ciclo 2024-2028, já nos dois anos finais, com relatos de execução divergentes entre… / a favor: Apoio à fiscalização escalonada como complemento operacional, não como capacidade já assegurada pela designação de autoridades. Publicar demanda, equipe e critérios de priorização permitiria confrontar a supervisão pret… |
| Sociedade civil e direitos | sem posição (r1: sem posição) | 0/3 | - |
| Trabalhadores / profissões | sem posição (r1: sem posição) | 0/2 | - |
| Grupos diretamente afetados | sem posição (r1: sem posição) | 0/2 | - |
| Infraestrutura / ambiente | a favor (r1: a favor) | 1/2 | a favor: O PBIA prevê recursos até 2028, mas o modelo não apresenta um plano de continuidade para operação, manutenção e supervisão. O grupo de acompanhamento deveria publicar cenários plurianuais de custos e fontes para infraes… |


Decisão: [ ] accept   [ ] modify   [ ] reject   [ ] defer

### M013 · modify · GM-10 (Avaliação de impacto algorítmico e direitos das pessoas afetadas)

**Diretriz mandatória de explicação em linguagem simples e contestação humana acessível**

Redação proposta para GM-10: Estabelece a obrigatoriedade de disponibilização de explicação em linguagem simples e canais de contestação humana acessíveis para qualquer sistema de IA utilizado pelo setor público ou prestadores de serviços essenciais que profira decisão desfavorável a direitos sociais. Determina que o cidadão receba os motivos claros da negativa automatizada e tenha acesso a procedimento de revisão por servidor humano habilitado a alterar a decisão, com prazos peremptórios. Fixa a exigência de atendimento por meios não digitais (presenciais em unidades públicas e telefônicos gratuitos), assegurando a eficácia imediata das garantias de revisão da LGPD (GM-03) frente ao contexto de 37 sistemas já ativos e apenas 2 com contestação documentada (BRF-CTX-PUBSVC, BRF-POS-AFF).

- Levantada por: affectedGroups, business, civilSociety, publicOperators, workers
- Sinais: réplicas 1/1; a favor: 4 · propõe ajuste: 1 · sem posição: 3 estrato(s)
- Fontes: BRF-POS-AFF, BRF-CTX-PUBSVC, LGPD · traços de contexto: CF-11, CF-13 · tensões: T6

| Estrato | Posição | Assentos | Argumento |
|---|---|---|---|
| Reguladores / fiscalização | sem posição (r1: sem posição) | 0/3 | - |
| Poder público operador | a favor (r1: a favor) | 1/2 | a favor: OMISSÃO PARCIAL em GM-10. A matriz marca direitos e contestação como cobertos por norma vigente (GM-03, GM-13), mas a avaliação de impacto e a contestação específicas de IA dependem de GM-10, que é apenas proposto e inf… |
| Empresas / startups | a favor (r1: a favor) | 1/3 | a favor: Omissão (modify GM-06/GM-07/GM-10/GM-12): a cobertura de avaliação de impacto é só inferida e a de risco só proposta (PL 2338 não é vigente). Nenhum componente prevê proporcionalidade por porte nas obrigações de conform… |
| Pesquisa interdisciplinar | sem posição (r1: sem posição) | 0/3 | - |
| Sociedade civil e direitos | a favor (r1: a favor) | 3/3 | a favor: GM-10 aparece como cobertura de avaliação de impacto só de forma inferida e com status proposto (matriz: inferredOnly, fragile), enquanto 37 sistemas federais já operam e apenas 6 têm avaliação de impacto publicada (BRF… / a favor: Apoio C0141-R2: tratar rights-redress como coberto em vigor só por GM-03 mascara a lacuna operacional. BRF-CTX-PUBSVC e IND-PUBLIC-AI-SYSTEMS registram 37 sistemas federais em produção e apenas 2 com canal de contestaçã… |
| Trabalhadores / profissões | a favor (r1: a favor) | 1/2 | a favor: Omissão (Q1): participation também é lacuna na matriz. A governança do PBIA e do SIA não prevê assento ou consulta formal a trabalhadores, e GM-15 é um grupo interministerial. GM-10 (avaliação de impacto) está só inferi… |
| Grupos diretamente afetados | propõe ajuste (r1: propõe ajuste) | 2/2 | a favor: O modelo contabiliza rights-redress como coberto em vigor por GM-03 (LGPD) e como mecanismo esperado em GM-10, o que mascara lacuna operacional: a revisão de decisão unicamente automatizada da LGPD não entrega explicaçã… / propõe ajuste: Redação proposta para GM-10: Distinguir o que já é exigível pela LGPD (GM-03) do que permanece apenas proposto no PL 2338, que não é obrigação vigente (CTX-01). Para sistemas de IA em produção no serviço público que dec… |
| Infraestrutura / ambiente | sem posição (r1: sem posição) | 0/2 | - |


Decisão: [ ] accept   [ ] modify   [ ] reject   [ ] defer

### M014 · modify · GM-11 (Responsabilização civil por danos de sistemas de IA)

**Padrão de diligência e responsabilização administrativa do gestor público que adota IA**

OMISSÃO PARCIAL em GM-11. O componente trata só de responsabilidade CIVIL ao longo da cadeia de IA, e isso ainda como proposta. Fica de fora a responsabilização ADMINISTRATIVA do gestor público que adota, contrata ou mantém um sistema de IA. Sem marco vigente (CTX-01, IND-PL2338-STATUS) e com controle externo atuante sobre a política de IA (EBIA-TCU, CF-13), o gestor fica sem parâmetros sobre que diligência basta. O risco tem dois lados: paralisar a adoção ou adotar sem documentar nada (BRF-POS-PUBOP). Proposta: incluir em GM-11, ou em ato infralegal ligado a GM-20, um padrão mínimo de diligência para o gestor. Esse padrão incluiria avaliação de impacto registrada, supervisão humana definida, cláusulas contratuais de auditoria e revisão periódica. Seguir o padrão seria a referência de boa-fé perante o controle externo. É uma hipótese: o pacote não traz posição do TCU, do MP nem do Judiciário, e o modo como esses órgãos tratariam esse padrão precisa ser verificado.

- Levantada por: business, publicOperators
- Sinais: réplicas 1/1; a favor: 2 · contra: 1 · sem posição: 5 estrato(s); contestada
- Fontes: BRF-POS-PUBOP, CTX-01, IND-PL2338-STATUS, EBIA-TCU, CF-13, GM-11, GM-20 · traços de contexto: CF-13 · tensões: T5

| Estrato | Posição | Assentos | Argumento |
|---|---|---|---|
| Reguladores / fiscalização | sem posição (r1: sem posição) | 0/3 | - |
| Poder público operador | a favor (r1: a favor) | 2/2 | a favor: OMISSÃO PARCIAL em GM-11. O componente trata só de responsabilidade CIVIL ao longo da cadeia de IA, e isso ainda como proposta. Fica de fora a responsabilização ADMINISTRATIVA do gestor público que adota, contrata ou ma… / a favor: Apoio C0135-R2. GM-11 trata só de responsabilidade civil e ainda como proposta; o gestor que compra ou mantém IA responde hoje ao controle externo (EBIA-TCU, CF-13) sem padrão de diligência administrativa. É o risco dos… |
| Empresas / startups | a favor (r1: a favor) | 1/3 | a favor: O componente de responsabilização civil (GM-11) carece de regras de porto seguro (safe harbors) e de clara delimitação entre fornecedores de modelos fundacionais e integradores de pequeno porte. Startups que utilizam AP… (versão anterior) / a favor: Revisão respondendo à contestação C0167-R3: esclarece-se que a proposta de disciplina em GM-11 não pretende criar imunidades que obstem a reparação devida aos cidadãos lesados. O foco reside na previsão de critérios téc… |
| Pesquisa interdisciplinar | sem posição (r1: sem posição) | 0/3 | - |
| Sociedade civil e direitos | contra (r1: contra) | 1/3 | contra: Contesta-se a criação de portos seguros (safe harbors) que eximam integradores de responsabilidade objetiva solidária perante as pessoas afetadas. Conforme a experiência da LGPD e os princípios de defesa dos direitos fu… (versão anterior) |
| Trabalhadores / profissões | sem posição (r1: sem posição) | 0/2 | - |
| Grupos diretamente afetados | sem posição (r1: sem posição) | 0/2 | - |
| Infraestrutura / ambiente | sem posição (r1: sem posição) | 0/2 | - |

- Sob `pl2338-stalled`: No ramo pl2338-stalled, C0135-R2 continua válido e fica mais forte. Sem marco geral em 2027, GM-11 segue apenas proposto e só trata de responsabilidade civil. O gestor que contrata ou mantém IA continua sem parâmetro de diligência e sob con

Decisão: [ ] accept   [ ] modify   [ ] reject   [ ] defer

### M015 · modify · GM-17 (Infraestrutura nacional de computação (supercomputador e armazenamento))

**Acesso competitivo e expansão computacional avaliada**

O gestor da infraestrutura deverá realizar chamadas públicas com capacidade reservada para startups e pesquisa, critérios de seleção, preços e beneficiários publicados, além de requisitos de portabilidade. Antes de ampliar a capacidade, deverá comparar custo total, uso previsto, transmissão, água e emissões com alternativas interoperáveis. O dado de 85% de GPU em nuvens estrangeiras é fictício, não prova de economia com infraestrutura nacional. Custos e utilização observados poderão alterar as reservas.

- Levantada por: business, infrastructure
- Sinais: réplicas 1/1; a favor: 1 · dividido: 1 · sem posição: 6 estrato(s); contestada
- Fontes: GM-17, BRF-CTX-COMPUTE, BRF-POS-BIZ, PBIA-HPC · traços de contexto: CF-12 · tensões: T2

| Estrato | Posição | Assentos | Argumento |
|---|---|---|---|
| Reguladores / fiscalização | sem posição (r1: sem posição) | 0/3 | - |
| Poder público operador | sem posição (r1: sem posição) | 0/2 | - |
| Empresas / startups | dividido (r1: dividido) | 2/3 | propõe ajuste: O gestor da infraestrutura deverá realizar chamadas públicas com capacidade reservada para startups e pesquisa, critérios de seleção, preços e beneficiários publicados, além de requisitos de portabilidade. Antes de ampl… / a favor: Omissão (modify GM-17/GM-22): a matriz marca compute-infrastructure como coberta, mas GM-17 trata de supercomputador e armazenamento nacionais, com foco em modelos em português. Isso não garante acesso de PMEs e startup… |
| Pesquisa interdisciplinar | sem posição (r1: sem posição) | 0/3 | - |
| Sociedade civil e direitos | sem posição (r1: sem posição) | 0/3 | - |
| Trabalhadores / profissões | sem posição (r1: sem posição) | 0/2 | - |
| Grupos diretamente afetados | sem posição (r1: sem posição) | 0/2 | - |
| Infraestrutura / ambiente | a favor (r1: a favor) | 2/2 | a favor: Apoio a revisão de GM-17: disponibilizar infraestrutura não garante acesso competitivo. Chamadas públicas, preços e beneficiários divulgados e portabilidade merecem teste. Para não concentrar benefícios, proponho também… / a favor: Omissão parcial (Q1): GM-17 cobre computação e soberania de dados apenas como edital de supercomputador, e a matriz conta isso como cobertura 'em vigor' de data-sovereignty. Isso é frágil. Na premissa fictícia, 85% da c… |


Decisão: [ ] accept   [ ] modify   [ ] reject   [ ] defer

### M023 · add · GM-19 (Formação de especialistas e capacitação de servidores)

**Requalificação financiada com recorte regional**

Omissão (Q1): regional-inequality é lacuna na matriz (nenhum componente), embora 3 assentos a esperassem. GM-19 e GM-02 fixam metas de formação sem recorte territorial ou setorial. A requalificação cobre menos o Norte e o Nordeste (BRF-CTX-LABOR, CF-11), e 71% dos especialistas estão no Sudeste (BRF-CTX-TALENT, fictício). Sem recorte, a difusão da IA tende a concentrar ganhos onde já há capacidade e a deixar a exposição (31%) onde há menos amparo. Proposta: adicionar uma linha de requalificação financiada, com cota regional e prioridade a ocupações de alta exposição, gerida com participação de representantes de trabalhadores e vinculada a GM-19, com indicadores por região no painel GM-16. Risco: custo e a incerteza sobre financiamento pós-2028 (IND-POST2028-FUNDING, fictício). Mudaria minha posição: dados de execução do PBIA mostrarem cobertura equilibrada entre regiões.

- Levantada por: workers
- Sinais: réplicas 1/1; a favor: 1 · sem posição: 7 estrato(s); só o estrato autor se pronunciou
- Fontes: BRF-CTX-LABOR, BRF-CTX-TALENT, BRF-POS-WRK, PBIA-AXES · traços de contexto: CF-11 · tensões: T3, T1

| Estrato | Posição | Assentos | Argumento |
|---|---|---|---|
| Reguladores / fiscalização | sem posição (r1: sem posição) | 0/3 | - |
| Poder público operador | sem posição (r1: sem posição) | 0/2 | - |
| Empresas / startups | sem posição (r1: sem posição) | 0/3 | - |
| Pesquisa interdisciplinar | sem posição (r1: sem posição) | 0/3 | - |
| Sociedade civil e direitos | sem posição (r1: sem posição) | 0/3 | - |
| Trabalhadores / profissões | a favor (r1: a favor) | 1/2 | a favor: Omissão (Q1): regional-inequality é lacuna na matriz (nenhum componente), embora 3 assentos a esperassem. GM-19 e GM-02 fixam metas de formação sem recorte territorial ou setorial. A requalificação cobre menos o Norte e… |
| Grupos diretamente afetados | sem posição (r1: sem posição) | 0/2 | - |
| Infraestrutura / ambiente | sem posição (r1: sem posição) | 0/2 | - |


Decisão: [ ] accept   [ ] modify   [ ] reject   [ ] defer

### M024 · add · participation

**Instituição mandatória de comitê de participação social na governança de IA**

O modelo de governança apresenta uma omissão estrutural ao não prever instâncias formais, permanentes e deliberativas de participação social na supervisão do ecossistema de IA e na elaboração de padrões normativos pelo SIA (GM-05) e pelo GT Interministerial do PBIA (GM-15). Diante das severas desigualdades regionais e digitais (CF-11) e da pluralidade linguística e sociocultural do país (CF-14), delegar a regulação unicamente a instâncias burocráticas e reguladores setoriais (GM-14) marginaliza as populações vulneráveis. Deve-se adicionar formalmente um conselho de participação social multissetorial com representação de organizações de direitos, pesquisadores independentes e grupos afetados.

- Levantada por: civilSociety
- Sinais: réplicas 1/1; a favor: 1 · sem posição: 7 estrato(s); só o estrato autor se pronunciou; genérica: serviria a qualquer país
- Fontes: BRF-POS-CIV, PL2338, LGPD · traços de contexto: CF-11, CF-14 · tensões: T4

| Estrato | Posição | Assentos | Argumento |
|---|---|---|---|
| Reguladores / fiscalização | sem posição (r1: sem posição) | 0/3 | - |
| Poder público operador | sem posição (r1: sem posição) | 0/2 | - |
| Empresas / startups | sem posição (r1: sem posição) | 0/3 | - |
| Pesquisa interdisciplinar | sem posição (r1: sem posição) | 0/3 | - |
| Sociedade civil e direitos | a favor (r1: a favor) | 3/3 | a favor: Omissão: participação social (lacuna na matriz de cobertura). Nenhum componente do modelo institui assento ou consulta permanente da sociedade civil na governança do SIA, no grupo interministerial (GM-15) ou no painel (… / a favor: A matriz de cobertura registra gap em participação (coverageStrength=none), sem componente GM correspondente. Com posse do novo governo em janeiro de 2027 (CTX-03), PL 2338 ainda proposto (CTX-01; IND-PL2338-STATUS) e P… |
| Trabalhadores / profissões | sem posição (r1: sem posição) | 0/2 | - |
| Grupos diretamente afetados | sem posição (r1: sem posição) | 0/2 | - |
| Infraestrutura / ambiente | sem posição (r1: sem posição) | 0/2 | - |


Decisão: [ ] accept   [ ] modify   [ ] reject   [ ] defer

### M025 · add · public-sector-use

**Regime de compra de IA exigível antes do marco legal**

Omissão de mecanismo, embora a matriz marque public-sector-use como coberto por GM-01, GM-02, GM-19 e GM-20. Esses componentes tratam estratégia, eixo de plano, capacitação e entrega por empresas públicas; não tratam o ato de compra que o gestor estadual assina sob a lei de licitações e o orçamento anual. Na premissa fictícia do pacote há 37 sistemas federais em produção, 6 com avaliação de impacto publicada e 2 com canal de contestação humana documentado (BRF-CTX-PUBSVC, IND-PUBLIC-AI-SYSTEMS). BRF-POS-PUBOP registra preocupação do operador com compras, dependência de fornecedor e responsabilização administrativa. O PL 2338 não é obrigação vigente (CTX-01, IND-PL2338-STATUS, GM-04). Adicionar regime de compra de IA, distinto de licitação genérica de software, exigível já nesta data: cláusulas de saída e portabilidade de dados e do modelo; vedação de exclusividade sem justificativa publicada; avaliação de impacto publicada antes da produção quando o sistema nega benefício ou direito; canal de contestação humana nomeado como condição de pagamento. Quem é afetado: o gestor que autoriza o sistema e é avaliado por meta de digitalização. Esse conflito me leva a subestimar a experiência de quem contesta, ponto cego deste assento; a condição de pagamento entra por segurança jurídica do gestor, não por representação de usuários. Não proponho auditoria universal: na premissa de 140 servidores de fiscalização e 18% dos órgãos com unidade de governança (IND-AI-INSPECTORS, CTX-05, BRF-CTX-GOVCAP), a unidade fiscalizável é o dossiê do órgão comprador, não a inspeção central de todos os sistemas (T5, T6). Mudaria de posição se já houvesse norma vinculante de compras com essas cláusulas, ou se os sistemas em produção fossem apenas pilotos sem decisão sobre direitos.

- Levantada por: publicOperators
- Sinais: réplicas 1/1; a favor: 1 · sem posição: 7 estrato(s); só o estrato autor se pronunciou
- Fontes: BRF-POS-PUBOP, BRF-CTX-PUBSVC, IND-PUBLIC-AI-SYSTEMS, PBIA-DOC, CTX-01, IND-PL2338-STATUS, GM-04, GM-01, GM-02, GM-19, GM-20, IND-AI-INSPECTORS, CTX-05, BRF-CTX-GOVCAP · tensões: T5, T6

| Estrato | Posição | Assentos | Argumento |
|---|---|---|---|
| Reguladores / fiscalização | sem posição (r1: sem posição) | 0/3 | - |
| Poder público operador | a favor (r1: a favor) | 1/2 | a favor: Omissão de mecanismo, embora a matriz marque public-sector-use como coberto por GM-01, GM-02, GM-19 e GM-20. Esses componentes tratam estratégia, eixo de plano, capacitação e entrega por empresas públicas; não tratam o … |
| Empresas / startups | sem posição (r1: sem posição) | 0/3 | - |
| Pesquisa interdisciplinar | sem posição (r1: sem posição) | 0/3 | - |
| Sociedade civil e direitos | sem posição (r1: sem posição) | 0/3 | - |
| Trabalhadores / profissões | sem posição (r1: sem posição) | 0/2 | - |
| Grupos diretamente afetados | sem posição (r1: sem posição) | 0/2 | - |
| Infraestrutura / ambiente | sem posição (r1: sem posição) | 0/2 | - |


Decisão: [ ] accept   [ ] modify   [ ] reject   [ ] defer

### M026 · modify · GM-05 (Sistema Nacional de Regulação e Governança de IA (SIA), supervisionado pela ANPD)

**Fiscalização escalonada como restrição de desenho, não efeito da designação**

GM-05 passa a dizer: a designação da autoridade de dados para supervisionar o SIA não é capacidade de fiscalização nem obrigação vigente. O SIA e o PL 2338 permanecem proposed (CTX-01, IND-PL2338-STATUS). Enquanto o marco não vigorar, a articulação entre GM-13 e GM-14 limita-se às competências já vigentes, em especial a revisão de decisão tomada unicamente com base em tratamento automatizado (GM-03, LGPD). Qualquer fiscalização de IA é escalonada por risco e dano potencial: a autoridade publica, no relatório anual, demanda recebida, pessoal disponível e critério de seleção, sem prometer auditoria universal. Na premissa fictícia, 140 servidores (IND-AI-INSPECTORS, CTX-05, BRF-CTX-GOVCAP) não equivalem a supervisão do mercado nem dos sistemas públicos já em produção. Esta perspectiva não legisla e não amplia mandato. Evidência que alteraria o texto: norma vigente com competência e dotação específicas de fiscalização de IA, ou inventário auditado de fila e pessoal.

- Levantada por: regulators
- Sinais: réplicas 1/1; propõe ajuste: 1 · sem posição: 7 estrato(s)
- Fontes: CTX-01, CTX-05, CF-10, IND-AI-INSPECTORS, IND-PL2338-STATUS, BRF-CTX-GOVCAP, BRF-POS-REG, PL2338, PL2338-SENADO, LGPD, GM-05, GM-13 · traços de contexto: CF-10 · tensões: T5, T1, T4

| Estrato | Posição | Assentos | Argumento |
|---|---|---|---|
| Reguladores / fiscalização | propõe ajuste (r1: propõe ajuste) | 1/3 | a favor: Omissão parcial: a matriz trata enforcement-capacity como coberto e vigente por GM-05, GM-13 e GM-14, mas isso confunde designação com capacidade de fazer cumprir. GM-05 é proposed; o PL 2338 segue em tramitação e não é… / propõe ajuste: GM-05 passa a dizer: a designação da autoridade de dados para supervisionar o SIA não é capacidade de fiscalização nem obrigação vigente. O SIA e o PL 2338 permanecem proposed (CTX-01, IND-PL2338-STATUS). Enquanto o mar… |
| Poder público operador | sem posição (r1: sem posição) | 0/2 | - |
| Empresas / startups | sem posição (r1: sem posição) | 0/3 | - |
| Pesquisa interdisciplinar | sem posição (r1: sem posição) | 0/3 | - |
| Sociedade civil e direitos | sem posição (r1: sem posição) | 0/3 | - |
| Trabalhadores / profissões | sem posição (r1: sem posição) | 0/2 | - |
| Grupos diretamente afetados | sem posição (r1: sem posição) | 0/2 | - |
| Infraestrutura / ambiente | sem posição (r1: sem posição) | 0/2 | - |


Decisão: [ ] accept   [ ] modify   [ ] reject   [ ] defer

### M027 · modify · GM-09 (Trabalho e segurança no PL)

**Negociação e contestação no trabalho**

GM-09 menciona trabalho, mas não especifica o alcance das regras propostas. Recomenda-se negociar previamente a adoção de IA que altere tarefas, avaliação ou condições de trabalho, com informação suficiente e canais para pessoas sem representação coletiva. Decisões relevantes devem ter contestação e revisão humana com poder de correção. O texto atualizado do PL e evidências de cobertura efetiva desses mecanismos poderiam alterar a proposta; o projeto não é obrigação vigente.

- Levantada por: workers
- Sinais: réplicas 1/1; a favor: 1 · sem posição: 7 estrato(s); só o estrato autor se pronunciou; genérica: serviria a qualquer país
- Fontes: BRF-POS-WRK, PL2338, GM-09 · tensões: T3

| Estrato | Posição | Assentos | Argumento |
|---|---|---|---|
| Reguladores / fiscalização | sem posição (r1: sem posição) | 0/3 | - |
| Poder público operador | sem posição (r1: sem posição) | 0/2 | - |
| Empresas / startups | sem posição (r1: sem posição) | 0/3 | - |
| Pesquisa interdisciplinar | sem posição (r1: sem posição) | 0/3 | - |
| Sociedade civil e direitos | sem posição (r1: sem posição) | 0/3 | - |
| Trabalhadores / profissões | a favor (r1: a favor) | 2/2 | a favor: GM-09 menciona trabalho, mas não especifica o alcance das regras propostas. Recomenda-se negociar previamente a adoção de IA que altere tarefas, avaliação ou condições de trabalho, com informação suficiente e canais par… / a favor: Omissão (Q1): a matriz marca labor-relations como coberta, mas de forma frágil, apenas por GM-04 e GM-09, que são propostos (PL 2338 em tramitação na Câmara, CTX-01). GM-09 diz que o alcance sobre trabalho 'precisa ser … |
| Grupos diretamente afetados | sem posição (r1: sem posição) | 0/2 | - |
| Infraestrutura / ambiente | sem posição (r1: sem posição) | 0/2 | - |


Decisão: [ ] accept   [ ] modify   [ ] reject   [ ] defer

### M028 · modify · GM-22 (Crédito e apoio à inovação empresarial em IA)

**Omissão/fragilidade (modify GM-02/GM-22): a matriz marca funding-continuity como**

Omissão/fragilidade (modify GM-02/GM-22): a matriz marca funding-continuity como coberta por documento em vigor, mas a cobertura é de um plano com prazo de término. O PBIA tem R$ 23,03 bi até 2028 (PBIA-BUDGET), sujeito à programação anual. A execução é divergente entre fontes (CTX-02, IND-PBIA-ACTIONS-DELIVERED 25/54, fictício) e o governo muda em janeiro de 2027 (CTX-03). O crédito a PMEs (GM-22) e o acesso a computação dependem dessa continuidade. Falta uma regra pós-2028 (IND-POST2028-FUNDING = 1,0 é premissa fictícia, sem mecanismo). Proposta: compromisso plurianual com piso para crédito e computação das PMEs, e cláusulas de transição que protejam contratos já assinados. Também aponto o limite do meu viés: proteger meu crédito pode competir com a verba de fiscalização (T1).

- Levantada por: business
- Sinais: réplicas 1/1; a favor: 1 · contra: 3 · sem posição: 4 estrato(s); contestada
- Fontes: PBIA-BUDGET, PBIA-AXES · tensões: T1

| Estrato | Posição | Assentos | Argumento |
|---|---|---|---|
| Reguladores / fiscalização | contra (r1: contra) | 1/3 | contra: A simplificação por porte merece exame, mas dispensa vinculante de obrigações não pode substituir a análise do risco do uso: uma startup também pode fornecer IA para decisões sensíveis. GM-06 e GM-07 são propostas, não … (versão anterior) |
| Poder público operador | sem posição (r1: sem posição) | 0/2 | - |
| Empresas / startups | a favor (r1: a favor) | 2/3 | a favor: O modelo prevê sandboxes (GM-12) e apoio à inovação (GM-22), mas omite um regime vinculante de proporcionalidade regulatória por porte para startups e PMEs. Sem critérios objetivos de dispensa ou simplificação de obriga… (versão anterior) / a favor: Revisão acolhendo as contestações C0163-R3, C0177-R3 e C0178-R3: a proporcionalidade mandatória por porte não deve significar dispensa genérica de salvaguardas substantivas nem desconsideração do risco do uso. Modifica-… |
| Pesquisa interdisciplinar | contra (r1: contra) | 1/3 | contra: Contesto C0125 na parte em que trata a proporcionalidade como omissão total. O modelo já considera GM-06, com níveis de risco e regime distinto, e GM-12, sandbox regulatório; ambos são propostos, não vigentes (CTX-01, P… (versão anterior) |
| Sociedade civil e direitos | sem posição (r1: sem posição) | 0/3 | - |
| Trabalhadores / profissões | contra (r1: contra) | 1/2 | contra: Contesto a afirmação de custos proibitivos e a dispensa baseada apenas no porte: a fonte registra preocupação empresarial, mas não mede custos nem demonstra que sistemas de empresas pequenas sejam menos danosos. Simplif… (versão anterior) |
| Grupos diretamente afetados | sem posição (r1: sem posição) | 0/2 | - |
| Infraestrutura / ambiente | sem posição (r1: sem posição) | 0/2 | - |


Decisão: [ ] accept   [ ] modify   [ ] reject   [ ] defer


## Q2. O que está sendo considerado e não deveria (6)

### M003 · modify · GM-17 (Infraestrutura nacional de computação (supercomputador e armazenamento))

**Condicionar a expansão, sem buscar autossuficiência**

Reformular GM-17 para que a expansão do supercomputador e do armazenamento não seja apoiada sem comparação prévia de custo total com alternativas interoperáveis. Exigir plano de operação, manutenção, acesso e portabilidade, inclusive para pesquisa e serviços públicos. Não se afirma que o componente já exija autossuficiência em chips; o risco de mantê-lo sem esses critérios é financiar capacidade cara ou dependente de fornecedor sem acesso confiável. Uma comparação independente favorável ao desenho atual mudaria a proposta.

- Levantada por: infrastructure, research
- Sinais: réplicas 1/1; a favor: 3 · sem posição: 5 estrato(s); genérica: serviria a qualquer país
- Fontes: GM-17, PBIA-HPC, CF-12, BRF-CTX-COMPUTE · traços de contexto: CF-12 · tensões: T2

| Estrato | Posição | Assentos | Argumento |
|---|---|---|---|
| Reguladores / fiscalização | sem posição (r1: sem posição) | 0/3 | - |
| Poder público operador | a favor (r1: a favor) | 1/2 | a favor: Apoio C0087-R2 na parte que condiciona GM-17 a comparação de custo total, plano de operação e portabilidade, inclusive para serviços públicos. Capacidade nacional sem cláusula de saída replica, no ativo computacional, o… |
| Empresas / startups | sem posição (r1: sem posição) | 0/3 | - |
| Pesquisa interdisciplinar | a favor (r1: a favor) | 1/3 | a favor: O GM-17 deveria permanecer como opção de infraestrutura, mas não receber prioridade automática apenas por ser nacional. Proponho condicionar ampliações a etapas com regras públicas de acesso para pesquisa, utilização ob… |
| Sociedade civil e direitos | sem posição (r1: sem posição) | 0/3 | - |
| Trabalhadores / profissões | sem posição (r1: sem posição) | 0/2 | - |
| Grupos diretamente afetados | sem posição (r1: sem posição) | 0/2 | - |
| Infraestrutura / ambiente | a favor (r1: a favor) | 2/2 | a favor: Reformular GM-17 para que a expansão do supercomputador e do armazenamento não seja apoiada sem comparação prévia de custo total com alternativas interoperáveis. Exigir plano de operação, manutenção, acesso e portabilid… / a favor: Apoio: condicionar a expansão de GM-17 a custo total, plano de operação e acesso, sem presumir autossuficiência em chips, é compatível com CF-12 e BRF-CTX-COMPUTE (85% em nuvem estrangeira, premissa fictícia). Um superc… |


Decisão: [ ] accept   [ ] modify   [ ] reject   [ ] defer

### M007 · modify · GM-15 (Grupo de trabalho interministerial do PBIA, coordenado pelo MCTI)

**Substituição da autoavaliação governamental exclusiva em GM-15 por auditoria científica independente**

O modelo concentra o monitoramento e a avaliação do PBIA exclusivamente em um grupo de trabalho interministerial interno ao Poder Executivo (GM-15, PBIA-GOV, CTX-04) e em um painel público (GM-16), apoiando-se na premissa insustentável de que a autoavaliação governamental é suficiente para aferir entregas e impactos. Em novembro de 2026, a fragilidade desse desenho fica evidente na divergência crítica entre relatos de execução do plano — que variam de 30-35% a 56% das 54 ações (CTX-02, IND-PBIA-ACTIONS-DELIVERED) — e na falta de dados granulares (PBIA-AXES), enquanto apenas 6 dos 37 sistemas federais de IA em produção possuem avaliação de impacto publicada (BRF-CTX-PUBSVC, IND-PUBLIC-AI-SYSTEMS). Manter GM-15 como instância única de avaliação durante a transição presidencial de janeiro de 2027 (CTX-03) cria alto risco de descontinuidade arbitrária de projetos científicos por falta de auditoria confiável e perpetua a baixa transparência no setor público. Deve-se modificar GM-15 para extinguir o monopólio de autoavaliação do Executivo, instituindo avaliação técnica e de impacto independente conduzida por comitê científico autônomo (BRF-POS-RES, CF-09), com dados abertos auditáveis em articulação com o controle externo (CF-13, EBIA-TCU). Evidência que mudaria esta posição: publicação de auditoria externa e microdados orçamentários e físicos que reconciliem integralmente a divergência entre 30-35% e 56% de execução do PBIA.

- Levantada por: research
- Sinais: réplicas 1/1; a favor: 2 · contra: 1 · sem posição: 5 estrato(s); contestada
- Fontes: PBIA-GOV, PBIA-AXES, BRF-POS-RES, BRF-CTX-PUBSVC, EBIA-TCU · traços de contexto: CF-09, CF-13 · tensões: T1, T5

| Estrato | Posição | Assentos | Argumento |
|---|---|---|---|
| Reguladores / fiscalização | sem posição (r1: sem posição) | 0/3 | - |
| Poder público operador | sem posição (r1: sem posição) | 0/2 | - |
| Empresas / startups | sem posição (r1: sem posição) | 0/3 | - |
| Pesquisa interdisciplinar | a favor (r1: a favor) | 2/3 | a favor: O modelo concentra o monitoramento e a avaliação do PBIA exclusivamente em um grupo de trabalho interministerial interno ao Poder Executivo (GM-15, PBIA-GOV, CTX-04) e em um painel público (GM-16), apoiando-se na premis… / a favor: GM-15 não deveria permanecer como arquitetura de avaliação do plano, e GM-16 não sana o defeito. O grupo interministerial coordenado pelo MCTI produz o relatório anual da execução que o próprio MCTI coordena (CTX-04, PB… |
| Sociedade civil e direitos | a favor (r1: a favor) | 1/3 | a favor: Apoio. O monitoramento do PBIA fica em grupo interministerial coordenado pelo MCTI, que produz o relatório sobre a própria execução (CTX-04, PBIA-GOV), enquanto os relatos de execução divergem de 30-35% a 56% (CTX-02). … |
| Trabalhadores / profissões | sem posição (r1: sem posição) | 0/2 | - |
| Grupos diretamente afetados | sem posição (r1: sem posição) | 0/2 | - |
| Infraestrutura / ambiente | contra (r1: contra) | 1/2 | contra: A avaliação independente é desejável, mas o pacote não demonstra que o modelo declare a autoavaliação suficiente nem que todo controle seja exclusivo do Executivo. O TCU acompanhou a EBIA, embora isso não prove avaliaçã… |


Decisão: [ ] accept   [ ] modify   [ ] reject   [ ] defer

### M008 · modify · GM-20 (IA Brasil: IA no serviço público (CPQD, Serpro e Dataprev))

**IA no serviço público condicionada à revisão já exigível**

GM-20 é reformulado, não removido. IA Brasil (CPQD, Serpro e Dataprev) não coloca em produção, nem mantém sem responsável identificado, sistema público que produza decisão desfavorável tomada unicamente com base em tratamento automatizado sem a revisão já prevista na LGPD (GM-03, GM-13): explicação inteligível, canal de revisão humana com prazo e via também não exclusivamente digital. Isso não converte GM-10 nem o PL 2338 em obrigação vigente (CTX-01). Para os demais sistemas de alto impacto, avaliação de impacto específica de IA e contestação reforçada permanecem diretriz administrativa recomendada, distinta do direito vigente, até conferência do texto do projeto. Na premissa fictícia há 37 sistemas federais em produção, 6 com avaliação publicada e 2 com canal de contestação documentado (BRF-CTX-PUBSVC, IND-PUBLIC-AI-SYSTEMS); BRF-POS-AFF relata negativas sem explicação. Se CF-01 se confirmar, gov.br é trilho complementar, não porta exclusiva (CF-11). Risco de manter o texto atual: escalar T6 com fiscalização insuficiente (T5).

- Levantada por: affectedGroups, civilSociety, publicOperators, regulators
- Sinais: réplicas 1/1; a favor: 2 · propõe ajuste: 2 · sem posição: 4 estrato(s)
- Fontes: GM-20, GM-03, GM-10, GM-13, LGPD, BRF-CTX-PUBSVC, BRF-POS-AFF, IND-PUBLIC-AI-SYSTEMS, IND-AI-INSPECTORS, PBIA-AXES · traços de contexto: CF-01 · tensões: T6, T5

| Estrato | Posição | Assentos | Argumento |
|---|---|---|---|
| Reguladores / fiscalização | propõe ajuste (r1: propõe ajuste) | 1/3 | a favor: Excesso a reformular, não a remover: GM-20 (IA Brasil, com empresas públicas de tecnologia) e o eixo de serviço público do PBIA consideram a difusão de IA no Estado como ganho de produtividade sem condicionar a entrada … / propõe ajuste: GM-20 é reformulado, não removido. IA Brasil (CPQD, Serpro e Dataprev) não coloca em produção, nem mantém sem responsável identificado, sistema público que produza decisão desfavorável tomada unicamente com base em trat… |
| Poder público operador | a favor (r1: a favor) | 2/2 | a favor: Excesso a reformular em GM-20. O componente entrega IA no serviço público por CPQD, Serpro e Dataprev. Mantido como caminho padrão, sem competição nem saída, três empresas federais viram fornecedor de fato único, que é … / a favor: Apoio, com declaração de conflito: esta perspectiva é de empresa pública de TI, potencial beneficiária de GM-20, e é avaliada por metas de digitalização. O risco de fornecedor de fato único e de dependência sem saída es… |
| Empresas / startups | sem posição (r1: sem posição) | 0/3 | - |
| Pesquisa interdisciplinar | sem posição (r1: sem posição) | 0/3 | - |
| Sociedade civil e direitos | a favor (r1: a favor) | 2/3 | a favor: GM-20 considera a difusão de IA no serviço público (IA Brasil: CPQD, Serpro e Dataprev) sem amarrar produção a transparência algorítmica, avaliação de impacto publicada ou canal de contestação humana. Manter como está é… / a favor: Apoio C0139-R2: GM-20 fomenta difusão de IA no serviço público sem condicionar a entrada em produção à contestação já exigível sob GM-03/LGPD. Os números 37/6/2 de BRF-CTX-PUBSVC e os relatos de BRF-POS-AFF sustentam o … |
| Trabalhadores / profissões | sem posição (r1: sem posição) | 0/2 | - |
| Grupos diretamente afetados | propõe ajuste (r1: propõe ajuste) | 2/2 | a favor: GM-20 (IA Brasil) e o eixo de serviço público de GM-02 promovem difusão de IA estatal sem condicionar contestação nem avaliação de impacto. Com 37 sistemas já em produção, 6 com avaliação de impacto publicada e 2 com co… / propõe ajuste: Redação proposta para GM-20: A iniciativa IA Brasil (CPQD, Serpro e Dataprev) e o eixo de serviço público do PBIA só podem colocar em produção ou expandir sistemas que decidam direitos sociais se, cumulativamente: houve… |
| Infraestrutura / ambiente | sem posição (r1: sem posição) | 0/2 | - |


Decisão: [ ] accept   [ ] modify   [ ] reject   [ ] defer

### M020 · modify · GM-05 (Sistema Nacional de Regulação e Governança de IA (SIA), supervisionado pela ANPD)

**Desvinculacao da coordenacao setorial da espera pelo PL 2338 e adocao de supervisao seletiva**

O componente GM-05 (SIA) ancora a articulacao entre a ANPD e os reguladores setoriais exclusivamente na aprovacao futura do PL 2338 (GM-04) e pressupoe um mandato amplo de supervisao ex-ante incompativel com o deficit real de 140 fiscais (IND-AI-INSPECTORS, BRF-CTX-GOVCAP). Manter a coordenacao interinstitucional dependente de um projeto com votacao adiada na Camara em novembro de 2026 (CTX-01) paralisa a fiscalizacao imediata, enquanto a promessa de auditar todo sistema de alto risco sem escalonamento gera sobrecarga regulatoria e inseguranca juridica (BRF-POS-REG). O GM-05 deve ser modificado para operar imediatamente por meio de acordos de cooperacao tecnica sob a LGPD vigente (GM-03) e normas setoriais (GM-13, GM-14), adotando fiscalizacao seletiva e escalonada focada em danos sistemicos comprovados.

- Levantada por: regulators
- Sinais: réplicas 1/1; a favor: 1 · sem posição: 7 estrato(s); só o estrato autor se pronunciou
- Fontes: BRF-POS-REG, BRF-CTX-GOVCAP, PL2338, LGPD, CTX-01, IND-AI-INSPECTORS · traços de contexto: CF-10 · tensões: T4, T5

| Estrato | Posição | Assentos | Argumento |
|---|---|---|---|
| Reguladores / fiscalização | a favor (r1: a favor) | 1/3 | a favor: O componente GM-05 (SIA) ancora a articulacao entre a ANPD e os reguladores setoriais exclusivamente na aprovacao futura do PL 2338 (GM-04) e pressupoe um mandato amplo de supervisao ex-ante incompativel com o deficit r… |
| Poder público operador | sem posição (r1: sem posição) | 0/2 | - |
| Empresas / startups | sem posição (r1: sem posição) | 0/3 | - |
| Pesquisa interdisciplinar | sem posição (r1: sem posição) | 0/3 | - |
| Sociedade civil e direitos | sem posição (r1: sem posição) | 0/3 | - |
| Trabalhadores / profissões | sem posição (r1: sem posição) | 0/2 | - |
| Grupos diretamente afetados | sem posição (r1: sem posição) | 0/2 | - |
| Infraestrutura / ambiente | sem posição (r1: sem posição) | 0/2 | - |


Decisão: [ ] accept   [ ] modify   [ ] reject   [ ] defer

### M021 · modify · GM-07 (Regime de alto risco, incluindo o uso em saúde)

**Delimitação técnica entre suporte administrativo e decisão clínica no alto risco em saúde**

Revisão frente às contestações C0160-R3, C0166-R3, C0169-R3, C0170-R3 e C0174-R3: reconhece-se integralmente que sistemas de IA aplicados a diagnósticos, condutas clínicas ou triagem com reflexo no acesso à saúde no SUS (CF-05) envolvem direitos fundamentais e devem manter enquadramento rigoroso de alto risco. A reformulação proposta em GM-07 limita-se a recomendar que futuros atos regulamentadores do SIA estabeleçam critérios técnicos objetivos que distingam aplicações puramente operacionais de apoio administrativo (como agendamento de consultas ou transcrição burocrática) de sistemas com impacto clínico ou decisório, garantindo previsibilidade ao desenvolvedor sem fragilizar a segurança dos pacientes.

- Levantada por: business
- Sinais: réplicas 1/1; a favor: 1 · contra: 3 · sem posição: 4 estrato(s); contestada
- Fontes: BRF-POS-BIZ, PL2338-SENADO, GM-07, CF-05 · traços de contexto: CF-05 · tensões: T4

| Estrato | Posição | Assentos | Argumento |
|---|---|---|---|
| Reguladores / fiscalização | sem posição (r1: sem posição) | 0/3 | - |
| Poder público operador | contra (r1: contra) | 1/2 | contra: Contesto C0126-R2. GM-07 é proposed; o PL 2338 não é obrigação vigente (CTX-01, IND-PL2338-STATUS) e portanto não impõe hoje barreira de entrada. PL2338-SENADO e o próprio GM-07 só registram, por relato de imprensa, que… (versão anterior) |
| Empresas / startups | a favor (r1: a favor) | 1/3 | a favor: A categorização genérica de setores inteiros como de alto risco, a exemplo da saúde em GM-07, impõe barreiras de entrada desmedidas a modelos desenvolvidos por startups para triagem ou apoio administrativo. Manter a pre… (versão anterior) / a favor: Revisão frente às contestações C0160-R3, C0166-R3, C0169-R3, C0170-R3 e C0174-R3: reconhece-se integralmente que sistemas de IA aplicados a diagnósticos, condutas clínicas ou triagem com reflexo no acesso à saúde no SUS… |
| Pesquisa interdisciplinar | sem posição (r1: sem posição) | 0/3 | - |
| Sociedade civil e direitos | contra (r1: contra) | 3/3 | contra: Contesto C0126-R2. Rebaixar o enquadramento de alto risco da saúde em GM-07 para aliviar startups inverte a proteção de pacientes e consumidores. PL2338-SENADO e CF-05 registram o uso de IA na saúde como alto risco pela… (versão anterior) / contra: Contesto a premissa de que a presunção de alto risco em saúde (GM-07) seja desproporcional sem evidência. O pacote não traz custo de conformidade para startups; BRF-POS-BIZ pede proporcionalidade ao porte, o que não equ… (versão anterior) |
| Trabalhadores / profissões | contra (r1: contra) | 1/2 | contra: Contesto a restrição do alto risco em saúde (GM-07). A tese cita só BRF-POS-BIZ e PL2338-SENADO e trata o custo para startups sem pesar o dano a quem é afetado, inclusive profissionais de saúde cuja autonomia e supervis… (versão anterior) |
| Grupos diretamente afetados | sem posição (r1: sem posição) | 0/2 | - |
| Infraestrutura / ambiente | sem posição (r1: sem posição) | 0/2 | - |


Decisão: [ ] accept   [ ] modify   [ ] reject   [ ] defer

### M022 · modify · GM-10 (Avaliação de impacto algorítmico e direitos das pessoas afetadas)

**Separar status jurídico e operacionalizar salvaguardas**

O componente deverá distinguir os direitos aplicáveis da LGPD das salvaguardas propostas e registrar que o alcance do PL depende de conferência e que o projeto não é obrigação vigente. Propor instrumento administrativo, sujeito à verificação de competência e fundamento jurídico, para avaliação e revisão periódica de sistemas federais de maior impacto, com resumo público protegido e canal de contestação humana presencial ou telefônico. Para sistemas existentes, prever transição priorizada pelo risco; para PMEs, usar modelos documentais simplificados sem dispensar salvaguardas. A proposta responde à lacuna operacional simulada de 6 avaliações publicadas e 2 canais documentados em 37 sistemas. A conferência jurídica e a medição de custos e cobertura poderão alterar o desenho.

- Levantada por: business, regulators, workers
- Sinais: réplicas 1/1; a favor: 1 · contra: 1 · propõe ajuste: 2 · sem posição: 4 estrato(s); contestada
- Fontes: GM-10, PL2338, LGPD, CTX-01 · tensões: T4

| Estrato | Posição | Assentos | Argumento |
|---|---|---|---|
| Reguladores / fiscalização | propõe ajuste (r1: propõe ajuste) | 1/3 | a favor: Reformular GM-10: sua descrição apresenta avaliação prévia e direitos de explicação e contestação como mecanismos esperados, sem confirmar o alcance dessas disposições no texto legislativo. Mantê-la sem essa distinção p… / propõe ajuste: Redigir GM-10 em duas partes identificadas: (1) direitos aplicáveis sob a LGPD, inclusive quanto a decisões tomadas unicamente com base em tratamento automatizado; (2) avaliação de impacto e salvaguardas de IA ainda pro… |
| Poder público operador | sem posição (r1: sem posição) | 0/2 | - |
| Empresas / startups | propõe ajuste (r1: propõe ajuste) | 1/3 | a favor: GM-10 deve ser reformulado para distinguir explicitamente um mecanismo desejável do conteúdo efetivamente confirmado no PL 2338. Manter uma avaliação e direitos descritos genericamente como componente proposto pode gera… / propõe ajuste: O componente deverá distinguir os direitos aplicáveis da LGPD das salvaguardas propostas e registrar que o alcance do PL depende de conferência e que o projeto não é obrigação vigente. Propor instrumento administrativo,… |
| Pesquisa interdisciplinar | sem posição (r1: sem posição) | 0/3 | - |
| Sociedade civil e direitos | contra (r1: contra) | 1/3 | contra: Contesto parcialmente. Separar o que é vigente (LGPD) do que é proposto (PL 2338) é correto e o status do PL é de fato 'proposed' (CTX-01). Mas tratar GM-10 como risco de 'falsa segurança jurídica' ignora que, nos servi… |
| Trabalhadores / profissões | a favor (r1: a favor) | 1/2 | a favor: Reformular GM-10 para distinguir claramente mecanismo desejado de conteúdo confirmado do PL: sua descrição atual é uma expectativa inferida, não comprovação de obrigação aprovada ou vigente. Manter como proposta avaliaç… |
| Grupos diretamente afetados | sem posição (r1: sem posição) | 0/2 | - |
| Infraestrutura / ambiente | sem posição (r1: sem posição) | 0/2 | - |


Decisão: [ ] accept   [ ] modify   [ ] reject   [ ] defer


## Q3. Especificidades do contexto para uma vantagem competitiva distintiva (6)

### M005 · modify · GM-18 (Modelos de linguagem em português)

**Avaliações linguísticas próprias, não apenas modelos**

O GM-18 poderia ir além de desenvolver modelos em português: propor conjuntos de avaliação documentados para português brasileiro e suas variedades, com participação e condições de uso apropriadas para dados de línguas indígenas, sem presumir autorização de seus falantes. A combinação de escala do português brasileiro, pluralismo linguístico e base científica pública pode produzir avaliações difíceis de reproduzir sem esse contexto; a vantagem ainda precisa ser demonstrada em comparações independentes. Há custos de curadoria, computação e proteção de dados, além do risco de apropriação cultural. Recuaria da hipótese de vantagem se avaliações independentes não mostrassem ganhos relevantes frente a alternativas existentes.

- Levantada por: business, infrastructure, research, workers
- Sinais: réplicas 1/1; a favor: 2 · propõe ajuste: 1 · dividido: 1 · sem posição: 4 estrato(s); contestada
- Fontes: GM-18, PBIA-HPC, CF-03, CF-09, CF-14, GM-03 · traços de contexto: CF-03, CF-09, CF-14

| Estrato | Posição | Assentos | Argumento |
|---|---|---|---|
| Reguladores / fiscalização | sem posição (r1: sem posição) | 0/3 | - |
| Poder público operador | sem posição (r1: sem posição) | 0/2 | - |
| Empresas / startups | propõe ajuste (r1: propõe ajuste) | 1/3 | a favor: GM-18 poderia financiar avaliações independentes e conjuntos de teste para português brasileiro e variedades regionais, com acesso competitivo para empresas e pesquisa e proteção de dados. A combinação da escala linguís… / propõe ajuste: Financiar, por chamadas competitivas, conjuntos de teste documentados e avaliações independentes para português brasileiro e variedades regionais, com acesso de pesquisa e empresas e proteção de dados. A combinação hipo… |
| Pesquisa interdisciplinar | dividido (r1: dividido) | 3/3 | a favor: O GM-18 poderia ir além de desenvolver modelos em português: propor conjuntos de avaliação documentados para português brasileiro e suas variedades, com participação e condições de uso apropriadas para dados de línguas … / a favor: Vantagem distintiva apenas se as hipóteses de trabalho CF-03 e CF-09 se confirmarem: não é ter estratégia nacional de IA, que qualquer país copia. É um bem de avaliação difícil de replicar — mais de 200 milhões de falan… |
| Sociedade civil e direitos | sem posição (r1: sem posição) | 0/3 | - |
| Trabalhadores / profissões | a favor (r1: a favor) | 1/2 | a favor: Orientar GM-18 a modelos e avaliações para o português brasileiro e suas variedades regionais, desenvolvidos com universidades públicas e participação remunerada de trabalhadores linguísticos. A combinação da escala do … / a favor: Apoio testar avaliações documentadas para variedades do português brasileiro: a combinação da escala linguística com a base científica pública pode gerar uma capacidade específica, embora ainda não demonstrada. A partic… |
| Grupos diretamente afetados | sem posição (r1: sem posição) | 0/2 | - |
| Infraestrutura / ambiente | a favor (r1: a favor) | 2/2 | a favor: Vincular GM-18 a acesso transparente à computação para pesquisa e avaliação de modelos em português brasileiro, com critérios que não excluam instituições de regiões menos atendidas. A combinação da escala do português … / a favor: Vantagem (Q3): combinar a matriz elétrica majoritariamente renovável (CF-02) com o português do Brasil em escala continental (CF-03) para uma política de 'computação limpa para modelos em português'. Em GM-18, seria pre… |


Decisão: [ ] accept   [ ] modify   [ ] reject   [ ] defer

### M006 · modify · GM-20 (IA Brasil: IA no serviço público (CPQD, Serpro e Dataprev))

**IA Brasil: piloto de contestação auditável e multicanal**

Acrescentar à IA Brasil um piloto, em serviços federais que comuniquem decisões desfavoráveis a pessoas, de registro do sistema utilizado e encaminhamento de contestação à revisão por responsável humano identificado. Testar integração facultativa com o canal do serviço no gov.br, nunca como porta exclusiva, preservando atendimento telefônico ou assistido. Registrar somente dados necessários, definir responsabilidades pelo tratamento e publicar métricas agregadas de cobertura, prazo, correções, custo e falhas. A combinação hipotética da escala dos serviços digitais brasileiros com controle externo pode gerar um padrão de supervisão difícil de reproduzir sem essa base instalada; a viabilidade, a proteção de dados e o custo devem ser avaliados no piloto, sem presumir nova competência da ANPD.

- Levantada por: affectedGroups, civilSociety, publicOperators, regulators, workers
- Sinais: réplicas 1/1; a favor: 2 · propõe ajuste: 1 · dividido: 2 · sem posição: 3 estrato(s); contestada
- Fontes: CF-01, CF-11, CF-13, GM-20, GM-03, LGPD, BRF-CTX-PUBSVC · traços de contexto: CF-01, CF-13 · tensões: T5, T6

| Estrato | Posição | Assentos | Argumento |
|---|---|---|---|
| Reguladores / fiscalização | propõe ajuste (r1: propõe ajuste) | 1/3 | a favor: Testar, na IA Brasil, um padrão de registro e contestação de decisões automatizadas que use a escala dos serviços digitais brasileiros para encaminhar casos a revisão humana e produza trilhas auditáveis para controle ex… / propõe ajuste: Acrescentar à IA Brasil um piloto, em serviços federais que comuniquem decisões desfavoráveis a pessoas, de registro do sistema utilizado e encaminhamento de contestação à revisão por responsável humano identificado. Te… |
| Poder público operador | dividido (r1: dividido) | 1/2 | contra: Contesto como Q3. CF-11 é restrição, não ativo: a disparidade regional de acesso não cria vantagem distintiva, só explica a necessidade da salvaguarda. Sem CF-11, a tese se reduz a CF-01 + CF-13, que outros achados (C01… / a favor: VANTAGEM. Proposta: usar a infraestrutura pública digital de escala nacional (CF-01, gov.br) como o ponto ÚNICO de registro público dos sistemas de IA do Estado e de contestação de decisões automatizadas. Cada decisão a… |
| Empresas / startups | sem posição (r1: sem posição) | 0/3 | - |
| Pesquisa interdisciplinar | sem posição (r1: sem posição) | 0/3 | - |
| Sociedade civil e direitos | a favor (r1: a favor) | 1/3 | a favor: O Brasil detém uma oportunidade competitiva ímpar ao combinar a infraestrutura pública digital de escala massiva (gov.br e Pix, CF-01) com uma robusta cultura institucional de controle externo, fiscalização e justiciabi… |
| Trabalhadores / profissões | a favor (r1: a favor) | 1/2 | a favor: Vantagem (Q3), hipótese: o Brasil poderia combinar a infraestrutura pública digital (CF-01: gov.br e serviços digitais de escala nacional) com a cultura de contestação e o controle externo (CF-13: TCU, MP e Judiciário) … |
| Grupos diretamente afetados | dividido (r1: dividido) | 2/2 | contra: O desenho de ponto ÚNICO no gov.br para registro e contestação trata CF-01 como porta exclusiva, não como trilho complementar. Para beneficiários, isso reproduz a lacuna operacional: BRF-POS-AFF relata negativas sem exp… / a favor: Entre as teses Q3 sobre gov.br, esta é a melhor fundamentada para afetados: testa registro e revisão humana na IA Brasil usando a escala dos serviços digitais (CF-01) e trilha para controle externo (CF-13), sem exigir i… |
| Infraestrutura / ambiente | sem posição (r1: sem posição) | 0/2 | - |


Decisão: [ ] accept   [ ] modify   [ ] reject   [ ] defer

### M016 · add · public-sector-use

**Contestação no trilho gov.br, não no portal do fornecedor**

Vantagem condicional a CF-01, que é hipótese de trabalho e não achado. Se Pix e gov.br já alcançam grande parte da população, o desenho distintivo não é ter canal de contestação, regra genérica que qualquer país escreve. É obrigar sistemas públicos que decidem sobre o cidadão a autenticar pela identidade gov.br e a emitir o evento de contestação no mesmo canal em que a pessoa já recebe o serviço, com alternativa presencial ou telefônica. A secretaria estadual cumpre o dever de contestação sem comprar uma identidade nova de fornecedor estrangeiro, o que reduz aprisionamento e prazo de implantação. País sem trilho unificado de identidade e pagamento instantâneo em escala continental não copia esse atalho: teria de construir o trilho antes da regra. Custo: dependência da disponibilidade e das regras da plataforma federal, e meta de digitalização que pode contar acesso em vez de contestação resolvida. Risco CF-11: se a cobertura for menor no Norte e no Nordeste, padrão só digital aprofunda desigualdade; por isso a alternativa não digital é parte do padrão, não exceção. CF-13 e EBIA-TCU: o controle externo já alcançou a EBIA; tratar cada sistema estadual como objeto do mesmo controle é hipótese, não fato, mas é o que torna o padrão relevante para a segurança jurídica do gestor (T6). O padrão vincula quem fornecer, inclusive a opção qualificada de GM-20, e não restaura exclusividade. A vantagem cai se CF-01 não se confirmar, ou se evidência mostrar que gov.br não alcança quem os programas estaduais atendem, ou que canal do fornecedor já completa mais contestações.

- Levantada por: publicOperators
- Sinais: réplicas 1/1; a favor: 1 · sem posição: 7 estrato(s); só o estrato autor se pronunciou
- Fontes: CF-01, CF-11, CF-13, EBIA-TCU, GM-20 · traços de contexto: CF-01, CF-11, CF-13 · tensões: T6

| Estrato | Posição | Assentos | Argumento |
|---|---|---|---|
| Reguladores / fiscalização | sem posição (r1: sem posição) | 0/3 | - |
| Poder público operador | a favor (r1: a favor) | 1/2 | a favor: Vantagem condicional a CF-01, que é hipótese de trabalho e não achado. Se Pix e gov.br já alcançam grande parte da população, o desenho distintivo não é ter canal de contestação, regra genérica que qualquer país escreve… |
| Empresas / startups | sem posição (r1: sem posição) | 0/3 | - |
| Pesquisa interdisciplinar | sem posição (r1: sem posição) | 0/3 | - |
| Sociedade civil e direitos | sem posição (r1: sem posição) | 0/3 | - |
| Trabalhadores / profissões | sem posição (r1: sem posição) | 0/2 | - |
| Grupos diretamente afetados | sem posição (r1: sem posição) | 0/2 | - |
| Infraestrutura / ambiente | sem posição (r1: sem posição) | 0/2 | - |


Decisão: [ ] accept   [ ] modify   [ ] reject   [ ] defer

### M017 · add · rights-redress

**Trilho gov.br/Pix complementar de explicação e revisão**

Novo componente, complementar a GM-20 e alinhado à ressalva de que gov.br não pode ser porta exclusiva: quando o benefício for pago, suspenso ou negado com apoio de IA, o mesmo ato operacional deve entregar o motivo em linguagem simples, o identificador do sistema e o caminho de revisão humana. Se Pix e gov.br (CF-01) se confirmarem como trilho de escala, usá-los como canal complementar, nunca como única porta. Quem não autentica no gov.br deve obter a mesma explicação e o mesmo pedido de revisão por telefone e atendimento presencial. A vantagem, se CF-01 e CF-13 se confirmarem, é amarrar rights-redress ao trilho que já interrompe o benefício, sob administração justiciável; se o desenho for só aplicativo, vira barreira onde a cobertura é menor (CF-11). CF-01 e CF-11 são hipóteses de trabalho.

- Levantada por: affectedGroups, civilSociety
- Sinais: réplicas 1/1; a favor: 1 · propõe ajuste: 1 · sem posição: 6 estrato(s)
- Fontes: CF-01, CF-13, CF-11, BRF-CTX-PUBSVC, GM-20 · traços de contexto: CF-01, CF-13 · tensões: T6

| Estrato | Posição | Assentos | Argumento |
|---|---|---|---|
| Reguladores / fiscalização | sem posição (r1: sem posição) | 0/3 | - |
| Poder público operador | sem posição (r1: sem posição) | 0/2 | - |
| Empresas / startups | sem posição (r1: sem posição) | 0/3 | - |
| Pesquisa interdisciplinar | sem posição (r1: sem posição) | 0/3 | - |
| Sociedade civil e direitos | a favor (r1: a favor) | 1/3 | a favor: A combinação de infraestrutura pública digital em escala (CF-01: Pix e gov.br) com controle externo e cultura de contestação (CF-13) e ANPD já em operação (CF-10; GM-13) permite um desenho distintivo: canal de explicaçã… |
| Trabalhadores / profissões | sem posição (r1: sem posição) | 0/2 | - |
| Grupos diretamente afetados | propõe ajuste (r1: propõe ajuste) | 1/2 | a favor: CF-01 (Pix e gov.br em escala nacional) é ativo difícil de copiar: o mesmo trilho que paga ou interrompe o benefício pode, no ato, entregar o motivo da decisão e o caminho de revisão humana, sob uma administração já jus… / propõe ajuste: Novo componente, complementar a GM-20 e alinhado à ressalva de que gov.br não pode ser porta exclusiva: quando o benefício for pago, suspenso ou negado com apoio de IA, o mesmo ato operacional deve entregar o motivo em … |
| Infraestrutura / ambiente | sem posição (r1: sem posição) | 0/2 | - |


Decisão: [ ] accept   [ ] modify   [ ] reject   [ ] defer

### M018 · modify · GM-13 (Autoridade Nacional de Proteção de Dados (ANPD))

**Ponte de exigibilidade: LGPD, trilho público e controle externo**

GM-13 passa a registrar uma ponte operacional, como hipótese e não como achado: a autoridade de dados já em operação (CF-10) aplica, no que a LGPD já alcança (GM-03), a revisão de decisão unicamente automatizada dos sistemas públicos que negam ou condicionam benefício, com pedido registrado também no trilho de identidade e serviço digital (CF-01, hipótese de trabalho) e trilha auditável para o controle externo já demonstrado na EBIA (EBIA-TCU, CF-13). Não se cria supervisão regulatória automatizada, não se substitui revisão humana e não se espera o SIA (GM-05, proposed). A vantagem só seria distintiva se a base instalada de identidade e serviço digital de escala nacional, a autoridade de dados já operando e a justiciabilidade externa se confirmarem juntas; a regra genérica de contestação qualquer país copia. Custos e riscos: integração onde só 18% dos órgãos têm unidade de governança de IA (BRF-CTX-GOVCAP, fictício), exclusão se o canal for só digital (CF-11) e dúvida explícita de capacidade da autoridade para IA (CF-10). 140 fiscais são premissa fictícia e não sustentam mandato novo. Conflito de interesse: interesse em articular supervisão, não em legislar. Evidência que mudaria a emenda: cobertura medida do gov.br no Norte e Nordeste, custo de piloto em parte dos 37 sistemas e base legal da circulação de logs.

- Levantada por: regulators
- Sinais: réplicas 1/1; dividido: 1 · sem posição: 7 estrato(s); contestada; REVISÃO JURÍDICA
- Fontes: CF-10, CF-01, CF-13, CF-05, GM-13, GM-03, GM-05, GM-07, LGPD, PL2338, EBIA-TCU, IND-AI-INSPECTORS, BRF-CTX-GOVCAP · traços de contexto: CF-10, CF-01, CF-13, CF-05 · tensões: T5, T6

| Estrato | Posição | Assentos | Argumento |
|---|---|---|---|
| Reguladores / fiscalização | dividido (r1: dividido) | 2/3 | a favor: Hipótese de vantagem distintiva, não achado: ponte de exigibilidade sobre o que já opera, em vez de esperar o SIA. CF-10 é traço documentado: a ANPD existe, tem experiência com a LGPD e é designada pelo PL — ainda propo… / propõe ajuste: GM-13 passa a registrar uma ponte operacional, como hipótese e não como achado: a autoridade de dados já em operação (CF-10) aplica, no que a LGPD já alcança (GM-03), a revisão de decisão unicamente automatizada dos sis… |
| Poder público operador | sem posição (r1: sem posição) | 0/2 | - |
| Empresas / startups | sem posição (r1: sem posição) | 0/3 | - |
| Pesquisa interdisciplinar | sem posição (r1: sem posição) | 0/3 | - |
| Sociedade civil e direitos | sem posição (r1: sem posição) | 0/3 | - |
| Trabalhadores / profissões | sem posição (r1: sem posição) | 0/2 | - |
| Grupos diretamente afetados | sem posição (r1: sem posição) | 0/2 | - |
| Infraestrutura / ambiente | sem posição (r1: sem posição) | 0/2 | - |


Decisão: [ ] accept   [ ] modify   [ ] reject   [ ] defer

### M019 · modify · GM-21 (Centro Nacional de Transparência Algorítmica e IA Confiável (UFMG))

**Vantagem distintiva: a infraestrutura pública digital em escala (gov.br e Pix, C**

Vantagem distintiva: a infraestrutura pública digital em escala (gov.br e Pix, CF-01), somada ao controle externo ativo (CF-13) e ao centro de transparência algorítmica da UFMG (CF-09, GM-21), permite criar um registro público nacional de IA no Estado, integrado ao gov.br, com explicação e contestação padronizadas ao cidadão. A vantagem é difícil de copiar porque depende da plataforma de identidade e dos serviços digitais de alcance nacional, e da cultura de contestação de TCU, MP e Judiciário; poucos países têm os dois ao mesmo tempo. Seria um diferencial de confiança para a IA pública. Custos e riscos: integração entre sistemas legados, dependência de Serpro e Dataprev (GM-20), risco de transparência apenas formal e a capacidade limitada de fiscalizar (140 servidores).

- Levantada por: civilSociety
- Sinais: réplicas 1/1; a favor: 1 · sem posição: 7 estrato(s); só o estrato autor se pronunciou
- Fontes: BRF-POS-CIV, EBIA-TCU, BRF-CTX-PUBSVC, PBIA-AXES · traços de contexto: CF-01, CF-09, CF-13 · tensões: T5, T6

| Estrato | Posição | Assentos | Argumento |
|---|---|---|---|
| Reguladores / fiscalização | sem posição (r1: sem posição) | 0/3 | - |
| Poder público operador | sem posição (r1: sem posição) | 0/2 | - |
| Empresas / startups | sem posição (r1: sem posição) | 0/3 | - |
| Pesquisa interdisciplinar | sem posição (r1: sem posição) | 0/3 | - |
| Sociedade civil e direitos | a favor (r1: a favor) | 1/3 | a favor: Vantagem distintiva: a infraestrutura pública digital em escala (gov.br e Pix, CF-01), somada ao controle externo ativo (CF-13) e ao centro de transparência algorítmica da UFMG (CF-09, GM-21), permite criar um registro … |
| Trabalhadores / profissões | sem posição (r1: sem posição) | 0/2 | - |
| Grupos diretamente afetados | sem posição (r1: sem posição) | 0/2 | - |
| Infraestrutura / ambiente | sem posição (r1: sem posição) | 0/2 | - |


Decisão: [ ] accept   [ ] modify   [ ] reject   [ ] defer

## Dissenso registrado

- C0096-R2: Sustenta-se integralmente a tese C0096-R2 frente à contestação C0172-R3. Da perspectiva de moradores de regiões com baixa conectividade (CF-11, BRF-POS-AFF), a desigualdade territorial não é mera restrição negativa, mas a premissa fática e normativa que força o desenho institucional a inovar. Países
