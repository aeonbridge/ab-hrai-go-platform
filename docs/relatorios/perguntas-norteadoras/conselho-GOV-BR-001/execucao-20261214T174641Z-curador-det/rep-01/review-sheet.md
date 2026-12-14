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

- Assentos: 3 · modelos: gemini, openai, xai
- Esperava às cegas (R1): enforcement-capacity, oversight-institutions, public-sector-use, rights-redress, risk-classification
- Levantou: P031, P032, P033, P045, P046, P047, P062, P063, P064, P065, P072, P074
- A favor: P011, P018, P042, P047, P048 · contra: P066, P068, P069 · ajuste: P031, P032, P033, P045, P046, P057, P062, P063, P064, P065, P072 · dividido: P074
- Sem posição em 57 proposta(s)
- Único estrato a favor: P047
- Único estrato contra: P066

### Poder público operador (`publicOperators`)

- Assentos: 2 · modelos: anthropic, xai
- Esperava às cegas (R1): funding-continuity, impact-assessment, liability, public-sector-use, rights-redress
- Levantou: P018, P019, P020, P042, P043, P044, P070, P076
- A favor: P018, P019, P020, P070, P072 · contra: P074, P075, P077 · ajuste: P042, P043, P044, P048, P049, P076 · dividido: -
- Sem posição em 63 proposta(s)
- Único estrato a favor: P019, P020, P070
- Único estrato contra: P077

### Empresas / startups (`business`)

- Assentos: 3 · modelos: anthropic, gemini, openai
- Esperava às cegas (R1): compute-infrastructure, funding-continuity, innovation-sandbox, labor-relations, oversight-institutions, risk-classification, sme-competition
- Levantou: P021, P022, P023, P024, P059, P060, P061, P066, P067, P068, P069
- A favor: P042, P061, P066 · contra: P071, P072, P073 · ajuste: P021, P022, P023, P024, P052, P055, P060, P067 · dividido: P059, P068, P069
- Sem posição em 60 proposta(s)
- Único estrato a favor: P061, P066
- Único estrato contra: P071, P073

### Pesquisa interdisciplinar (`research`)

- Assentos: 3 · modelos: gemini, openai, xai
- Esperava às cegas (R1): compute-infrastructure, data-governance, funding-continuity, monitoring-learning, open-source-science
- Levantou: P015, P016, P017, P034, P035, P036, P037, P055, P056, P057, P058, P075
- A favor: P006, P053 · contra: P067, P068, P069, P074 · ajuste: P015, P016, P017, P034, P035, P036, P037, P057, P058 · dividido: P055, P056, P075
- Sem posição em 59 proposta(s)
- Único estrato a favor: P006
- Único estrato contra: P067
- Opinião minoritária (C0205-R4): Mantém-se, com registro de posição fundamentada frente à contestação C0244-R5, a proposta de modificação de GM-18 (C0205-R4, consolidada na emenda C0260-R5) para instituir uma arquitetura de ciência aberta e corpora soberanos em três camad…

### Sociedade civil e direitos (`civilSociety`)

- Assentos: 3 · modelos: anthropic, gemini, xai
- Esperava às cegas (R1): enforcement-capacity, impact-assessment, participation, rights-redress, transparency
- Levantou: P025, P026, P027, P028, P029, P030, P038, P039, P040, P041, P077
- A favor: P027, P041, P048, P072 · contra: P070, P074 · ajuste: P025, P026, P028, P029, P030, P039, P040, P077 · dividido: P038, P049
- Sem posição em 61 proposta(s)
- Único estrato a favor: P027, P041

### Trabalhadores / profissões (`workers`)

- Assentos: 2 · modelos: anthropic, openai
- Esperava às cegas (R1): enforcement-capacity, impact-assessment, labor-relations, workforce-skills
- Levantou: P001, P002, P003, P008, P009, P010, P011, P073
- A favor: P009, P010, P011, P022, P049 · contra: P072 · ajuste: P001, P002, P003, P008, P073 · dividido: P068
- Sem posição em 65 proposta(s)
- Único estrato a favor: P009, P010, P022, P049

### Grupos diretamente afetados (`affectedGroups`)

- Assentos: 2 · modelos: gemini, xai
- Esperava às cegas (R1): impact-assessment, public-sector-use, regional-inequality, rights-redress, transparency
- Levantou: P012, P013, P014, P048, P049, P050, P051
- A favor: P014, P072 · contra: P070 · ajuste: P013, P050, P051 · dividido: P012, P048, P049, P076
- Sem posição em 67 proposta(s)
- Único estrato a favor: P014

### Infraestrutura / ambiente (`infrastructure`)

- Assentos: 2 · modelos: anthropic, openai
- Esperava às cegas (R1): compute-infrastructure, data-sovereignty, energy-environment, funding-continuity, regional-inequality
- Levantou: P004, P005, P006, P007, P052, P053, P054, P071
- A favor: P021, P034, P053, P054, P055, P071 · contra: P068, P069, P075 · ajuste: P004, P005, P006, P007, P052, P059 · dividido: -
- Sem posição em 62 proposta(s)
- Único estrato a favor: P021, P034, P054, P055, P071

## Cobertura de tópicos esperados

| Tópico | Esperado por | Cobertura | Situação |
|---|---|---|---|
| Classificação de risco (`risk-classification`) | 4 assento(s) · business, regulators | documentedProposedOnly | frágil |
| Avaliação de impacto (`impact-assessment`) | 7 assento(s) · affectedGroups, civilSociety, publicOperators, workers | inferredOnly | frágil |
| Responsabilização (`liability`) | 1 assento(s) · publicOperators | documentedProposedOnly | frágil |
| Energia e meio ambiente (`energy-environment`) | 2 assento(s) · infrastructure | none | lacuna |
| Trabalho (`labor-relations`) | 3 assento(s) · business, workers | documentedProposedOnly | frágil |
| Inovação e sandbox (`innovation-sandbox`) | 2 assento(s) · business | inferredOnly | frágil |
| Desigualdade regional (`regional-inequality`) | 3 assento(s) · affectedGroups, infrastructure | none | lacuna |
| Participação social (`participation`) | 3 assento(s) · civilSociety | none | lacuna |

## Tensões iniciais

- **T1** Continuidade do plano × supervisão e avaliação: achados 21 · assentos que a citaram na R1 15
- **T2** Soberania computacional × custo e energia: achados 21 · assentos que a citaram na R1 9
- **T3** Difusão da IA × emprego e desigualdade regional: achados 10 · assentos que a citaram na R1 8
- **T4** Direitos × custo de conformidade: achados 15 · assentos que a citaram na R1 13
- **T5** Auditoria × capacidade de fiscalizar: achados 25 · assentos que a citaram na R1 15
- **T6** Eficiência × contestação humana: achados 21 · assentos que a citaram na R1 11

## Q1. O que deveria estar sendo considerado e não está (41)

### P001 · modify · GM-19 (Formação de especialistas e capacitação de servidores)

**Requalificação financiada e regionalizada**

Redação proposta: Ampliar a formação de especialistas e servidores para incluir requalificação de trabalhadores de ocupações expostas, com tempo remunerado e financiamento explicitado no planejamento orçamentário. Priorizar necessidades comprovadas e acesso de setores menos representados, inclusive no Norte e Nordeste. Publicar anualmente participantes, conclusão, custos e resultados por região e setor; rever a distribuição conforme a cobertura e os resultados observados. A menor cobertura regional é premissa fictícia a verificar.

- Levantada por: workers
- Sinais: propõe ajuste: 1 · sem posição: 7 estrato(s)
- Fontes: GM-19, BRF-POS-WRK, BRF-CTX-LABOR, CF-11 · traços de contexto: CF-11 · tensões: T3

| Estrato | Posição | Assentos | Argumento |
|---|---|---|---|
| Reguladores / fiscalização | sem posição | 0/3 | - |
| Poder público operador | sem posição | 0/2 | - |
| Empresas / startups | sem posição | 0/3 | - |
| Pesquisa interdisciplinar | sem posição | 0/3 | - |
| Sociedade civil e direitos | sem posição | 0/3 | - |
| Trabalhadores / profissões | propõe ajuste | 1/2 | a favor: A formação no GM-19 não explicita requalificação de trabalhadores expostos. Proponho financiá-la com tempo remunerado, acesso a setores menos representados e distribuição regional orientada por necessidade, incluindo No… / propõe ajuste: Redação proposta: Ampliar a formação de especialistas e servidores para incluir requalificação de trabalhadores de ocupações expostas, com tempo remunerado e financiamento explicitado no planejamento orçamentário. Prior… |
| Grupos diretamente afetados | sem posição | 0/2 | - |
| Infraestrutura / ambiente | sem posição | 0/2 | - |


Decisão: [ ] accept   [ ] modify   [ ] reject   [ ] defer

### P004 · add · energy-environment

**Avaliação energética e ambiental para incentivos à computação**

Antes de conceder novos incentivos públicos a projetos de computação intensiva, o gestor do programa solicitará avaliação da capacidade de transmissão no local, demanda adicional de eletricidade, consumo de água, emissões estimadas e impactos locais, comparados a alternativas. Publicará resultados e condicionantes, ouvirá as comunidades potencialmente afetadas e revisará a avaliação durante a operação. Se os dados indicarem impacto incompatível com as condicionantes, o incentivo deverá ser revisto. CF-02 é hipótese de trabalho; o crescimento da demanda em BRF-CTX-COMPUTE é fictício.

- Levantada por: infrastructure
- Sinais: propõe ajuste: 1 · sem posição: 7 estrato(s)
- Fontes: CF-02, BRF-POS-INF, GM-17 · traços de contexto: CF-02 · tensões: T2

| Estrato | Posição | Assentos | Argumento |
|---|---|---|---|
| Reguladores / fiscalização | sem posição | 0/3 | - |
| Poder público operador | sem posição | 0/2 | - |
| Empresas / startups | sem posição | 0/3 | - |
| Pesquisa interdisciplinar | sem posição | 0/3 | - |
| Sociedade civil e direitos | sem posição | 0/3 | - |
| Trabalhadores / profissões | sem posição | 0/2 | - |
| Grupos diretamente afetados | sem posição | 0/2 | - |
| Infraestrutura / ambiente | propõe ajuste | 1/2 | a favor: A matriz de cobertura não identifica mecanismo de energia e ambiente. Antes de conceder incentivos a novos projetos de computação intensiva, propor avaliação da capacidade de transmissão no local, consumo projetado de e… / propõe ajuste: Antes de conceder novos incentivos públicos a projetos de computação intensiva, o gestor do programa solicitará avaliação da capacidade de transmissão no local, demanda adicional de eletricidade, consumo de água, emissõ… |


Decisão: [ ] accept   [ ] modify   [ ] reject   [ ] defer

### P005 · add · regional-inequality

**Acesso regional verificável à computação subsidiada**

O gestor da infraestrutura subsidiada publicará editais de acesso para pesquisa pública e pequenas empresas, com critérios de mérito e necessidade, limites por beneficiário e medidas para reduzir barreiras de acesso em regiões menos atendidas. Publicará anualmente solicitações, aprovações, uso e subsídios por região e categoria de beneficiário, preservados dados protegidos. Se a demanda elegível ou a conectividade regional não permitirem acesso efetivo, os critérios e o apoio técnico serão revistos.

- Levantada por: infrastructure
- Sinais: propõe ajuste: 1 · sem posição: 7 estrato(s)
- Fontes: CF-11, GM-17, BRF-POS-BIZ · traços de contexto: CF-11 · tensões: T2, T3

| Estrato | Posição | Assentos | Argumento |
|---|---|---|---|
| Reguladores / fiscalização | sem posição | 0/3 | - |
| Poder público operador | sem posição | 0/2 | - |
| Empresas / startups | sem posição | 0/3 | - |
| Pesquisa interdisciplinar | sem posição | 0/3 | - |
| Sociedade civil e direitos | sem posição | 0/3 | - |
| Trabalhadores / profissões | sem posição | 0/2 | - |
| Grupos diretamente afetados | sem posição | 0/2 | - |
| Infraestrutura / ambiente | propõe ajuste | 1/2 | a favor: A infraestrutura computacional aparece no modelo, mas a desigualdade regional não tem cobertura na matriz. Propor critérios públicos de acesso à computação subsidiada para universidades e pequenas empresas, com publicaç… / propõe ajuste: O gestor da infraestrutura subsidiada publicará editais de acesso para pesquisa pública e pequenas empresas, com critérios de mérito e necessidade, limites por beneficiário e medidas para reduzir barreiras de acesso em … |


Decisão: [ ] accept   [ ] modify   [ ] reject   [ ] defer

### P008 · modify · GM-19 (Formação de especialistas e capacitação de servidores)

**Requalificação financiada de trabalhadores expostos, com metas regionais**

Adicionar componente de requalificação financiada e regionalizada de trabalhadores em ocupações expostas (31% das ocupações formais, premissa fictícia, IND-HIGH-EXPOSURE-JOBS). Prevê tempo remunerado de formação e metas de cobertura por região, com prioridade ao Norte e Nordeste, onde a cobertura é menor (BRF-CTX-LABOR, CF-11). Os recursos seriam definidos no PBIA e seriam extensíveis ao pós-2028. Hoje GM-19 mira especialistas e servidores, não esses trabalhadores. Indicadores públicos de cobertura por região permitiriam avaliar a medida. Mudaria de posição se houver evidência de política de requalificação já existente que cubra essas ocupações.

- Levantada por: workers
- Sinais: propõe ajuste: 1 · sem posição: 7 estrato(s)
- Fontes: BRF-CTX-LABOR, BRF-CTX-TALENT, BRF-POS-WRK, PBIA-AXES · traços de contexto: CF-11 · tensões: T3

| Estrato | Posição | Assentos | Argumento |
|---|---|---|---|
| Reguladores / fiscalização | sem posição | 0/3 | - |
| Poder público operador | sem posição | 0/2 | - |
| Empresas / startups | sem posição | 0/3 | - |
| Pesquisa interdisciplinar | sem posição | 0/3 | - |
| Sociedade civil e direitos | sem posição | 0/3 | - |
| Trabalhadores / profissões | propõe ajuste | 1/2 | a favor: Omissão: a matriz marca regional-inequality como lacuna (nenhum componente cobre), mas a requalificação é exatamente onde ela pesa. GM-19 e GM-02 (eixo de formação) miram especialistas e servidores, não trabalhadores de… / propõe ajuste: Adicionar componente de requalificação financiada e regionalizada de trabalhadores em ocupações expostas (31% das ocupações formais, premissa fictícia, IND-HIGH-EXPOSURE-JOBS). Prevê tempo remunerado de formação e metas… |
| Grupos diretamente afetados | sem posição | 0/2 | - |
| Infraestrutura / ambiente | sem posição | 0/2 | - |


Decisão: [ ] accept   [ ] modify   [ ] reject   [ ] defer

### P009 · modify · GM-09 (Trabalho e segurança no PL)

**Omissão/fragilidade: labor-relations aparece coberto só por GM-04 e GM-09, ambos**

Omissão/fragilidade: labor-relations aparece coberto só por GM-04 e GM-09, ambos propostos (PL 2338 não é obrigação vigente), e GM-09 diz apenas que o alcance 'precisa ser conferido'. Na prática o modelo não traz hoje nenhum mecanismo de negociação coletiva prévia sobre a adoção de IA nem de supervisão humana nas decisões que afetam o vínculo de trabalho (BRF-POS-WRK). Com 31% das ocupações altamente expostas (BRF-CTX-LABOR, fictício), a lacuna recai sobre quem não tem mesa de negociação, e a representação é desigual entre setores. Proposta: modificar GM-09 para exigir negociação ou consulta prévia à representação dos trabalhadores, informação sobre sistemas de gestão algorítmica e revisão humana de decisões de dispensa, avaliação e disciplina. Mudaria minha posição: o texto do PL, ao ser conferido, já prever isso com força executável. Incerteza: o conteúdo exato de GM-09 não foi verificado.

- Levantada por: workers
- Sinais: a favor: 1 · sem posição: 7 estrato(s); só o estrato autor se pronunciou
- Fontes: BRF-POS-WRK, BRF-CTX-LABOR, PL2338-SENADO · traços de contexto: CF-11 · tensões: T3

| Estrato | Posição | Assentos | Argumento |
|---|---|---|---|
| Reguladores / fiscalização | sem posição | 0/3 | - |
| Poder público operador | sem posição | 0/2 | - |
| Empresas / startups | sem posição | 0/3 | - |
| Pesquisa interdisciplinar | sem posição | 0/3 | - |
| Sociedade civil e direitos | sem posição | 0/3 | - |
| Trabalhadores / profissões | a favor | 1/2 | a favor: Omissão/fragilidade: labor-relations aparece coberto só por GM-04 e GM-09, ambos propostos (PL 2338 não é obrigação vigente), e GM-09 diz apenas que o alcance 'precisa ser conferido'. Na prática o modelo não traz hoje n… |
| Grupos diretamente afetados | sem posição | 0/2 | - |
| Infraestrutura / ambiente | sem posição | 0/2 | - |


Decisão: [ ] accept   [ ] modify   [ ] reject   [ ] defer

### P010 · modify · GM-10 (Avaliação de impacto algorítmico e direitos das pessoas afetadas)

**Omissão: a avaliação de impacto (GM-10) é apenas inferida, com cobertura frágil,**

Omissão: a avaliação de impacto (GM-10) é apenas inferida, com cobertura frágil, e não menciona trabalho nem participação. Entre os 37 sistemas federais, só 6 têm avaliação de impacto publicada e 2 têm canal de contestação humana (BRF-CTX-PUBSVC, fictício, IND-PUBLIC-AI-SYSTEMS). Proposta: modificar GM-10 para que a avaliação inclua o impacto sobre o trabalho (inclusive de servidores) e a participação de representações de trabalhadores e de grupos afetados, começando pelos sistemas públicos já em produção. A matriz também registra a participação social como lacuna. Mudaria minha posição: evidência de que as avaliações publicadas já cobrem o impacto no trabalho.

- Levantada por: workers
- Sinais: a favor: 1 · sem posição: 7 estrato(s); só o estrato autor se pronunciou; genérica: serviria a qualquer país
- Fontes: BRF-CTX-PUBSVC, BRF-POS-WRK, BRF-POS-CIV · tensões: T5, T6

| Estrato | Posição | Assentos | Argumento |
|---|---|---|---|
| Reguladores / fiscalização | sem posição | 0/3 | - |
| Poder público operador | sem posição | 0/2 | - |
| Empresas / startups | sem posição | 0/3 | - |
| Pesquisa interdisciplinar | sem posição | 0/3 | - |
| Sociedade civil e direitos | sem posição | 0/3 | - |
| Trabalhadores / profissões | a favor | 1/2 | a favor: Omissão: a avaliação de impacto (GM-10) é apenas inferida, com cobertura frágil, e não menciona trabalho nem participação. Entre os 37 sistemas federais, só 6 têm avaliação de impacto publicada e 2 têm canal de contesta… |
| Grupos diretamente afetados | sem posição | 0/2 | - |
| Infraestrutura / ambiente | sem posição | 0/2 | - |


Decisão: [ ] accept   [ ] modify   [ ] reject   [ ] defer

### P012 · add · regional-inequality

**Diretriz de Acessibilidade Multicanal e Inclusão em Serviços Públicos Automatizados**

Adicionar componente ao modelo de governança estabelecendo a obrigatoriedade de canais alternativos e presenciais (como agências públicas de atendimento e equipamentos de assistência social) para notificação, esclarecimento e contestação de decisões automatizadas tomadas por IA no âmbito de serviços públicos e benefícios sociais, assegurando a inclusão e o pleno acesso a direitos para populações em regiões com baixa ou precária conectividade digital (CF-11, BRF-POS-AFF).

- Levantada por: affectedGroups
- Sinais: dividido: 1 · sem posição: 7 estrato(s); contestada; genérica: serviria a qualquer país
- Fontes: BRF-POS-AFF, BRF-CTX-PUBSVC, LGPD · traços de contexto: CF-11 · tensões: T3, T6

| Estrato | Posição | Assentos | Argumento |
|---|---|---|---|
| Reguladores / fiscalização | sem posição | 0/3 | - |
| Poder público operador | sem posição | 0/2 | - |
| Empresas / startups | sem posição | 0/3 | - |
| Pesquisa interdisciplinar | sem posição | 0/3 | - |
| Sociedade civil e direitos | sem posição | 0/3 | - |
| Trabalhadores / profissões | sem posição | 0/2 | - |
| Grupos diretamente afetados | dividido | 2/2 | a favor: A lacuna de desigualdade regional (CF-11) torna contestação só digital inatingível para parte dos beneficiários. Canais presenciais e salvaguardas contra exclusão por baixa conectividade são o complemento necessário a q… / propõe ajuste: Adicionar componente ao modelo de governança estabelecendo a obrigatoriedade de canais alternativos e presenciais (como agências públicas de atendimento e equipamentos de assistência social) para notificação, esclarecim… |
| Infraestrutura / ambiente | sem posição | 0/2 | - |


Decisão: [ ] accept   [ ] modify   [ ] reject   [ ] defer

### P015 · modify · GM-02 (Plano Brasileiro de IA (PBIA) 2024-2028)

**Plano Brasileiro de IA (PBIA) 2024-2028 com regra de transição plurianual e piso de custeio pós-2028**

Redação proposta para GM-02: 'Plano Brasileiro de IA (PBIA) 2024-2028 com regra de transição plurianual: Plano com previsão de R$ 23,03 bilhões no período (orçamento, FNDCT e contrapartidas privadas) em cinco eixos, acrescido de protocolo vinculante de transição governamental e pós-2028 que blinda dotações plurianuais não contingenciáveis do FNDCT para assegurar: (i) o custeio contínuo de operação, energia e manutenção da infraestrutura nacional de supercomputação (GM-17); (ii) a continuidade de bolsas e projetos de pesquisa aberta e retenção de especialistas (GM-18, GM-19); e (iii) o financiamento da avaliação científica independente (GM-21), exigindo parecer técnico público antes de qualquer descontinuidade na mudança de governo (CTX-03) ou ao término do ciclo em 2028 (CTX-02).' Mecanismo e afetados: substitui a dependência exclusiva de programação orçamentária anual (PBIA-AXES) por garantias plurianuais para universidades públicas (CF-09) e para os 42 mil profissionais de IA sujeitos a 9% de evasão anual (BRF-CTX-TALENT, IND-AI-TALENT), mitigando o risco de paralisação da infraestrutura nacional (CF-12). Evidência que mudaria a posição: comprovação documental de instrumento legal vigente que já assegure dotação plurianual vinculada pós-2028 equivalente ao ciclo atual (IND-POST2028-FUNDING).

- Levantada por: research
- Sinais: propõe ajuste: 1 · sem posição: 7 estrato(s)
- Fontes: BRF-POS-RES, PBIA-DOC, PBIA-BUDGET, PBIA-AXES, PBIA-HPC, BRF-CTX-TALENT · traços de contexto: CF-09, CF-12 · tensões: T1, T2

| Estrato | Posição | Assentos | Argumento |
|---|---|---|---|
| Reguladores / fiscalização | sem posição | 0/3 | - |
| Poder público operador | sem posição | 0/2 | - |
| Empresas / startups | sem posição | 0/3 | - |
| Pesquisa interdisciplinar | propõe ajuste | 1/3 | a favor: Omissão de blindagem plurianual e transição no financiamento: O componente GM-02 prevê R$ 23,03 bilhões até 2028 (IND-PBIA-BUDGET-BRL-BN, PBIA-BUDGET), mas depende de programação orçamentária anual (PBIA-AXES) e não pos… / propõe ajuste: Redação proposta para GM-02: 'Plano Brasileiro de IA (PBIA) 2024-2028 com regra de transição plurianual: Plano com previsão de R$ 23,03 bilhões no período (orçamento, FNDCT e contrapartidas privadas) em cinco eixos, acr… |
| Sociedade civil e direitos | sem posição | 0/3 | - |
| Trabalhadores / profissões | sem posição | 0/2 | - |
| Grupos diretamente afetados | sem posição | 0/2 | - |
| Infraestrutura / ambiente | sem posição | 0/2 | - |


Decisão: [ ] accept   [ ] modify   [ ] reject   [ ] defer

### P016 · add · regional-inequality

**Mecanismo Nacional de Equidade Regional em Computação Científica e Retenção de Talentos**

Redação proposta para novo componente: 'Mecanismo Nacional de Equidade Regional em Computação Científica e Retenção de Talentos: Institui cotas regionais mínimas na alocação de horas de processamento e armazenamento da infraestrutura nacional de supercomputação (GM-17) e nos editais de formação e pesquisa (GM-19), reservando capacidade computacional gratuita ou subsidiada e bolsas plurianuais de fixação para universidades, institutos de pesquisa e pequenas empresas sediados nas regiões Norte, Nordeste e Centro-Oeste, com publicação periódica de taxas de utilização e retenção por unidade federativa no painel do plano (GM-16).' Mecanismo e afetados: preenche a lacuna integral de desigualdade regional na matriz de cobertura diante da concentração de 71% dos 42 mil especialistas no Sudeste (BRF-CTX-TALENT, IND-AI-TALENT), da menor cobertura de infraestrutura e requalificação no Norte e Nordeste (CF-11, BRF-CTX-LABOR) e do uso de 85% de nuvem estrangeira (BRF-CTX-COMPUTE, IND-FOREIGN-COMPUTE-SHARE), afetando diretamente pesquisadores e ecossistemas regionais fora do eixo Sudeste-Sul. Evidência que mudaria a posição: dados auditados demonstrando que editais de demanda espontânea sem reserva regional já distribuem acesso a HPC e retenção de talentos proporcionalmente entre as regiões.

- Levantada por: research
- Sinais: propõe ajuste: 1 · sem posição: 7 estrato(s)
- Fontes: BRF-CTX-TALENT, PBIA-HPC, PBIA-DOC, BRF-CTX-COMPUTE, BRF-CTX-LABOR, BRF-POS-RES · traços de contexto: CF-09, CF-11, CF-12 · tensões: T2, T3

| Estrato | Posição | Assentos | Argumento |
|---|---|---|---|
| Reguladores / fiscalização | sem posição | 0/3 | - |
| Poder público operador | sem posição | 0/2 | - |
| Empresas / startups | sem posição | 0/3 | - |
| Pesquisa interdisciplinar | propõe ajuste | 1/3 | a favor: Omissão de mecanismo contra desigualdade regional no acesso à computação e retenção de talentos: A matriz de cobertura revela lacuna total em desigualdade regional (CF-11), embora 71% dos 42 mil especialistas de IA este… / propõe ajuste: Redação proposta para novo componente: 'Mecanismo Nacional de Equidade Regional em Computação Científica e Retenção de Talentos: Institui cotas regionais mínimas na alocação de horas de processamento e armazenamento da … |
| Sociedade civil e direitos | sem posição | 0/3 | - |
| Trabalhadores / profissões | sem posição | 0/2 | - |
| Grupos diretamente afetados | sem posição | 0/2 | - |
| Infraestrutura / ambiente | sem posição | 0/2 | - |


Decisão: [ ] accept   [ ] modify   [ ] reject   [ ] defer

### P018 · add · public-sector-use

**Compras públicas de IA com saída e dever de diligência**

O modelo cobre IA no serviço público por estratégia, capacitação e pela iniciativa IA Brasil (GM-01, GM-02, GM-19, GM-20), mas não trata a contratação como regime próprio de compras. Em 14/11/2026 o gestor já licita sob a lei de licitações e o orçamento anual, e o PL 2338 não é obrigação vigente (CTX-01, IND-PL2338-STATUS, GM-04). GM-20 aplica IA via CPQD, Serpro e Dataprev e não define cláusula de saída, portabilidade nem vedação de fornecedor único — risco que órgãos operadores registram (BRF-POS-PUBOP) e que a premissa de computação majoritariamente em nuvem estrangeira agrava (CF-12, BRF-CTX-COMPUTE). GM-11 só prevê responsabilidade civil, ainda como proposta de tópico inferido, e não separa o dever de diligência documentável do gestor da responsabilidade do fornecedor, embora o controle externo já incida sobre política de IA (EBIA-TCU, CF-13). O que adicionar: edital-padrão com saída em prazo compatível com o orçamento anual, interoperabilidade mínima e repartição escrita de deveres. Afetados: o gestor que assina e o controle que pode questioná-lo. A posição muda se o pacote trouxer norma ou edital-modelo vigente que já exija saída e essa repartição — não traz.

- Levantada por: publicOperators
- Sinais: a favor: 2 · sem posição: 6 estrato(s)
- Fontes: BRF-POS-PUBOP, PBIA-DOC, EBIA-TCU, BRF-CTX-COMPUTE, CTX-01, IND-PL2338-STATUS, GM-01, GM-02, GM-04, GM-11, GM-19, GM-20, CF-12, CF-13 · traços de contexto: CF-12, CF-13 · tensões: T2, T5

| Estrato | Posição | Assentos | Argumento |
|---|---|---|---|
| Reguladores / fiscalização | a favor | 1/3 | a favor: Apoia-se C0100-R2 porque a insercao de clausulas vinculantes de auditabilidade, acesso a registros, revisao humana e saida contratual no regime de compras publicas resolve uma lacuna imediata de exigibilidade para os 37… |
| Poder público operador | a favor | 1/2 | a favor: O modelo cobre IA no serviço público por estratégia, capacitação e pela iniciativa IA Brasil (GM-01, GM-02, GM-19, GM-20), mas não trata a contratação como regime próprio de compras. Em 14/11/2026 o gestor já licita sob… |
| Empresas / startups | sem posição | 0/3 | - |
| Pesquisa interdisciplinar | sem posição | 0/3 | - |
| Sociedade civil e direitos | sem posição | 0/3 | - |
| Trabalhadores / profissões | sem posição | 0/2 | - |
| Grupos diretamente afetados | sem posição | 0/2 | - |
| Infraestrutura / ambiente | sem posição | 0/2 | - |


Decisão: [ ] accept   [ ] modify   [ ] reject   [ ] defer

### P019 · modify · GM-02 (Plano Brasileiro de IA (PBIA) 2024-2028)

**Custeio e saída dos sistemas públicos já em produção**

A cobertura de financiamento e continuidade atribuída a GM-02 e GM-22 não é ponte operacional. GM-02 é o ciclo 2024-2028 que se encerra; GM-22 é crédito à inovação empresarial. Nenhum dos dois assegura manutenção, licenças e saída contratual dos sistemas de IA já em produção no serviço público na assunção de janeiro de 2027, cujas prioridades não constam do pacote (CTX-03), nem no pós-2028. O ciclo entra nos dois últimos anos com relatos de execução divergentes e falta de dados apontada em fonte secundária (CTX-02, PBIA-AXES, PBIA-GOV, GM-15). A premissa fictícia conta 37 sistemas federais em produção (BRF-CTX-PUBSVC, IND-PUBLIC-AI-SYSTEMS). IND-POST2028-FUNDING igual a 1,0 é premissa fictícia e não sustenta continuidade. Reformular GM-02 para incluir faixa protegida de custeio e de cláusulas de saída desses sistemas, prioritária frente a infraestrutura nova se o pós-2028 encolher (T1). Afetados: serviços que herdam contrato sem verba de manutenção na virada. A posição muda se o relatório anual do grupo do MCTI já separar custeio de sistemas em produção de investimento novo — esse recorte não está no pacote.

- Levantada por: publicOperators
- Sinais: a favor: 1 · sem posição: 7 estrato(s); só o estrato autor se pronunciou
- Fontes: PBIA-DOC, PBIA-AXES, PBIA-GOV, BRF-CTX-PUBSVC, BRF-POS-PUBOP, CTX-02, CTX-03, GM-02, GM-15, GM-22, IND-PUBLIC-AI-SYSTEMS, IND-POST2028-FUNDING · tensões: T1

| Estrato | Posição | Assentos | Argumento |
|---|---|---|---|
| Reguladores / fiscalização | sem posição | 0/3 | - |
| Poder público operador | a favor | 1/2 | a favor: A cobertura de financiamento e continuidade atribuída a GM-02 e GM-22 não é ponte operacional. GM-02 é o ciclo 2024-2028 que se encerra; GM-22 é crédito à inovação empresarial. Nenhum dos dois assegura manutenção, licen… |
| Empresas / startups | sem posição | 0/3 | - |
| Pesquisa interdisciplinar | sem posição | 0/3 | - |
| Sociedade civil e direitos | sem posição | 0/3 | - |
| Trabalhadores / profissões | sem posição | 0/2 | - |
| Grupos diretamente afetados | sem posição | 0/2 | - |
| Infraestrutura / ambiente | sem posição | 0/2 | - |


Decisão: [ ] accept   [ ] modify   [ ] reject   [ ] defer

### P021 · modify · GM-17 (Infraestrutura nacional de computação (supercomputador e armazenamento))

**Acesso competitivo e verificável à computação nacional**

GM-17 deverá prever editais públicos de acesso à capacidade computacional, com critérios de seleção, preços, limites por beneficiário e reserva de capacidade para pequenas empresas e pesquisa independente. O gestor publicará demanda atendida, custos e distribuição regional e avaliará energia e água antes de ampliar a oferta. As regras serão revistas se dados de utilização ou custos mostrarem concentração ou capacidade ociosa. A dependência de 85% de nuvem estrangeira é premissa fictícia, não medição verificada.

- Levantada por: business
- Sinais: a favor: 1 · propõe ajuste: 1 · sem posição: 6 estrato(s); genérica: serviria a qualquer país
- Fontes: GM-17, BRF-CTX-COMPUTE, BRF-POS-BIZ · traços de contexto: CF-12 · tensões: T2

| Estrato | Posição | Assentos | Argumento |
|---|---|---|---|
| Reguladores / fiscalização | sem posição | 0/3 | - |
| Poder público operador | sem posição | 0/2 | - |
| Empresas / startups | propõe ajuste | 1/3 | a favor: GM-17 prevê infraestrutura, mas não especifica como distribuí-la competitivamente. Propõe-se que o gestor do programa publique editais com critérios de seleção, limites por beneficiário e condições de portabilidade, res… / propõe ajuste: GM-17 deverá prever editais públicos de acesso à capacidade computacional, com critérios de seleção, preços, limites por beneficiário e reserva de capacidade para pequenas empresas e pesquisa independente. O gestor publ… |
| Pesquisa interdisciplinar | sem posição | 0/3 | - |
| Sociedade civil e direitos | sem posição | 0/3 | - |
| Trabalhadores / profissões | sem posição | 0/2 | - |
| Grupos diretamente afetados | sem posição | 0/2 | - |
| Infraestrutura / ambiente | a favor | 1/2 | a favor: Apoio a distinção entre construir capacidade e garantir acesso. Editais, limites por beneficiário e portabilidade podem reduzir concentração e dependência de fornecedor para pesquisa e pequenas empresas. A proporção de … |


Decisão: [ ] accept   [ ] modify   [ ] reject   [ ] defer

### P022 · modify · GM-22 (Crédito e apoio à inovação empresarial em IA)

**Transição laboral em projetos de IA apoiados**

GM-22 deverá condicionar novo apoio a projetos que alterem significativamente funções à apresentação de plano de transição laboral, com consulta a representantes dos trabalhadores, identificação das funções afetadas, requalificação financiada e acompanhamento dos resultados. O procedimento poderá ser simplificado para pequenos beneficiários sem dispensar a consulta ou a proteção dos afetados. Rever o desenho à luz dos custos e resultados efetivos, inclusive por região.

- Levantada por: business
- Sinais: a favor: 1 · propõe ajuste: 1 · sem posição: 6 estrato(s)
- Fontes: GM-09, GM-22, BRF-CTX-LABOR, BRF-POS-WRK · traços de contexto: CF-11 · tensões: T3

| Estrato | Posição | Assentos | Argumento |
|---|---|---|---|
| Reguladores / fiscalização | sem posição | 0/3 | - |
| Poder público operador | sem posição | 0/2 | - |
| Empresas / startups | propõe ajuste | 1/3 | a favor: A cobertura de trabalho está no PL e seu alcance permanece incerto; GM-22 não especifica transição para empregados de projetos apoiados. Propõe-se condicionar novo apoio a projetos que alterem significativamente funções… / propõe ajuste: GM-22 deverá condicionar novo apoio a projetos que alterem significativamente funções à apresentação de plano de transição laboral, com consulta a representantes dos trabalhadores, identificação das funções afetadas, re… |
| Pesquisa interdisciplinar | sem posição | 0/3 | - |
| Sociedade civil e direitos | sem posição | 0/3 | - |
| Trabalhadores / profissões | a favor | 1/2 | a favor: Apoio condicionar o apoio a projetos que alterem significativamente funções a um plano de consulta aos trabalhadores. O GM-22 financia inovação, mas não explicita essa transição; o GM-09 apenas menciona trabalho e seu a… |
| Grupos diretamente afetados | sem posição | 0/2 | - |
| Infraestrutura / ambiente | sem posição | 0/2 | - |


Decisão: [ ] accept   [ ] modify   [ ] reject   [ ] defer

### P025 · add · participation

**Conselho Nacional Multissetorial de Governança de IA com Participação Social**

Instituir colegiado consultivo e propositivo multissetorial permanente na estrutura de governança nacional de IA, com representação paritária e deliberativa da sociedade civil, academia, setor produtivo e poder público, assegurando consultas públicas obrigatórias, audiências e resposta fundamentada formal sobre impactos em direitos humanos e implementação de políticas como o PBIA.

- Levantada por: civilSociety
- Sinais: propõe ajuste: 1 · sem posição: 7 estrato(s); genérica: serviria a qualquer país
- Fontes: BRF-POS-CIV, PL2338, PBIA-GOV, PBIA-DOC · traços de contexto: CF-11, CF-14 · tensões: T1, T4

| Estrato | Posição | Assentos | Argumento |
|---|---|---|---|
| Reguladores / fiscalização | sem posição | 0/3 | - |
| Poder público operador | sem posição | 0/2 | - |
| Empresas / startups | sem posição | 0/3 | - |
| Pesquisa interdisciplinar | sem posição | 0/3 | - |
| Sociedade civil e direitos | propõe ajuste | 1/3 | a favor: O modelo de governança atual apresenta omissão estrutural crítica ao não prever instâncias colegiadas com representação multissetorial paritária e participação deliberativa da sociedade civil, limitando o monitoramento … / propõe ajuste: Instituir colegiado consultivo e propositivo multissetorial permanente na estrutura de governança nacional de IA, com representação paritária e deliberativa da sociedade civil, academia, setor produtivo e poder público,… |
| Trabalhadores / profissões | sem posição | 0/2 | - |
| Grupos diretamente afetados | sem posição | 0/2 | - |
| Infraestrutura / ambiente | sem posição | 0/2 | - |


Decisão: [ ] accept   [ ] modify   [ ] reject   [ ] defer

### P026 · modify · GM-10 (Avaliação de impacto algorítmico e direitos das pessoas afetadas)

**Protocolo Operacional de Avaliação de Impacto Algorítmico em Direitos Humanos**

Modificar o componente GM-10 para instituir diretrizes operacionais imediatas de Avaliação de Impacto Algorítmico (AIA) em direitos fundamentais para sistemas de IA no setor público e em aplicações de alto risco, estabelecendo metodologia padronizada de identificação de vieses discriminatórios, testes de explicabilidade e obrigatoriedade de publicação de sumários executivos em dados abertos e linguagem cidadã.

- Levantada por: civilSociety
- Sinais: propõe ajuste: 1 · sem posição: 7 estrato(s); genérica: serviria a qualquer país
- Fontes: BRF-POS-CIV, BRF-CTX-PUBSVC, BRF-POS-AFF, LGPD, PL2338 · traços de contexto: CF-11, CF-13 · tensões: T4, T5

| Estrato | Posição | Assentos | Argumento |
|---|---|---|---|
| Reguladores / fiscalização | sem posição | 0/3 | - |
| Poder público operador | sem posição | 0/2 | - |
| Empresas / startups | sem posição | 0/3 | - |
| Pesquisa interdisciplinar | sem posição | 0/3 | - |
| Sociedade civil e direitos | propõe ajuste | 1/3 | a favor: A previsão de avaliação de impacto algorítmico (AIA) no modelo é frágil e meramente hipotética, constando como inferência atrelada ao PL 2338 (GM-10), que segue sem vigência legal (CTX-01, IND-PL2338-STATUS). Enquanto i… / propõe ajuste: Modificar o componente GM-10 para instituir diretrizes operacionais imediatas de Avaliação de Impacto Algorítmico (AIA) em direitos fundamentais para sistemas de IA no setor público e em aplicações de alto risco, estabe… |
| Trabalhadores / profissões | sem posição | 0/2 | - |
| Grupos diretamente afetados | sem posição | 0/2 | - |
| Infraestrutura / ambiente | sem posição | 0/2 | - |


Decisão: [ ] accept   [ ] modify   [ ] reject   [ ] defer

### P028 · add · participation

**Conselho consultivo multissetorial com resposta fundamentada**

Adicionar componente 'Conselho consultivo multissetorial e consulta pública com resposta fundamentada' à governança do PBIA e da IA estatal. Composição: sociedade civil, pesquisa, trabalhadores, setor produtivo e grupos afetados, com assentos definidos em ato administrativo, sem depender da aprovação do PL 2338 (projeto, não vigente). Funções: (a) opinar sobre o relatório anual do GM-15 e o painel GM-16; (b) receber contribuições sobre o registro público de IA estatal; (c) exigir resposta escrita e pública a cada contribuição. Gatilho de proporcionalidade: financiamento de secretaria técnica e participação remota, dado o baixo recurso de organizações civis e a desigualdade regional (CF-11). Não substitui a supervisão da ANPD nem cria poder sancionatório. Evidência que mudaria esta posição: instância equivalente já existente e efetiva, não documentada no pacote.

- Levantada por: civilSociety
- Sinais: propõe ajuste: 1 · sem posição: 7 estrato(s); genérica: serviria a qualquer país
- Fontes: BRF-POS-CIV, PBIA-GOV, PBIA-AXES, BRF-POS-RES, EBIA-TCU · traços de contexto: CF-13 · tensões: T1

| Estrato | Posição | Assentos | Argumento |
|---|---|---|---|
| Reguladores / fiscalização | sem posição | 0/3 | - |
| Poder público operador | sem posição | 0/2 | - |
| Empresas / startups | sem posição | 0/3 | - |
| Pesquisa interdisciplinar | sem posição | 0/3 | - |
| Sociedade civil e direitos | propõe ajuste | 1/3 | a favor: Omissão (participação social, lacuna na matriz): o modelo não tem nenhum componente de participação social. O monitoramento do PBIA é um grupo interministerial do MCTI com relatório anual (GM-15, CTX-04) e um painel púb… / propõe ajuste: Adicionar componente 'Conselho consultivo multissetorial e consulta pública com resposta fundamentada' à governança do PBIA e da IA estatal. Composição: sociedade civil, pesquisa, trabalhadores, setor produtivo e grupos… |
| Trabalhadores / profissões | sem posição | 0/2 | - |
| Grupos diretamente afetados | sem posição | 0/2 | - |
| Infraestrutura / ambiente | sem posição | 0/2 | - |


Decisão: [ ] accept   [ ] modify   [ ] reject   [ ] defer

### P029 · modify · GM-10 (Avaliação de impacto algorítmico e direitos das pessoas afetadas)

**AIA em direitos escalonada para IA estatal, com transição**

Modificar GM-10 em dois passos. (1) Separar no texto do componente o que é proposta do PL 2338 (não vigente) do que é recomendação do conselho. (2) Para o setor público federal, adotar por ato administrativo, sem esperar o PL, avaliação de impacto em direitos escalonada: começar pelos sistemas que afetam acesso a benefícios e serviços (priorizados a partir da lista dos 37 sistemas, ainda a ser fornecida), com publicação do resultado e canal de contestação multicanal (digital e presencial), com regra de transição e prazos graduais para os sistemas já em produção. Hoje 6 de 37 têm avaliação publicada e 2 têm contestação humana. A revisão humana substantiva não deve ser tratada como já garantida pela LGPD (GM-03), que prevê o direito de solicitar revisão; ela é regra de desenho proposta. Reconheço o custo e a capacidade limitada (140 fiscais, fictício) e não proponho auditoria universal imediata. Evidência que mudaria a posição: lista dos sistemas e estimativa de custo por avaliação.

- Levantada por: civilSociety
- Sinais: propõe ajuste: 1 · sem posição: 7 estrato(s)
- Fontes: BRF-CTX-PUBSVC, BRF-POS-AFF, BRF-CTX-GOVCAP, LGPD, PL2338, BRF-POS-CIV · traços de contexto: CF-01 · tensões: T5, T6

| Estrato | Posição | Assentos | Argumento |
|---|---|---|---|
| Reguladores / fiscalização | sem posição | 0/3 | - |
| Poder público operador | sem posição | 0/2 | - |
| Empresas / startups | sem posição | 0/3 | - |
| Pesquisa interdisciplinar | sem posição | 0/3 | - |
| Sociedade civil e direitos | propõe ajuste | 1/3 | a favor: Omissão/modificação (GM-10, avaliação de impacto): a matriz marca cobertura apenas inferida e frágil. GM-10 é descrito como 'mecanismo esperado', sem base normativa em vigor, e o PL 2338 não é obrigação (GM-04). Enquant… / propõe ajuste: Modificar GM-10 em dois passos. (1) Separar no texto do componente o que é proposta do PL 2338 (não vigente) do que é recomendação do conselho. (2) Para o setor público federal, adotar por ato administrativo, sem espera… |
| Trabalhadores / profissões | sem posição | 0/2 | - |
| Grupos diretamente afetados | sem posição | 0/2 | - |
| Infraestrutura / ambiente | sem posição | 0/2 | - |


Decisão: [ ] accept   [ ] modify   [ ] reject   [ ] defer

### P031 · modify · GM-02 (Plano Brasileiro de IA (PBIA) 2024-2028)

**Plano Brasileiro de IA (PBIA) 2024-2028 com reserva para supervisão e protocolo de fiscalização escalonada**

Redação proposta para GM-02: 'Plano com previsão de R$ 23,03 bilhões entre 2024 e 2028 (PBIA-BUDGET, IND-PBIA-BUDGET-BRL-BN), organizado em cinco eixos, cujo quinto eixo (apoio ao processo regulatório e de governança, PBIA-AXES, CTX-04) vincula parcela explícita de recursos nos dois anos finais do ciclo e na transição de governo de 2027 (CTX-02, CTX-03) para: (i) instituir unidades de governança de IA nos órgãos federais que operam sistemas em produção, superando a cobertura atual de 18% (BRF-CTX-GOVCAP, CTX-05); e (ii) financiar infraestrutura de auditoria e capacitação para a ANPD (GM-13) e reguladores setoriais (GM-14) operarem um protocolo de fiscalização escalonada por risco sob a legislação vigente (GM-03, LGPD), priorizando sistemas com maior volume de decisões automatizadas e incidentes documentados enquanto o contingente permanece restrito a 140 servidores dedicados à fiscalização de IA (IND-AI-INSPECTORS, BRF-POS-REG). O plano não substitui o marco legal em tramitação (CTX-01, PL2338).' Quem é afetado: ANPD, reguladores setoriais, órgãos federais operadores de IA e cidadãos usuários de serviços regulados. Evidência que mudaria esta posição: comprovação no relatório anual do MCTI (GM-15, PBIA-GOV) de dotação orçamentária efetivamente executada que já supra o déficit de capacidade de supervisão sem necessidade de vinculação expressa no componente.

- Levantada por: regulators
- Sinais: propõe ajuste: 1 · sem posição: 7 estrato(s)
- Fontes: BRF-POS-REG, BRF-CTX-GOVCAP, LGPD, PBIA-AXES, PBIA-BUDGET, CTX-01, CTX-02, CTX-03, CTX-04, CTX-05, IND-AI-INSPECTORS, IND-PBIA-BUDGET-BRL-BN, IND-PL2338-STATUS, GM-02, GM-03, GM-04, GM-05, GM-13, GM-14 · traços de contexto: CF-10 · tensões: T1, T5

| Estrato | Posição | Assentos | Argumento |
|---|---|---|---|
| Reguladores / fiscalização | propõe ajuste | 1/3 | a favor: A matriz de cobertura classifica capacidade de fiscalização como coberta em vigor por GM-13 e GM-14, mas o modelo omite um mecanismo vinculante de financiamento e escalonamento para suprir o déficit real de supervisão. … / propõe ajuste: Redação proposta para GM-02: 'Plano com previsão de R$ 23,03 bilhões entre 2024 e 2028 (PBIA-BUDGET, IND-PBIA-BUDGET-BRL-BN), organizado em cinco eixos, cujo quinto eixo (apoio ao processo regulatório e de governança, P… |
| Poder público operador | sem posição | 0/2 | - |
| Empresas / startups | sem posição | 0/3 | - |
| Pesquisa interdisciplinar | sem posição | 0/3 | - |
| Sociedade civil e direitos | sem posição | 0/3 | - |
| Trabalhadores / profissões | sem posição | 0/2 | - |
| Grupos diretamente afetados | sem posição | 0/2 | - |
| Infraestrutura / ambiente | sem posição | 0/2 | - |


Decisão: [ ] accept   [ ] modify   [ ] reject   [ ] defer

### P032 · modify · GM-20 (IA Brasil: IA no serviço público (CPQD, Serpro e Dataprev))

**IA Brasil: IA no serviço público condicionada a avaliação de impacto, contestação multicanal sob a LGPD e cláusulas de auditoria**

Redação proposta para GM-20: 'Iniciativa para aplicar IA em serviços públicos com empresas públicas de tecnologia (CPQD, Serpro e Dataprev, PBIA-DOC), cuja implantação de novos sistemas e continuidade operacional dos 37 sistemas federais já em produção (BRF-CTX-PUBSVC, IND-PUBLIC-AI-SYSTEMS) ficam condicionadas a três requisitos administrativos imediatos sob a LGPD vigente (GM-03, LGPD), independentemente da tramitação do PL 2338 (CTX-01, IND-PL2338-STATUS): (i) publicação de relatório de impacto à proteção de dados pessoais nos tratamentos automatizados que afetem acesso a direitos ou benefícios, corrigindo o déficit atual em que apenas 6 de 37 sistemas têm avaliação publicada (BRF-CTX-PUBSVC); (ii) oferta obrigatória de explicação compreensível e canal acessível de contestação e revisão de decisões tomadas unicamente com base em tratamento automatizado (GM-03, LGPD), com acesso multicanal e presencial para mitigar a desigualdade regional de conectividade (CF-11), sanando o quadro de 35 sistemas sem contestação humana documentada e as negativas automatizadas sem explicação em programas sociais (BRF-POS-AFF); e (iii) cláusulas padrão em contratações públicas exigindo acesso a registros para auditoria pela ANPD e controle externo (GM-13, CF-13, EBIA-TCU) e portabilidade para evitar dependência de fornecedores e nuvens estrangeiras (BRF-POS-PUBOP, CF-12).' Quem é afetado: beneficiários de serviços públicos, órgãos federais contratantes, CPQD, Serpro, Dataprev e fornecedores de tecnologia. Evidência que mudaria esta posição: auditoria do TCU (EBIA-TCU) demonstrando que os 37 sistemas em produção não afetam direitos individuais ou já dispõem de salvaguardas equivalentes.

- Levantada por: regulators
- Sinais: propõe ajuste: 1 · sem posição: 7 estrato(s)
- Fontes: BRF-CTX-PUBSVC, BRF-CTX-GOVCAP, BRF-POS-REG, BRF-POS-AFF, LGPD, PL2338, EBIA-TCU, CTX-01, CTX-05, IND-PUBLIC-AI-SYSTEMS, GM-03, GM-07, GM-10, GM-13, GM-20 · traços de contexto: CF-01, CF-10, CF-13 · tensões: T5, T6

| Estrato | Posição | Assentos | Argumento |
|---|---|---|---|
| Reguladores / fiscalização | propõe ajuste | 1/3 | a favor: O componente GM-20 promove a aplicação de IA em serviços públicos via empresas estatais de tecnologia, mas o modelo trata a avaliação de impacto e a revisão humana apenas como mecanismos propostos e frágeis (GM-07, GM-1… / propõe ajuste: Redação proposta para GM-20: 'Iniciativa para aplicar IA em serviços públicos com empresas públicas de tecnologia (CPQD, Serpro e Dataprev, PBIA-DOC), cuja implantação de novos sistemas e continuidade operacional dos 37… |
| Poder público operador | sem posição | 0/2 | - |
| Empresas / startups | sem posição | 0/3 | - |
| Pesquisa interdisciplinar | sem posição | 0/3 | - |
| Sociedade civil e direitos | sem posição | 0/3 | - |
| Trabalhadores / profissões | sem posição | 0/2 | - |
| Grupos diretamente afetados | sem posição | 0/2 | - |
| Infraestrutura / ambiente | sem posição | 0/2 | - |


Decisão: [ ] accept   [ ] modify   [ ] reject   [ ] defer

### P034 · modify · GM-02 (Plano Brasileiro de IA (PBIA) 2024-2028)

**Decisão pública sobre continuidade após 2028**

Redação proposta para GM-02: «O PBIA publicará, antes do encerramento do ciclo 2024–2028, cenários de continuidade pós-2028 e revisará anualmente fontes, custos recorrentes e resultados. Cada cenário explicitará recursos necessários para pesquisa, avaliação independente e supervisão, bem como escolhas em caso de restrição orçamentária. A proposta dependerá das decisões orçamentárias competentes; o financiamento futuro não está assegurado.» A comparação entre custos e resultados poderá alterar a prioridade recomendada para cada capacidade.

- Levantada por: research
- Sinais: a favor: 1 · propõe ajuste: 1 · sem posição: 6 estrato(s); genérica: serviria a qualquer país
- Fontes: GM-02, PBIA-DOC, PBIA-BUDGET, CTX-02, CTX-03, BRF-POS-RES · tensões: T1

| Estrato | Posição | Assentos | Argumento |
|---|---|---|---|
| Reguladores / fiscalização | sem posição | 0/3 | - |
| Poder público operador | sem posição | 0/2 | - |
| Empresas / startups | sem posição | 0/3 | - |
| Pesquisa interdisciplinar | propõe ajuste | 1/3 | a favor: O GM-02 prevê recursos até 2028, mas não uma decisão pública sobre continuidade depois desse ciclo. Acrescentar uma revisão anual das fontes de financiamento e um plano plurianual que explicite quais capacidades de pesq… / propõe ajuste: Redação proposta para GM-02: «O PBIA publicará, antes do encerramento do ciclo 2024–2028, cenários de continuidade pós-2028 e revisará anualmente fontes, custos recorrentes e resultados. Cada cenário explicitará recurso… |
| Sociedade civil e direitos | sem posição | 0/3 | - |
| Trabalhadores / profissões | sem posição | 0/2 | - |
| Grupos diretamente afetados | sem posição | 0/2 | - |
| Infraestrutura / ambiente | a favor | 1/2 | a favor: Apoio a revisão plurianual que explicite escolhas entre pesquisa, avaliação e supervisão: o orçamento previsto para o ciclo não é garantia de custeio posterior. É importante incluir operação, energia e reposição de infr… |


Decisão: [ ] accept   [ ] modify   [ ] reject   [ ] defer

### P035 · modify · GM-15 (Grupo de trabalho interministerial do PBIA, coordenado pelo MCTI)

**Avaliação independente além do acompanhamento de execução**

Redação proposta para GM-15: «O relatório anual do grupo interministerial distinguirá ações iniciadas, entregas verificáveis e efeitos ainda não demonstrados. O acompanhamento será complementado por avaliações periódicas conduzidas por equipes sem responsabilidade pela execução ou seleção dos projetos avaliados, com método, critérios de seleção e dados de acompanhamento publicáveis, resguardados dados protegidos. Divergências entre fontes sobre a execução serão registradas e reconciliadas, não convertidas automaticamente em resultados.» Evidência que mudaria o desenho: demonstração de que o acompanhamento existente já oferece independência e medidas verificáveis de efeitos.

- Levantada por: research
- Sinais: propõe ajuste: 1 · sem posição: 7 estrato(s); genérica: serviria a qualquer país
- Fontes: GM-15, GM-16, PBIA-GOV, CTX-02, BRF-POS-RES · tensões: T1, T5

| Estrato | Posição | Assentos | Argumento |
|---|---|---|---|
| Reguladores / fiscalização | sem posição | 0/3 | - |
| Poder público operador | sem posição | 0/2 | - |
| Empresas / startups | sem posição | 0/3 | - |
| Pesquisa interdisciplinar | propõe ajuste | 1/3 | a favor: O relatório anual do grupo interministerial monitora a execução, mas não substitui avaliação independente dos efeitos do PBIA. Acrescentar ao GM-15 uma avaliação periódica com método e dados publicáveis, distinguindo aç… / propõe ajuste: Redação proposta para GM-15: «O relatório anual do grupo interministerial distinguirá ações iniciadas, entregas verificáveis e efeitos ainda não demonstrados. O acompanhamento será complementado por avaliações periódica… |
| Sociedade civil e direitos | sem posição | 0/3 | - |
| Trabalhadores / profissões | sem posição | 0/2 | - |
| Grupos diretamente afetados | sem posição | 0/2 | - |
| Infraestrutura / ambiente | sem posição | 0/2 | - |


Decisão: [ ] accept   [ ] modify   [ ] reject   [ ] defer

### P038 · add · participation

**Participação social permanente com consulta e resposta fundamentada**

Novo componente: Participação social permanente na governança de IA, sem substituir o Legislativo nem o mandato vigente da ANPD (GM-13). O grupo interministerial do PBIA (GM-15) passa a ter instância consultiva com assento da sociedade civil, de defesa do consumidor e de pessoas afetadas, sem poder de veto. Consultas públicas prévias, com prazo e resposta fundamentada, sobre (i) normas e guias de uso de IA no setor público, (ii) avaliações de impacto de sistemas federais de alto impacto e (iii) relatórios anuais do PBIA e do painel GM-16; contribuições e respostas são publicadas. Em 14/11/2026 a matriz registra gap absoluto em participation, o PL 2338 segue em tramitação (CTX-01; IND-PL2338-STATUS), o PBIA entra nos dois últimos anos (CTX-02) e a troca de governo ocorre em janeiro de 2027 (CTX-03). Evidência que mudaria a posição: ato normativo já existente que institua consulta com resposta fundamentada e assento formal.

- Levantada por: civilSociety
- Sinais: dividido: 1 · sem posição: 7 estrato(s); contestada; genérica: serviria a qualquer país
- Fontes: BRF-POS-CIV, CTX-01, CTX-02, CTX-03, IND-PL2338-STATUS, GM-15, GM-16, GM-05 · traços de contexto: CF-13 · tensões: T1

| Estrato | Posição | Assentos | Argumento |
|---|---|---|---|
| Reguladores / fiscalização | sem posição | 0/3 | - |
| Poder público operador | sem posição | 0/2 | - |
| Empresas / startups | sem posição | 0/3 | - |
| Pesquisa interdisciplinar | sem posição | 0/3 | - |
| Sociedade civil e direitos | dividido | 2/3 | a favor: Apoia-se a reivindicação de institucionalização de participação social permanente com devolutiva fundamentada. O desenho atual limita o acompanhamento a um grupo estritamente interministerial do Poder Executivo (GM-15, … / propõe ajuste: Novo componente: Participação social permanente na governança de IA, sem substituir o Legislativo nem o mandato vigente da ANPD (GM-13). O grupo interministerial do PBIA (GM-15) passa a ter instância consultiva com asse… |
| Trabalhadores / profissões | sem posição | 0/2 | - |
| Grupos diretamente afetados | sem posição | 0/2 | - |
| Infraestrutura / ambiente | sem posição | 0/2 | - |


Decisão: [ ] accept   [ ] modify   [ ] reject   [ ] defer

### P039 · modify · GM-10 (Avaliação de impacto algorítmico e direitos das pessoas afetadas)

**AIA em direitos como dever administrativo imediato na IA pública**

GM-10 deve dizer: (1) a avaliação prévia, a explicação e a contestação hoje descritas são hipótese de desenho, não obrigação confirmada no PL 2338, que permanece projeto (CTX-01; IND-PL2338-STATUS); (2) por ato administrativo dos órgãos federais, sistemas de IA já em produção que afetem acesso a benefícios, serviços ou sanções submetem-se de imediato a avaliação de impacto em direitos, com resumo público, atualização periódica e identificação do responsável; (3) a fila começa pelos sistemas sem avaliação publicada (no cenário de BRF-CTX-PUBSVC, 31 de 37). A LGPD (GM-03) cobre dados pessoais e o pedido de revisão de decisões unicamente automatizadas; não equivale a AIA de direitos nem antecipa o SIA (GM-05). Quem é afetado: beneficiários de programas sociais com negativas automatizadas sem explicação (BRF-POS-AFF). Evidência que mudaria a posição: lista oficial dos sistemas e o texto atualizado do PL na Câmara.

- Levantada por: civilSociety
- Sinais: propõe ajuste: 1 · sem posição: 7 estrato(s)
- Fontes: GM-10, GM-03, GM-07, BRF-CTX-PUBSVC, BRF-POS-AFF, BRF-POS-CIV, BRF-CTX-GOVCAP, CTX-01, IND-PUBLIC-AI-SYSTEMS, IND-AI-INSPECTORS, CF-05 · traços de contexto: CF-05 · tensões: T4, T5

| Estrato | Posição | Assentos | Argumento |
|---|---|---|---|
| Reguladores / fiscalização | sem posição | 0/3 | - |
| Poder público operador | sem posição | 0/2 | - |
| Empresas / startups | sem posição | 0/3 | - |
| Pesquisa interdisciplinar | sem posição | 0/3 | - |
| Sociedade civil e direitos | propõe ajuste | 1/3 | a favor: GM-10 é o único componente de impact-assessment, com cobertura apenas inferida e status proposed — não é obrigação vigente. BRF-CTX-PUBSVC registra 37 sistemas federais em produção e só 6 com avaliação de impacto public… / propõe ajuste: GM-10 deve dizer: (1) a avaliação prévia, a explicação e a contestação hoje descritas são hipótese de desenho, não obrigação confirmada no PL 2338, que permanece projeto (CTX-01; IND-PL2338-STATUS); (2) por ato administ… |
| Trabalhadores / profissões | sem posição | 0/2 | - |
| Grupos diretamente afetados | sem posição | 0/2 | - |
| Infraestrutura / ambiente | sem posição | 0/2 | - |


Decisão: [ ] accept   [ ] modify   [ ] reject   [ ] defer

### P042 · modify · GM-20 (IA Brasil: IA no serviço público (CPQD, Serpro e Dataprev))

**Compras públicas de IA com portabilidade, saída e dever de diligência do gestor**

Novo componente de política administrativa de compras, sem depender da vigência do PL 2338, que em 14/11/2026 segue em tramitação e não é obrigação (CTX-01, GM-04, status proposed). O modelo cobre IA no serviço público por fomento (GM-20 e o eixo de GM-02) e não trata a contratação. O componente exige, no edital e no contrato de sistema de IA usado em serviço público: separação documentável entre o dever de diligência do gestor (especificar uso, dados, critério de aceite e canal de contestação) e a obrigação do fornecedor (entregar logs, documentação e correção); portabilidade de dados operacionais, prompts, logs e documentação em formato reaproveitável pelo órgão, com plano de saída, prazo e custo estimado, para reduzir a dependência de fornecedor único relatada pelos operadores (BRF-POS-PUBOP); acesso do contratante a logs e documentação bastantes para controle externo (EBIA-TCU, CF-13), sem imputar ao gestor a explicação do que o contrato não previu; quando o processamento estiver em nuvem de controle estrangeiro (IND-FOREIGN-COMPUTE-SHARE 0,85 e BRF-CTX-COMPUTE, premissas fictícias; CF-12), declaração de quem responde pela continuidade e de contingência compatível com o orçamento anual. Sistema que não nega benefício, crédito ou acesso essencial pode ser contratado só com plano de saída e separação de deveres. Sistema que nega esses bens não se renova sem canal de contestação documentado (BRF-CTX-PUBSVC: 2 de 37 com canal, premissa fictícia). A posição muda se minuta de órgão de controle já impuser esse pacote ou se a lei de licitações vigente, não reproduzida neste pacote, já o exigir: não se afirma artigo ausente do material.

- Levantada por: publicOperators
- Sinais: a favor: 2 · propõe ajuste: 1 · sem posição: 5 estrato(s); genérica: serviria a qualquer país
- Fontes: BRF-POS-PUBOP, BRF-CTX-PUBSVC, BRF-CTX-COMPUTE, IND-FOREIGN-COMPUTE-SHARE, CF-12, GM-20, GM-04 · traços de contexto: CF-12 · tensões: T2

| Estrato | Posição | Assentos | Argumento |
|---|---|---|---|
| Reguladores / fiscalização | a favor | 1/3 | a favor: Apoio incluir em GM-20, nas futuras contratações públicas de IA, requisitos verificáveis de portabilidade, saída do fornecedor e acesso a registros necessários à fiscalização. O componente promove o uso, mas não descrev… |
| Poder público operador | propõe ajuste | 2/2 | propõe ajuste: Novo componente: 'Regime de contratação pública de IA'. Redação proposta: toda contratação de sistema de IA por órgão federal ou empresa pública de TI, feita sob a lei de licitações vigente e o orçamento anual, deve inc… / propõe ajuste: Novo componente de política administrativa de compras, sem depender da vigência do PL 2338, que em 14/11/2026 segue em tramitação e não é obrigação (CTX-01, GM-04, status proposed). O modelo cobre IA no serviço público … |
| Empresas / startups | a favor | 1/3 | a favor: Apoio explicitar portabilidade, saída contratual e acesso a registros auditáveis nas compras de IA: GM-20 fomenta aplicações públicas, mas não descreve essas condições. Elas podem reduzir dependência de fornecedor para … |
| Pesquisa interdisciplinar | sem posição | 0/3 | - |
| Sociedade civil e direitos | sem posição | 0/3 | - |
| Trabalhadores / profissões | sem posição | 0/2 | - |
| Grupos diretamente afetados | sem posição | 0/2 | - |
| Infraestrutura / ambiente | sem posição | 0/2 | - |


Decisão: [ ] accept   [ ] modify   [ ] reject   [ ] defer

### P044 · modify · GM-02 (Plano Brasileiro de IA (PBIA) 2024-2028)

**Custeio recorrente e saída dos sistemas de IA já em produção**

Modificar GM-02 para separar o envelope do ciclo 2024-2028 do custeio de sistemas já em operação. O que está documentado é cerca de R$ 23,03 bilhões até 2028, de fontes mistas e sujeitos à programação anual (PBIA-BUDGET, PBIA-AXES, IND-PBIA-BUDGET-BRL-BN). O ciclo entra nos dois últimos anos (CTX-02) e o governo seguinte assume em janeiro de 2027 (CTX-03). GM-22 é crédito à inovação empresarial, não manutenção de sistema estatal. Acrescentar ao componente: linha de custeio recorrente de licenças, nuvem, manutenção e equipe, separada do investimento em projeto novo e explicitada no relatório anual do grupo do MCTI (GM-15, PBIA-GOV); inventário público, antes da posse de 2027, dos sistemas já em produção com custo anual, fornecedor e existência ou ausência de cláusula de saída (BRF-CTX-PUBSVC, IND-PUBLIC-AI-SYSTEMS, 37 sistemas, premissa fictícia); regra de prioridade se o pós-2028 encolher, protegendo primeiro a operação dos sistemas que já decidem acesso a serviço, não a carteira de experimentos. IND-POST2028-FUNDING igual a 1,0 é premissa fictícia e não autoriza tratar a continuidade como assegurada. A posição muda se a programação orçamentária publicada já separar esse custeio do crédito de GM-22.

- Levantada por: publicOperators
- Sinais: propõe ajuste: 1 · sem posição: 7 estrato(s)
- Fontes: GM-02, CTX-02, CTX-03, IND-POST2028-FUNDING, BRF-CTX-PUBSVC, PBIA-DOC, BRF-POS-PUBOP · tensões: T1

| Estrato | Posição | Assentos | Argumento |
|---|---|---|---|
| Reguladores / fiscalização | sem posição | 0/3 | - |
| Poder público operador | propõe ajuste | 2/2 | propõe ajuste: Modificar GM-02, acrescentando: 'O plano mantém inventário público dos sistemas de IA em produção no serviço federal, com custo recorrente anual (nuvem, licenças, manutenção e equipe), fonte orçamentária e plano de cont… / propõe ajuste: Modificar GM-02 para separar o envelope do ciclo 2024-2028 do custeio de sistemas já em operação. O que está documentado é cerca de R$ 23,03 bilhões até 2028, de fontes mistas e sujeitos à programação anual (PBIA-BUDGET… |
| Empresas / startups | sem posição | 0/3 | - |
| Pesquisa interdisciplinar | sem posição | 0/3 | - |
| Sociedade civil e direitos | sem posição | 0/3 | - |
| Trabalhadores / profissões | sem posição | 0/2 | - |
| Grupos diretamente afetados | sem posição | 0/2 | - |
| Infraestrutura / ambiente | sem posição | 0/2 | - |


Decisão: [ ] accept   [ ] modify   [ ] reject   [ ] defer

### P045 · add · enforcement-capacity

**Piso de capacidade e protocolo de fiscalização escalonada**

Novo componente, não norma: o conselho só propõe. Deve dizer que listar autoridades — GM-13 no mandato vigente da LGPD, GM-14 nas competências setoriais e GM-05 ainda proposed — não equivale a capacidade de fiscalização. Enquanto o PL 2338 não for obrigação vigente (CTX-01, IND-PL2338-STATUS), o eixo de apoio regulatório do PBIA (GM-02, PBIA-AXES, CTX-04, GM-15) publica, antes da posse de janeiro de 2027 (CTX-03) e no ciclo que termina em 2028 (CTX-02): critérios públicos de priorização por dano a direito, número de pessoas afetadas e incidentes; estimativa da carga por órgão já competente; e piso de pessoal e orçamento de supervisão separado do fomento à computação, sem o qual não se amplia o conjunto de sistemas a supervisionar. Não cria sanção nem competência nova; fiscaliza-se só o que a LGPD e as competências setoriais vigentes já permitem (GM-03, LGPD). No mundo simulado, 140 servidores e 18% dos órgãos com unidade de governança (CTX-05, IND-AI-INSPECTORS, BRF-CTX-GOVCAP) são premissa fictícia. BRF-POS-REG pede regulação por risco, fiscalização escalonada e alerta o déficit. Interesse institucional em mandato e orçamento é declarado: o piso adia obrigação, não amplia competência. Afeta quem fiscaliza e quem opera sistemas públicos. A posição muda se quadro, orçamento e carga oficiais divergirem dessa premissa.

- Levantada por: regulators
- Sinais: propõe ajuste: 1 · sem posição: 7 estrato(s)
- Fontes: BRF-POS-REG, BRF-CTX-GOVCAP, PL2338, LGPD, PBIA-AXES, CTX-01, CTX-02, CTX-03, IND-AI-INSPECTORS, IND-PL2338-STATUS, GM-02, GM-03, GM-05, GM-13, GM-14 · traços de contexto: CF-10 · tensões: T1, T5

| Estrato | Posição | Assentos | Argumento |
|---|---|---|---|
| Reguladores / fiscalização | propõe ajuste | 1/3 | a favor: O modelo lista quem poderia supervisionar — ANPD no mandato vigente da LGPD (GM-13, GM-03), reguladores setoriais (GM-14) e o SIA ainda proposed (GM-05) — mas não trata a capacidade como restrição de desenho. BRF-POS-RE… / propõe ajuste: Novo componente, não norma: o conselho só propõe. Deve dizer que listar autoridades — GM-13 no mandato vigente da LGPD, GM-14 nas competências setoriais e GM-05 ainda proposed — não equivale a capacidade de fiscalização… |
| Poder público operador | sem posição | 0/2 | - |
| Empresas / startups | sem posição | 0/3 | - |
| Pesquisa interdisciplinar | sem posição | 0/3 | - |
| Sociedade civil e direitos | sem posição | 0/3 | - |
| Trabalhadores / profissões | sem posição | 0/2 | - |
| Grupos diretamente afetados | sem posição | 0/2 | - |
| Infraestrutura / ambiente | sem posição | 0/2 | - |


Decisão: [ ] accept   [ ] modify   [ ] reject   [ ] defer

### P048 · modify · GM-20 (IA Brasil: IA no serviço público (CPQD, Serpro e Dataprev))

**Expansão de IA pública com contestação, sem desligar a triagem em curso**

Modificar GM-20 para condicionar a expansão, não a continuidade da triagem já em curso. O componente fomenta IA em serviços via CPQD, Serpro e Dataprev sem regra de contestação. No mundo simulado há 37 sistemas federais em produção, 6 com avaliação de impacto publicada e 2 com canal de contestação humana (BRF-CTX-PUBSVC, IND-PUBLIC-AI-SYSTEMS); BRF-POS-AFF relata negativas automatizadas sem explicação. Desligar os sistemas sem canal, como barreira prévia absoluta, interrompe atendimento que o orçamento anual e a premissa de 140 servidores de fiscalização (IND-AI-INSPECTORS, CTX-05) não recompõem. Redação proposta: novas contratações e ampliações que neguem benefício ou acesso essencial só avançam com responsável identificado, comunicação compreensível da negativa e canal de contestação com protocolo e prazo; sistemas já em produção entram em plano de adequação com prazo público, prioridade para programa social, sem desligar triagem que não nega esse acesso enquanto o plano corre; onde a decisão decorra unicamente de tratamento automatizado de dados pessoais, aplicar o regime vigente da LGPD (GM-03), isto é, o direito de solicitar revisão, sem equipará-lo a revisão humana universal já garantida e sem tratar a avaliação de impacto de GM-10 como obrigação vigente: GM-10 é mecanismo proposto de conteúdo inferido e o PL 2338 não está em vigor (CTX-01, GM-04, GM-10). O custo do canal entra no contrato, não como ação nova do PBIA. A posição muda se norma administrativa vigente já impuser avaliação integral prévia a todo sistema em produção, ou se o plano faseado deixar sem via quem já recebe negativa sem explicação.

- Levantada por: affectedGroups
- Sinais: a favor: 2 · propõe ajuste: 1 · dividido: 1 · sem posição: 4 estrato(s); contestada
- Fontes: BRF-POS-AFF, BRF-CTX-PUBSVC, LGPD, CTX-01, IND-PL2338-STATUS, IND-PUBLIC-AI-SYSTEMS, GM-03, GM-04, GM-10, GM-20 · traços de contexto: CF-01 · tensões: T6

| Estrato | Posição | Assentos | Argumento |
|---|---|---|---|
| Reguladores / fiscalização | a favor | 1/3 | a favor: Apoio C0138-R2. Contestação operacional não pode esperar GM-10 nem o PL 2338 (CTX-01, IND-PL2338-STATUS). A LGPD já prevê revisão de decisão tomada unicamente com base em tratamento automatizado (GM-03, GM-13). O descom… |
| Poder público operador | propõe ajuste | 1/2 | propõe ajuste: Modificar GM-20 para condicionar a expansão, não a continuidade da triagem já em curso. O componente fomenta IA em serviços via CPQD, Serpro e Dataprev sem regra de contestação. No mundo simulado há 37 sistemas federais… |
| Empresas / startups | sem posição | 0/3 | - |
| Pesquisa interdisciplinar | sem posição | 0/3 | - |
| Sociedade civil e direitos | a favor | 1/3 | a favor: Apoio: a contestação operacional é exigível hoje pela LGPD (GM-03), sem esperar o GM-10, que é proposto. O argumento usa o dado mais forte do pacote: 37 sistemas em produção e só 2 com canal de contestação humana docume… |
| Trabalhadores / profissões | sem posição | 0/2 | - |
| Grupos diretamente afetados | dividido | 2/2 | a favor: Apoia-se a tese de condicionar a expansão de IA no setor público (GM-20) à existência operacional prévia de canais acessíveis de contestação. O descompasso em que apenas 2 dos 37 sistemas federais em operação possuem ca… / propõe ajuste: Redação proposta para GM-20: a iniciativa IA Brasil (CPQD, Serpro e Dataprev) permanece, mas nova implantação ou expansão de sistema federal que decida sobre acesso a direitos sociais só opera com, no ato da negativa, (… |
| Infraestrutura / ambiente | sem posição | 0/2 | - |

- Sob `pl2338-stalled`: O achado continua válido: sem marco geral aprovado, a necessidade operacional de contestação não desaparece. Como proposta para novas implantações de IA que decidam acesso a direitos sociais, o órgão contratante deveria identificar o respon

Decisão: [ ] accept   [ ] modify   [ ] reject   [ ] defer

### P049 · add · regional-inequality

**Via presencial ou telefônica de contestação onde o acesso digital é desigual**

Novo componente operacional para a lacuna de desigualdade regional, que nenhum GM cobre. A contestação de negativa automatizada não pode ter o gov.br como única porta. CF-11 é hipótese de trabalho, não achado: menor cobertura de acesso no Norte e no Nordeste. BRF-POS-AFF relata dificuldade de contestação; BRF-CTX-PUBSVC registra canal humano documentado em 2 de 37 sistemas (premissa fictícia). CF-01, asserção de contexto sobre gov.br e Pix em escala, pode ser o registro do protocolo, não a exclusão das outras vias. O componente exige, nos sistemas que negam benefício ou acesso essencial, ao menos uma via presencial ou telefônica no mesmo prazo da via digital, protocolada no órgão que decide, sem criar sistema nacional nem unidade de governança onde ela não existe (18% dos órgãos federais com unidade, BRF-CTX-GOVCAP, premissa fictícia). O custo cabe no orçamento anual do operador. A razão, do lado do gestor, é segurança jurídica diante do controle externo (CF-13, EBIA-TCU): negativa sem via utilizável vira achado de controle, não ganho de produtividade. A posição muda se a cobertura de contestação presencial já for equivalente entre regiões ou se a via telefônica for inviável no orçamento dos órgãos que já decidem benefício por IA.

- Levantada por: affectedGroups
- Sinais: a favor: 1 · propõe ajuste: 1 · dividido: 2 · sem posição: 4 estrato(s); contestada; genérica: serviria a qualquer país
- Fontes: BRF-POS-AFF, BRF-CTX-PUBSVC, CF-11, CF-01 · traços de contexto: CF-11, CF-01 · tensões: T6, T3

| Estrato | Posição | Assentos | Argumento |
|---|---|---|---|
| Reguladores / fiscalização | sem posição | 0/3 | - |
| Poder público operador | propõe ajuste | 1/2 | propõe ajuste: Novo componente operacional para a lacuna de desigualdade regional, que nenhum GM cobre. A contestação de negativa automatizada não pode ter o gov.br como única porta. CF-11 é hipótese de trabalho, não achado: menor cob… |
| Empresas / startups | sem posição | 0/3 | - |
| Pesquisa interdisciplinar | sem posição | 0/3 | - |
| Sociedade civil e direitos | dividido | 3/3 | propõe ajuste: Adicionar diretriz de acessibilidade e mitigação da desigualdade regional que proíba a imposição de barramento exclusivamente digital para contestação e explicação de decisões algorítmicas, assegurando a manutenção obri… / propõe ajuste: Novo componente: atendimento e contestação multicanal da IA pública, para não converter gov.br em via exclusiva. Toda negativa ou restrição automatizada em serviço federal deve oferecer, com o mesmo prazo rastreável, (i… |
| Trabalhadores / profissões | a favor | 1/2 | a favor: Apoio a contestação multicanal, com canais presenciais e telefônicos além do gov.br. Beneficiários e trabalhadores de regiões com menor cobertura digital (CF-11) ficariam sem via se o canal fosse só digital. O mesmo val… |
| Grupos diretamente afetados | dividido | 2/2 | a favor: Apoia-se a constatação de que a contestação exclusivamente digital agrava a vulnerabilidade de quem já enfrenta negativas automatizadas sem explicação (BRF-POS-AFF). Em regiões com menor cobertura e carência de conectiv… / propõe ajuste: Novo componente (lacuna da matriz em regional-inequality): contestação de decisão automatizada sobre direitos sociais com equivalência entre canais digital, telefônico e presencial. Conta no gov.br, aplicativo ou conect… |
| Infraestrutura / ambiente | sem posição | 0/2 | - |


Decisão: [ ] accept   [ ] modify   [ ] reject   [ ] defer

### P052 · add · energy-environment

**Planejamento de energia, transmissão e água para computação intensiva**

Adicionar componente 'Planejamento de energia, transmissão e água para computação intensiva': antes de conceder incentivos ou capacidade pública (GM-17) a novos data centers, exigir estimativa pública de capacidade de transmissão no local, eletricidade adicional, consumo de água e impactos locais, com revisão periódica. A matriz renovável (CF-02) não basta, pois a demanda de data centers cresce 18% a.a. (BRF-CTX-COMPUTE) e há gargalo de transmissão (BRF-POS-INF). Divulgar os dados por região, para que a computação não concentre carga e benefício. Evidência que mudaria a posição: estudo de transmissão mostrando folga na rede. Declaro conflito de interesse: operadores se beneficiam de incentivos.

- Levantada por: infrastructure
- Sinais: propõe ajuste: 2 · sem posição: 6 estrato(s)
- Fontes: BRF-POS-INF, BRF-CTX-COMPUTE · traços de contexto: CF-02 · tensões: T2

| Estrato | Posição | Assentos | Argumento |
|---|---|---|---|
| Reguladores / fiscalização | sem posição | 0/3 | - |
| Poder público operador | sem posição | 0/2 | - |
| Empresas / startups | propõe ajuste | 1/3 | propõe ajuste: Adicionar um componente de energia e ambiente (topic energy-environment, junto ao GM-17): antes de incentivos públicos a novos projetos de computação intensiva, exigir estimativa pública de consumo de energia e água e d… |
| Pesquisa interdisciplinar | sem posição | 0/3 | - |
| Sociedade civil e direitos | sem posição | 0/3 | - |
| Trabalhadores / profissões | sem posição | 0/2 | - |
| Grupos diretamente afetados | sem posição | 0/2 | - |
| Infraestrutura / ambiente | propõe ajuste | 1/2 | a favor: Omissão (Q1): energia e transmissão não têm nenhum componente no modelo (lacuna na matriz). Isso importa agora porque a matriz renovável (CF-02) é vantagem, mas o estudo setorial aponta gargalo de transmissão e a demand… / propõe ajuste: Adicionar componente 'Planejamento de energia, transmissão e água para computação intensiva': antes de conceder incentivos ou capacidade pública (GM-17) a novos data centers, exigir estimativa pública de capacidade de t… |


Decisão: [ ] accept   [ ] modify   [ ] reject   [ ] defer

### P053 · modify · GM-17 (Infraestrutura nacional de computação (supercomputador e armazenamento))

**Omissão parcial (Q1): a matriz marca funding-continuity como coberta (GM-02, GM-**

Omissão parcial (Q1): a matriz marca funding-continuity como coberta (GM-02, GM-22), mas ambos são do ciclo do PBIA, que acaba em 2028, e a premissa do modelo admite isso. O supercomputador (GM-17) e a infraestrutura têm vida útil, custo de operação e energia que passam de 2028. A cobertura é de aparência: o indicador fictício de pós-2028 é 1,0 do ciclo atual, sem instrumento que o garanta (IND-POST2028-FUNDING), com transição de governo em jan/2027 (CTX-03) e execução do PBIA divergente entre fontes (CTX-02). Proposta: modificar GM-02 e GM-17 para incluir custeio operacional plurianual e regra de prioridade se o orçamento encolher, protegendo operação da infraestrutura e capacidade de supervisão (T1). Evidência que mudaria minha posição: previsão orçamentária pós-2028 já vinculada.

- Levantada por: infrastructure
- Sinais: a favor: 2 · sem posição: 6 estrato(s)
- Fontes: PBIA-HPC, PBIA-BUDGET · tensões: T1

| Estrato | Posição | Assentos | Argumento |
|---|---|---|---|
| Reguladores / fiscalização | sem posição | 0/3 | - |
| Poder público operador | sem posição | 0/2 | - |
| Empresas / startups | sem posição | 0/3 | - |
| Pesquisa interdisciplinar | a favor | 1/3 | a favor: Apoia-se o diagnóstico de que a cobertura de financiamento e continuidade atribuída aos componentes GM-02 e GM-22 omite o custeio operacional pós-2028 da infraestrutura nacional de supercomputação (GM-17, PBIA-HPC). Em … |
| Sociedade civil e direitos | sem posição | 0/3 | - |
| Trabalhadores / profissões | sem posição | 0/2 | - |
| Grupos diretamente afetados | sem posição | 0/2 | - |
| Infraestrutura / ambiente | a favor | 1/2 | a favor: Omissão parcial (Q1): a matriz marca funding-continuity como coberta (GM-02, GM-22), mas ambos são do ciclo do PBIA, que acaba em 2028, e a premissa do modelo admite isso. O supercomputador (GM-17) e a infraestrutura tê… |

- Sob `pl2338-stalled`: Hipótese de ramo: sem marco legal em 2027, minha omissão sobre continuidade pós-2028 de GM-17 permanece válida e pesa mais. Sem lei, a infraestrutura nacional depende só de portaria de plano e orçamento anual (PBIA-BUDGET). O custeio de ope

Decisão: [ ] accept   [ ] modify   [ ] reject   [ ] defer

### P054 · modify · GM-17 (Infraestrutura nacional de computação (supercomputador e armazenamento))

**Omissão (Q1): GM-17 trata soberania como computação nacional, mas 85% da GPU usa**

Omissão (Q1): GM-17 trata soberania como computação nacional, mas 85% da GPU usada por empresas nacionais está em nuvem estrangeira e há dependência de aceleradores importados (IND-FOREIGN-COMPUTE-SHARE, CF-12, BRF-POS-INF). Um supercomputador isolado não muda esse perfil de uso. Proposta: modificar GM-17 e a compra pública (GM-20) para incluir portabilidade, multinuvem, diversificação de fornecedores e regras de localização por sensibilidade do dado, em vez de meta de autarquia. Riscos: custo maior e limite imposto pela cadeia global de semicondutores, que não se controla. Há conflito de interesse meu: incentivos a data centers.

- Levantada por: infrastructure
- Sinais: a favor: 1 · sem posição: 7 estrato(s); só o estrato autor se pronunciou
- Fontes: BRF-POS-INF, BRF-CTX-COMPUTE · traços de contexto: CF-12 · tensões: T2

| Estrato | Posição | Assentos | Argumento |
|---|---|---|---|
| Reguladores / fiscalização | sem posição | 0/3 | - |
| Poder público operador | sem posição | 0/2 | - |
| Empresas / startups | sem posição | 0/3 | - |
| Pesquisa interdisciplinar | sem posição | 0/3 | - |
| Sociedade civil e direitos | sem posição | 0/3 | - |
| Trabalhadores / profissões | sem posição | 0/2 | - |
| Grupos diretamente afetados | sem posição | 0/2 | - |
| Infraestrutura / ambiente | a favor | 1/2 | a favor: Omissão (Q1): GM-17 trata soberania como computação nacional, mas 85% da GPU usada por empresas nacionais está em nuvem estrangeira e há dependência de aceleradores importados (IND-FOREIGN-COMPUTE-SHARE, CF-12, BRF-POS-… |

- Sob `pl2338-approved`: Incerteza no ramo de aprovação do PL 2338 sem alterações: meu achado sobre soberania computacional (85% da GPU em nuvem estrangeira, CF-12) não depende do PL, então segue válido. Não sei se o texto aprovado alteraria algo sobre infraestrutu

Decisão: [ ] accept   [ ] modify   [ ] reject   [ ] defer

### P055 · modify · GM-02 (Plano Brasileiro de IA (PBIA) 2024-2028)

**Decisão orçamentária pós-2028, sem blindar chamadas nem beneficiários**

O PBIA 2024-2028 permanece ciclo de fomento, com cerca de R$ 23,03 bilhões de orçamento, FNDCT e contrapartidas privadas sujeitos à programação anual (PBIA-BUDGET, PBIA-AXES, PBIA-DOC), e deixa de contar como regra de continuidade. Portaria de plano não vincula o orçamento do governo que assume em janeiro de 2027 (CTX-03). No primeiro exercício desse governo, a autoridade orçamentária competente publica decisão explícita sobre o que segue após 2028, separando: (i) custos de operação já contratados da infraestrutura científica, inclusive o supercomputador (PBIA-HPC); (ii) avaliação independente e microdados abertos de execução; (iii) novas chamadas discricionárias. Se o recurso encolher, protegem-se primeiro (ii) e os custos já contratados de (i); chamadas novas não são blindadas. Beneficiários do plano, inclusive redes de pesquisa, não recebem cota. A premissa fictícia IND-POST2028-FUNDING não é evidência. A divergência de execução (CTX-02) publica-se por ação, distinguindo iniciada e entregue. Mudaria a proposta norma orçamentária já vigente que imponha essa escolha, ou auditoria que mostre os custos pós-2028 já cobertos.

- Levantada por: research
- Sinais: a favor: 1 · propõe ajuste: 1 · dividido: 1 · sem posição: 5 estrato(s); contestada
- Fontes: PBIA-DOC, PBIA-BUDGET, PBIA-AXES, CTX-02, CTX-03, BRF-POS-RES · tensões: T1

| Estrato | Posição | Assentos | Argumento |
|---|---|---|---|
| Reguladores / fiscalização | sem posição | 0/3 | - |
| Poder público operador | sem posição | 0/2 | - |
| Empresas / startups | propõe ajuste | 1/3 | propõe ajuste: Modificar GM-02 e GM-22 para exigir, antes do fim do ciclo, uma decisão pública de continuidade com plano plurianual que diga o que se preserva depois de 2028: custeio do GM-17, supervisão e avaliação independente, e li… |
| Pesquisa interdisciplinar | dividido | 2/3 | a favor: Concordo com a distinção entre orçamento do ciclo e continuidade pós-2028: GM-02 prevê recursos até 2028, sujeitos à programação anual, mas não explicita uma decisão de custeio posterior. Na transição de governo, uma re… / propõe ajuste: O PBIA 2024-2028 permanece ciclo de fomento, com cerca de R$ 23,03 bilhões de orçamento, FNDCT e contrapartidas privadas sujeitos à programação anual (PBIA-BUDGET, PBIA-AXES, PBIA-DOC), e deixa de contar como regra de c… |
| Sociedade civil e direitos | sem posição | 0/3 | - |
| Trabalhadores / profissões | sem posição | 0/2 | - |
| Grupos diretamente afetados | sem posição | 0/2 | - |
| Infraestrutura / ambiente | a favor | 1/2 | a favor: Apoio C0146-R2: o que existe é o envelope do PBIA de 2024-2028 (PBIA-BUDGET), e não uma regra de continuidade que sobreviva ao fim do plano e à troca de governo em janeiro de 2027 (CTX-03). Do meu estrato: a infraestrut… / a favor: Apoio C0146-R2: o envelope de R$ 23,03 bi (PBIA-BUDGET) é do ciclo 2024-2028 e não é regra de continuidade. A infraestrutura de GM-17 tem custo de operação e energia que passa de 2028. Proponho que a regra pós-2028 rese… |


Decisão: [ ] accept   [ ] modify   [ ] reject   [ ] defer

### P056 · modify · GM-15 (Grupo de trabalho interministerial do PBIA, coordenado pelo MCTI)

**Avaliação independente separada do relatório do MCTI**

O grupo interministerial coordenado pelo MCTI segue monitorando a execução e publicando o relatório anual (PBIA-GOV, CTX-04). Esse relatório não é avaliação de impacto do plano. Acrescenta-se avaliação periódica independente, com método público e microdados publicáveis no painel GM-16, que separa ação iniciada, entrega e efeito observável sobre pesquisa, serviço público e direitos. Quem executa a ação não a avalia. O Centro de Transparência Algorítmica (GM-21), financiado pelo plano, pode apoiar o método e não pode ser o único avaliador. O acompanhamento do TCU sobre a EBIA (EBIA-TCU) permanece controle externo distinto. A divergência entre 30-35% e 56% de execução (CTX-02) não se resolve com percentual agregado. Mudaria a proposta demonstração de que o relatório do MCTI já é feito por avaliador sem vínculo de execução e já separa entrega de efeito.

- Levantada por: research
- Sinais: dividido: 1 · sem posição: 7 estrato(s); contestada
- Fontes: PBIA-GOV, PBIA-AXES, EBIA-TCU, CTX-02, CTX-04, BRF-POS-RES, GM-21 · traços de contexto: CF-13 · tensões: T1

| Estrato | Posição | Assentos | Argumento |
|---|---|---|---|
| Reguladores / fiscalização | sem posição | 0/3 | - |
| Poder público operador | sem posição | 0/2 | - |
| Empresas / startups | sem posição | 0/3 | - |
| Pesquisa interdisciplinar | dividido | 2/3 | a favor: Apoio a distinção entre acompanhar execução e avaliar efeitos: o relatório anual do grupo interministerial e o painel do PBIA não demonstram, por si, avaliação independente. A divergência nos relatos de execução reforça… / propõe ajuste: O grupo interministerial coordenado pelo MCTI segue monitorando a execução e publicando o relatório anual (PBIA-GOV, CTX-04). Esse relatório não é avaliação de impacto do plano. Acrescenta-se avaliação periódica indepen… |
| Sociedade civil e direitos | sem posição | 0/3 | - |
| Trabalhadores / profissões | sem posição | 0/2 | - |
| Grupos diretamente afetados | sem posição | 0/2 | - |
| Infraestrutura / ambiente | sem posição | 0/2 | - |


Decisão: [ ] accept   [ ] modify   [ ] reject   [ ] defer

### P059 · modify · GM-17 (Infraestrutura nacional de computação (supercomputador e armazenamento))

**Acesso competitivo, portabilidade e continuidade da infraestrutura nacional de computação**

Modificar GM-17 para incluir regras de acesso, além da oferta de capacidade: editais públicos com critérios de seleção, limites por beneficiário, reserva para pesquisa pública e pequenas empresas, publicação de usuários, uso e custos por região, e plano de custeio de operação e energia além de 2028 (IND-POST2028-FUNDING é premissa fictícia). Reformular também a associação a soberania: um supercomputador isolado não altera o perfil de 85% da GPU em nuvem estrangeira (IND-FOREIGN-COMPUTE-SHARE, fictício) e a dependência de chips importados (CF-12). Adicionar metas de diversificação de fornecedores e portabilidade entre nuvens. Risco: custo e subutilização se a demanda for menor que a estimada.

- Levantada por: business
- Sinais: propõe ajuste: 1 · dividido: 1 · sem posição: 6 estrato(s); contestada
- Fontes: BRF-CTX-COMPUTE, BRF-POS-BIZ, PBIA-HPC · traços de contexto: CF-12 · tensões: T2

| Estrato | Posição | Assentos | Argumento |
|---|---|---|---|
| Reguladores / fiscalização | sem posição | 0/3 | - |
| Poder público operador | sem posição | 0/2 | - |
| Empresas / startups | dividido | 2/3 | a favor: Apoio a constatação de que GM-17 aborda a oferta física de infraestrutura sem disciplinar as condições operacionais de acesso. Diante da dependência de 85% em nuvens estrangeiras (IND-FOREIGN-COMPUTE-SHARE, BRF-CTX-COMP… / propõe ajuste: Modificar GM-17 para incluir regras de acesso à computação nacional: (1) editais públicos com critérios de seleção, limite de uso por beneficiário e portabilidade para evitar aprisionamento; (2) reserva de parcela da ca… |
| Pesquisa interdisciplinar | sem posição | 0/3 | - |
| Sociedade civil e direitos | sem posição | 0/3 | - |
| Trabalhadores / profissões | sem posição | 0/2 | - |
| Grupos diretamente afetados | sem posição | 0/2 | - |
| Infraestrutura / ambiente | propõe ajuste | 1/2 | a favor: Apoio C0150-R2: a cobertura de compute-infrastructure no modelo é de oferta (supercomputador, PBIA-HPC), não de acesso. Sem regra de quem usa a capacidade, em que condições e a que preço, a dependência de 85% em nuvem e… / propõe ajuste: Modificar GM-17 para incluir regras de acesso, além da oferta de capacidade: editais públicos com critérios de seleção, limites por beneficiário, reserva para pesquisa pública e pequenas empresas, publicação de usuários… |


Decisão: [ ] accept   [ ] modify   [ ] reject   [ ] defer

### P060 · modify · GM-12 (Sandbox regulatório e ambiente de testes)

**Sandbox Regulatório Operacional com Proporcionalidade em GM-12**

Redação proposta para GM-12: Estruturar o sandbox regulatório (GM-12) com regras claras de acesso para startups, estabelecendo ambiente de testes monitorado com salvaguardas proporcionais, orientação técnica prévia da autoridade competente e imunidade temporária contra sanções administrativas desproporcionais durante o período experimental devidamente homologado.

- Levantada por: business
- Sinais: propõe ajuste: 1 · sem posição: 7 estrato(s); genérica: serviria a qualquer país
- Fontes: BRF-POS-BIZ, PL2338, PL2338-SENADO · tensões: T4

| Estrato | Posição | Assentos | Argumento |
|---|---|---|---|
| Reguladores / fiscalização | sem posição | 0/3 | - |
| Poder público operador | sem posição | 0/2 | - |
| Empresas / startups | propõe ajuste | 2/3 | propõe ajuste: Modificar GM-12 (sandbox) e deixar registrado, como recomendação de desenho e não como conteúdo confirmado do PL 2338 (CTX-01), um regime de proporcionalidade pelo efeito do sistema sobre as pessoas, não só pelo porte d… / propõe ajuste: Redação proposta para GM-12: Estruturar o sandbox regulatório (GM-12) com regras claras de acesso para startups, estabelecendo ambiente de testes monitorado com salvaguardas proporcionais, orientação técnica prévia da a… |
| Pesquisa interdisciplinar | sem posição | 0/3 | - |
| Sociedade civil e direitos | sem posição | 0/3 | - |
| Trabalhadores / profissões | sem posição | 0/2 | - |
| Grupos diretamente afetados | sem posição | 0/2 | - |
| Infraestrutura / ambiente | sem posição | 0/2 | - |


Decisão: [ ] accept   [ ] modify   [ ] reject   [ ] defer

### P061 · modify · GM-22 (Crédito e apoio à inovação empresarial em IA)

**Omissão (modify em GM-02 e GM-22): a matriz marca funding-continuity como 'docum**

Omissão (modify em GM-02 e GM-22): a matriz marca funding-continuity como 'documentedInForce', mas a base é o plano PBIA, que acaba em 2028, e a premissa de financiamento pós-2028 igual ao ciclo atual é fictícia (IND-POST2028-FUNDING). A execução também diverge entre fontes (CTX-02; 25/54 ações com entregas, fictício) e o governo muda em janeiro de 2027 (CTX-03). A cobertura é mais frágil do que a matriz indica. Para PMEs, crédito e computação subsidiada dependem dessa linha (T1). Proposta: regra de plurianualidade para crédito e acesso a computação já contratados, e indicadores públicos de execução do eixo de inovação empresarial no GM-16. Mudaria minha posição: programação orçamentária pós-2028 documentada.

- Levantada por: business
- Sinais: a favor: 1 · sem posição: 7 estrato(s); só o estrato autor se pronunciou
- Fontes: PBIA-BUDGET, PBIA-AXES · tensões: T1

| Estrato | Posição | Assentos | Argumento |
|---|---|---|---|
| Reguladores / fiscalização | sem posição | 0/3 | - |
| Poder público operador | sem posição | 0/2 | - |
| Empresas / startups | a favor | 1/3 | a favor: Omissão (modify em GM-02 e GM-22): a matriz marca funding-continuity como 'documentedInForce', mas a base é o plano PBIA, que acaba em 2028, e a premissa de financiamento pós-2028 igual ao ciclo atual é fictícia (IND-PO… |
| Pesquisa interdisciplinar | sem posição | 0/3 | - |
| Sociedade civil e direitos | sem posição | 0/3 | - |
| Trabalhadores / profissões | sem posição | 0/2 | - |
| Grupos diretamente afetados | sem posição | 0/2 | - |
| Infraestrutura / ambiente | sem posição | 0/2 | - |


Decisão: [ ] accept   [ ] modify   [ ] reject   [ ] defer

### P062 · add · enforcement-capacity

**Protocolo de capacidade e fiscalização escalonada**

Adicionar ao planejamento do PBIA um protocolo de fiscalização escalonada. O grupo interministerial levantará, com os órgãos já competentes, equipes disponíveis, custos e fila de casos; publicará critérios de priorização por impacto sobre pessoas e incidentes e informará anualmente o que foi efetivamente verificado. O protocolo não cria poder sancionatório nem antecipa o SIA proposto. Rever prioridades após conferir a capacidade real dos órgãos e os riscos dos sistemas em operação.

- Levantada por: regulators
- Sinais: propõe ajuste: 1 · sem posição: 7 estrato(s)
- Fontes: BRF-POS-REG, BRF-CTX-GOVCAP, CTX-05, GM-13, GM-14, GM-15 · tensões: T1, T5

| Estrato | Posição | Assentos | Argumento |
|---|---|---|---|
| Reguladores / fiscalização | propõe ajuste | 1/3 | a favor: A matriz registra instituições de fiscalização, mas isso não equivale a capacidade operacional. Adicionar ao planejamento do PBIA um protocolo de fiscalização escalonada para os órgãos já competentes: critérios públicos… / propõe ajuste: Adicionar ao planejamento do PBIA um protocolo de fiscalização escalonada. O grupo interministerial levantará, com os órgãos já competentes, equipes disponíveis, custos e fila de casos; publicará critérios de priorizaçã… |
| Poder público operador | sem posição | 0/2 | - |
| Empresas / startups | sem posição | 0/3 | - |
| Pesquisa interdisciplinar | sem posição | 0/3 | - |
| Sociedade civil e direitos | sem posição | 0/3 | - |
| Trabalhadores / profissões | sem posição | 0/2 | - |
| Grupos diretamente afetados | sem posição | 0/2 | - |
| Infraestrutura / ambiente | sem posição | 0/2 | - |


Decisão: [ ] accept   [ ] modify   [ ] reject   [ ] defer

### P063 · modify · GM-20 (IA Brasil: IA no serviço público (CPQD, Serpro e Dataprev))

**IA Brasil: implantação com contestação acessível**

A iniciativa IA Brasil incluirá, nas novas contratações de sistemas que possam afetar o acesso a serviços federais, identificação do responsável pela decisão, comunicação compreensível e meios acessíveis de pedir revisão, inclusive fora do canal digital quando necessário. O gestor definirá quando cabe encaminhamento a uma pessoa revisora e como registrar o desfecho. Para sistemas existentes, fará inventário e adequação priorizada pelo dano potencial, sem suspensão indistinta. A LGPD vigente fundamenta os direitos do titular nas condições aplicáveis; revisão necessariamente humana em todo caso é aqui proposta de desenho, não obrigação atribuída à LGPD. A prioridade mudará conforme o inventário verificado de decisões e reclamações.

- Levantada por: regulators
- Sinais: propõe ajuste: 1 · sem posição: 7 estrato(s)
- Fontes: LGPD, PL2338, BRF-CTX-PUBSVC, GM-03, GM-20 · tensões: T6

| Estrato | Posição | Assentos | Argumento |
|---|---|---|---|
| Reguladores / fiscalização | propõe ajuste | 1/3 | a favor: Modificar a iniciativa IA Brasil para exigir, nas novas contratações de sistemas que afetem o acesso a serviços federais, identificação do responsável pela decisão, comunicação compreensível e canal acessível de contest… / propõe ajuste: A iniciativa IA Brasil incluirá, nas novas contratações de sistemas que possam afetar o acesso a serviços federais, identificação do responsável pela decisão, comunicação compreensível e meios acessíveis de pedir revisã… |
| Poder público operador | sem posição | 0/2 | - |
| Empresas / startups | sem posição | 0/3 | - |
| Pesquisa interdisciplinar | sem posição | 0/3 | - |
| Sociedade civil e direitos | sem posição | 0/3 | - |
| Trabalhadores / profissões | sem posição | 0/2 | - |
| Grupos diretamente afetados | sem posição | 0/2 | - |
| Infraestrutura / ambiente | sem posição | 0/2 | - |


Decisão: [ ] accept   [ ] modify   [ ] reject   [ ] defer

### P067 · modify · GM-17 (Infraestrutura nacional de computação (supercomputador e armazenamento))

**Regras de Acesso e Vouchers Computacionais para Startups em GM-17**

Redação proposta para GM-17: Instituir no componente GM-17 critérios objetivos e públicos de distribuição da capacidade do supercomputador e infraestrutura nacional, prevendo um programa de vouchers computacionais e cotas reservadas para startups de IA em estágio inicial e centros de pesquisa aplicada, com garantias de interoperabilidade e salvaguardas contratuais para mitigar o aprisionamento tecnológico em nuvens estrangeiras proprietárias.

- Levantada por: business
- Sinais: contra: 1 · propõe ajuste: 1 · sem posição: 6 estrato(s); contestada
- Fontes: BRF-POS-BIZ, BRF-CTX-COMPUTE, PBIA-HPC, PBIA-DOC, GM-17, GM-22 · traços de contexto: CF-12 · tensões: T2

| Estrato | Posição | Assentos | Argumento |
|---|---|---|---|
| Reguladores / fiscalização | sem posição | 0/3 | - |
| Poder público operador | sem posição | 0/2 | - |
| Empresas / startups | propõe ajuste | 1/3 | a favor: Revisão frente à contestação C0188-R3: reconhece-se que GM-22 prevê instrumentos de crédito e inovação empresarial (PBIA-DOC), mas linhas financeiras gerais não garantem disponibilidade física de processamento. GM-17 pr… / propõe ajuste: Redação proposta para GM-17: Instituir no componente GM-17 critérios objetivos e públicos de distribuição da capacidade do supercomputador e infraestrutura nacional, prevendo um programa de vouchers computacionais e cot… |
| Pesquisa interdisciplinar | contra | 1/3 | contra: Contesta-se a proposta de reservar cotas operacionais e vouchers do componente de infraestrutura nacional de computação (GM-17, PBIA-HPC) especificamente para startups em estágio inicial sob o argumento de omissão. Prim… (versão anterior) |
| Sociedade civil e direitos | sem posição | 0/3 | - |
| Trabalhadores / profissões | sem posição | 0/2 | - |
| Grupos diretamente afetados | sem posição | 0/2 | - |
| Infraestrutura / ambiente | sem posição | 0/2 | - |


Decisão: [ ] accept   [ ] modify   [ ] reject   [ ] defer

### P072 · modify · GM-20 (IA Brasil: IA no serviço público (CPQD, Serpro e Dataprev))

**Contestação de desenho na IA pública, distinta do alcance da LGPD**

Modificar GM-20. O componente deve dizer: a aplicação de IA em serviços públicos não condiciona explicação, revisão e contestação à aprovação do PL 2338 (CTX-01, IND-PL2338-STATUS) e não trata GM-10, mecanismo proposto e inferido, como cobertura vigente. Também não lê a LGPD (GM-03) como se já garantisse explicação algorítmica plena, revisão necessariamente humana em todo caso e toda forma de contestação. A fonte LGPD descreve regime vigente de direitos do titular, com revisão de decisões tomadas unicamente com base em tratamento automatizado. Regra de desenho, distinta dessa leitura: nas novas contratações de sistemas que afetem acesso a serviço federal, identificar o responsável, comunicar a negativa em linguagem compreensível e oferecer canal de contestação acessível; se a decisão se basear unicamente em tratamento automatizado de dado pessoal, encaminhar ao direito de revisão já previsto na LGPD, sem equipará-lo a revisão humana garantida. Para os sistemas já em produção — premissa fictícia de 37, 6 com avaliação publicada e 2 com canal humano (BRF-CTX-PUBSVC, IND-PUBLIC-AI-SYSTEMS) — adequação escalonada por impacto em benefício e saúde, com prazo público, sem desligar a operação de uma vez. O canal não é só digital: onde CF-11 aponta menor cobertura, manter via presencial ou assistida (BRF-POS-AFF). gov.br (CF-01, hipótese) pode registrar protocolo de quem já tem conta; não se afirma que a decisão de IA trafega no Pix nem se acopla supervisão contínua da autoridade de dados a esses barramentos. CF-13 é hipótese de controle externo, não posição de tribunal ou Ministério Público. A posição muda se o texto da LGPD não comportar essa revisão ou se a contagem oficial de canais divergir da premissa.

- Levantada por: regulators
- Sinais: a favor: 3 · contra: 2 · propõe ajuste: 1 · sem posição: 2 estrato(s); contestada
- Fontes: LGPD, GM-03, GM-13, GM-10, GM-20, PL2338, CTX-01, IND-PL2338-STATUS, BRF-CTX-PUBSVC, IND-PUBLIC-AI-SYSTEMS, BRF-POS-AFF · traços de contexto: CF-01 · tensões: T5, T6

| Estrato | Posição | Assentos | Argumento |
|---|---|---|---|
| Reguladores / fiscalização | propõe ajuste | 1/3 | a favor: Reviso C0135-R2 diante de C0179-R3 e C0191-R3 e retiro a equação legal. O pacote não sustenta que explicação, revisão necessariamente humana e toda forma de contestação já decorram da LGPD. GM-03 e a fonte LGPD descreve… / propõe ajuste: Modificar GM-20. O componente deve dizer: a aplicação de IA em serviços públicos não condiciona explicação, revisão e contestação à aprovação do PL 2338 (CTX-01, IND-PL2338-STATUS) e não trata GM-10, mecanismo proposto … |
| Poder público operador | a favor | 2/2 | a favor: Apoio. O achado não cria direito novo: a revisão de decisão fundada unicamente em tratamento automatizado já decorre da LGPD vigente (GM-03, GM-13), enquanto GM-10 e o PL seguem proposed (CTX-01, GM-04). BRF-CTX-PUBSVC … (versão anterior) / a favor: Apoio. O achado ancora explicação e revisão humana na LGPD vigente (GM-03) e na ANPD (GM-13), sem depender do PL proposto nem do GM-10. Com 37 sistemas em produção e só 2 com contestação documentada (BRF-CTX-PUBSVC, fic… (versão anterior) |
| Empresas / startups | contra | 1/3 | contra: A LGPD prevê, nas condições aplicáveis, direito de solicitar revisão de decisões baseadas unicamente em tratamento automatizado. O trecho extrapola ao afirmar que revisão necessariamente humana e toda forma de contestaç… (versão anterior) |
| Pesquisa interdisciplinar | sem posição | 0/3 | - |
| Sociedade civil e direitos | a favor | 1/3 | a favor: Apoio C0135-R2: rights-redress no setor público já tem base na LGPD (GM-03, GM-13) e não pode ficar refém do GM-10 proposed nem do PL 2338 (CTX-01). Condicionar a iniciativa IA Brasil (GM-20) a identificação do responsá… (versão anterior) |
| Trabalhadores / profissões | contra | 1/2 | contra: Apoio tornar a contestação operacional, mas contesto a afirmação de que a LGPD já garante, em geral, revisão humana para toda decisão baseada unicamente em tratamento automatizado. O direito de solicitar revisão não dev… (versão anterior) |
| Grupos diretamente afetados | a favor | 1/2 | a favor: O achado está bem fundamentado: explicação e revisão humana de decisão unicamente automatizada já decorrem da LGPD (GM-03) e não deveriam esperar o PL 2338 nem o GM-10 proposed (CTX-01). O vazio é operacional no GM-20: … (versão anterior) |
| Infraestrutura / ambiente | sem posição | 0/2 | - |


Decisão: [ ] accept   [ ] modify   [ ] reject   [ ] defer

### P073 · modify · GM-09 (Trabalho e segurança no PL)

**Negociação proporcional aos efeitos da IA no trabalho**

Redação proposta: O alcance das regras de trabalho no PL 2338/2023 deve ser conferido no texto oficial; o projeto não é obrigação vigente. Como recomendação de desenho, antes de adotar IA com efeitos relevantes sobre tarefas, avaliação ou emprego, o empregador deve informar os trabalhadores e negociar de boa-fé com sua representação, incluindo supervisão humana e meios de contestação. Procedimentos podem ser simplificados para empregadores menores, sem reduzir a proteção conforme o risco. Custos de implementação e evidências de eficácia devem orientar revisão da proposta.

- Levantada por: workers
- Sinais: contra: 1 · propõe ajuste: 1 · sem posição: 6 estrato(s); contestada
- Fontes: GM-09, PL2338, BRF-POS-WRK, BRF-POS-BIZ, BRF-CTX-LABOR · tensões: T3, T4

| Estrato | Posição | Assentos | Argumento |
|---|---|---|---|
| Reguladores / fiscalização | sem posição | 0/3 | - |
| Poder público operador | sem posição | 0/2 | - |
| Empresas / startups | contra | 1/3 | contra: Contesto a imposição de negociação coletiva prévia mandatória e supervisão extensiva pré-adoção como mecanismo obrigatório do modelo. Essa medida acarreta fricção burocrática severa, insegurança jurídica e custos de con… (versão anterior) |
| Pesquisa interdisciplinar | sem posição | 0/3 | - |
| Sociedade civil e direitos | sem posição | 0/3 | - |
| Trabalhadores / profissões | propõe ajuste | 2/2 | propõe ajuste: Modificar GM-09: antes de adotar IA com efeitos relevantes sobre tarefas, avaliação de desempenho ou emprego, o empregador deve dar informação prévia aos representantes dos trabalhadores e abrir negociação de boa-fé. O … / propõe ajuste: Redação proposta: O alcance das regras de trabalho no PL 2338/2023 deve ser conferido no texto oficial; o projeto não é obrigação vigente. Como recomendação de desenho, antes de adotar IA com efeitos relevantes sobre ta… |
| Grupos diretamente afetados | sem posição | 0/2 | - |
| Infraestrutura / ambiente | sem posição | 0/2 | - |


Decisão: [ ] accept   [ ] modify   [ ] reject   [ ] defer


## Q2. O que está sendo considerado e não deveria (17)

### P002 · modify · GM-10 (Avaliação de impacto algorítmico e direitos das pessoas afetadas)

**Separar avaliação proposta de obrigação confirmada**

Redação proposta: A avaliação prévia de impacto, a explicação e a contestação são recomendações de desenho deste conselho, não obrigações vigentes estabelecidas por este componente. O conteúdo e alcance do PL 2338/2023 devem ser cotejados com o texto oficial atualizado. A LGPD vigente deve ser descrita separadamente, sem presumir que toda revisão prevista nela seja necessariamente humana. Manter a descrição anterior arrisca apresentar cobertura normativa inferida como confirmada.

- Levantada por: workers
- Sinais: propõe ajuste: 1 · sem posição: 7 estrato(s); genérica: serviria a qualquer país
- Fontes: GM-10, PL2338 · tensões: T4

| Estrato | Posição | Assentos | Argumento |
|---|---|---|---|
| Reguladores / fiscalização | sem posição | 0/3 | - |
| Poder público operador | sem posição | 0/2 | - |
| Empresas / startups | sem posição | 0/3 | - |
| Pesquisa interdisciplinar | sem posição | 0/3 | - |
| Sociedade civil e direitos | sem posição | 0/3 | - |
| Trabalhadores / profissões | propõe ajuste | 1/2 | a favor: O GM-10 apresenta avaliação de impacto e direitos como mecanismo proposto, mas sua descrição é inferida. Reformular o componente para separar o que está comprovadamente no texto do PL do que é recomendação deste conselh… / propõe ajuste: Redação proposta: A avaliação prévia de impacto, a explicação e a contestação são recomendações de desenho deste conselho, não obrigações vigentes estabelecidas por este componente. O conteúdo e alcance do PL 2338/2023 … |
| Grupos diretamente afetados | sem posição | 0/2 | - |
| Infraestrutura / ambiente | sem posição | 0/2 | - |


Decisão: [ ] accept   [ ] modify   [ ] reject   [ ] defer

### P006 · modify · GM-17 (Infraestrutura nacional de computação (supercomputador e armazenamento))

**Infraestrutura nacional com soberania qualificada**

A infraestrutura nacional de processamento e armazenamento contribui para ampliar opções de controle, mas localização no Brasil, isoladamente, não garante soberania de dados nem autonomia tecnológica. Seu gestor deverá avaliar dependências de chips, software e fornecedores, exigir condições contratuais de portabilidade e saída e publicar periodicamente custos e riscos residuais. A avaliação deverá ser revista diante de evidência de dependências ou custos diferentes dos estimados.

- Levantada por: infrastructure
- Sinais: a favor: 1 · propõe ajuste: 1 · sem posição: 6 estrato(s); genérica: serviria a qualquer país
- Fontes: GM-17, CF-12, BRF-POS-INF, PBIA-HPC · traços de contexto: CF-12 · tensões: T2

| Estrato | Posição | Assentos | Argumento |
|---|---|---|---|
| Reguladores / fiscalização | sem posição | 0/3 | - |
| Poder público operador | sem posição | 0/2 | - |
| Empresas / startups | sem posição | 0/3 | - |
| Pesquisa interdisciplinar | a favor | 1/3 | a favor: Apoio a reformulação do enquadramento de GM-17. O edital de supercomputador e armazenamento (PBIA-HPC) não afirma autossuficiência, mas o componente está associado a data-sovereignty. Localização nacional de processamen… |
| Sociedade civil e direitos | sem posição | 0/3 | - |
| Trabalhadores / profissões | sem posição | 0/2 | - |
| Grupos diretamente afetados | sem posição | 0/2 | - |
| Infraestrutura / ambiente | propõe ajuste | 1/2 | a favor: Reformular o enquadramento de GM-17 para não tratar localização nacional de processamento e armazenamento, por si só, como garantia de soberania de dados ou autonomia tecnológica. O componente não afirma autossuficiênci… / propõe ajuste: A infraestrutura nacional de processamento e armazenamento contribui para ampliar opções de controle, mas localização no Brasil, isoladamente, não garante soberania de dados nem autonomia tecnológica. Seu gestor deverá … |


Decisão: [ ] accept   [ ] modify   [ ] reject   [ ] defer

### P011 · modify · GM-05 (Sistema Nacional de Regulação e Governança de IA (SIA), supervisionado pela ANPD)

**Excesso/fragilidade: a matriz classifica enforcement-capacity como coberta por d**

Excesso/fragilidade: a matriz classifica enforcement-capacity como coberta por documentedInForce, mas GM-05 é proposto e GM-13 e GM-14 são autoridades existentes sem mandato de IA. A cobertura é de papel. Com 140 servidores dedicados à fiscalização de IA e 18% dos órgãos com unidade de governança (CTX-05, BRF-CTX-GOVCAP, fictícios), e supervisão atribuída à ANPD (CF-10, capacidade para IA em dúvida), as garantias de supervisão humana e de avaliação no trabalho não se sustentam (T5). Proposta: modificar GM-05 para condicionar a entrada em vigor das obrigações ao dimensionamento de pessoal e orçamento, com fiscalização escalonada por risco e canal de denúncia aberto a sindicatos. Mudaria minha posição: plano de lotação e orçamento da ANPD para IA.

- Levantada por: workers
- Sinais: a favor: 2 · sem posição: 6 estrato(s)
- Fontes: BRF-CTX-GOVCAP, BRF-POS-REG, PL2338-SENADO · traços de contexto: CF-10 · tensões: T5

| Estrato | Posição | Assentos | Argumento |
|---|---|---|---|
| Reguladores / fiscalização | a favor | 1/3 | a favor: Apoio C0092-R2. A matriz não pode classificar enforcement-capacity como coberto e vigente: GM-05 é proposed e GM-13/GM-14 são autoridades existentes sem mandato de IA em vigor. CF-10 registra a ANPD operando a LGPD e de… |
| Poder público operador | sem posição | 0/2 | - |
| Empresas / startups | sem posição | 0/3 | - |
| Pesquisa interdisciplinar | sem posição | 0/3 | - |
| Sociedade civil e direitos | sem posição | 0/3 | - |
| Trabalhadores / profissões | a favor | 1/2 | a favor: Excesso/fragilidade: a matriz classifica enforcement-capacity como coberta por documentedInForce, mas GM-05 é proposto e GM-13 e GM-14 são autoridades existentes sem mandato de IA. A cobertura é de papel. Com 140 servid… |
| Grupos diretamente afetados | sem posição | 0/2 | - |
| Infraestrutura / ambiente | sem posição | 0/2 | - |


Decisão: [ ] accept   [ ] modify   [ ] reject   [ ] defer

### P013 · modify · GM-20 (IA Brasil: IA no serviço público (CPQD, Serpro e Dataprev))

**Condicionamento Operacional de IA Pública a Mecanismos de Contestação e Explicação**

Modificar o componente GM-20 (IA Brasil: IA no serviço público) para condicionar o avanço e a contratação de novos sistemas operados por órgãos federais e estatais de TI (CPQD, Serpro e Dataprev) que decidam sobre direitos e benefícios à existência prévia e operacional de: (1) explicação da decisão automatizada em linguagem simples e clara; e (2) canal comprovadamente funcional de contestação e revisão humana, corrigindo a fragilidade fática em que apenas 2 de 37 sistemas federais contam com canal de contestação humana documentado (BRF-CTX-PUBSVC, BRF-POS-AFF, LGPD).

- Levantada por: affectedGroups
- Sinais: propõe ajuste: 1 · sem posição: 7 estrato(s)
- Fontes: BRF-CTX-PUBSVC, BRF-POS-AFF, LGPD · traços de contexto: CF-11 · tensões: T5, T6

| Estrato | Posição | Assentos | Argumento |
|---|---|---|---|
| Reguladores / fiscalização | sem posição | 0/3 | - |
| Poder público operador | sem posição | 0/2 | - |
| Empresas / startups | sem posição | 0/3 | - |
| Pesquisa interdisciplinar | sem posição | 0/3 | - |
| Sociedade civil e direitos | sem posição | 0/3 | - |
| Trabalhadores / profissões | sem posição | 0/2 | - |
| Grupos diretamente afetados | propõe ajuste | 1/2 | a favor: É excessivo e desproporcional manter o componente GM-20 (IA no serviço público via CPQD, Serpro e Dataprev) focado na celeridade de automação sem condicioná-lo a garantias prévias de explicabilidade e revisão humana. At… / propõe ajuste: Modificar o componente GM-20 (IA Brasil: IA no serviço público) para condicionar o avanço e a contratação de novos sistemas operados por órgãos federais e estatais de TI (CPQD, Serpro e Dataprev) que decidam sobre direi… |
| Infraestrutura / ambiente | sem posição | 0/2 | - |


Decisão: [ ] accept   [ ] modify   [ ] reject   [ ] defer

### P017 · modify · GM-16 (Painel público de acompanhamento do PBIA)

**Painel Público de Acompanhamento e Avaliação Científica Independente do PBIA**

Redação proposta para GM-16: 'Painel Público de Acompanhamento e Avaliação Científica Independente do PBIA: Sistema público de monitoramento das 54 ações do plano e do catálogo de sistemas estatais de IA em produção (GM-20), que condiciona a validação das entregas à publicação em formato aberto de microdados de execução física e orçamentária, logs de auditoria e avaliações anuais de impacto conduzidas por rede científica independente articulada ao Centro Nacional de Transparência Algorítmica (GM-21), com separação estrita entre o órgão executor (GM-15) e a instância avaliadora e interoperabilidade com o controle externo (EBIA-TCU).' Mecanismo e afetados: corrige o excesso de confiança em relatórios autodeclaratórios do Executivo (PBIA-GOV, CTX-04) que resultam em divergências de execução entre 30-35% e 56% (CTX-02, IND-PBIA-ACTIONS-DELIVERED) e na ausência de avaliação publicada em 31 dos 37 sistemas federais em produção (BRF-CTX-PUBSVC, IND-PUBLIC-AI-SYSTEMS); afeta gestores públicos, comunidade científica avaliadora (CF-09), órgãos de controle (CF-13) e cidadãos. Evidência que mudaria a posição: disponibilização oficial no painel atual de microdados auditáveis por terceiros que reconciliem as divergências de entregas e documentem o impacto dos 37 sistemas federais.

- Levantada por: research
- Sinais: propõe ajuste: 1 · sem posição: 7 estrato(s)
- Fontes: BRF-POS-RES, PBIA-GOV, PBIA-AXES, BRF-CTX-PUBSVC, EBIA-TCU · traços de contexto: CF-09, CF-13 · tensões: T1, T5

| Estrato | Posição | Assentos | Argumento |
|---|---|---|---|
| Reguladores / fiscalização | sem posição | 0/3 | - |
| Poder público operador | sem posição | 0/2 | - |
| Empresas / startups | sem posição | 0/3 | - |
| Pesquisa interdisciplinar | propõe ajuste | 1/3 | a favor: Excesso de confiança em automonitoramento declaratório sem auditoria científica independente: O painel público do PBIA (GM-16) e o monitoramento pelo grupo interministerial (GM-15, PBIA-GOV) apoiam-se na premissa insust… / propõe ajuste: Redação proposta para GM-16: 'Painel Público de Acompanhamento e Avaliação Científica Independente do PBIA: Sistema público de monitoramento das 54 ações do plano e do catálogo de sistemas estatais de IA em produção (GM… |
| Sociedade civil e direitos | sem posição | 0/3 | - |
| Trabalhadores / profissões | sem posição | 0/2 | - |
| Grupos diretamente afetados | sem posição | 0/2 | - |
| Infraestrutura / ambiente | sem posição | 0/2 | - |


Decisão: [ ] accept   [ ] modify   [ ] reject   [ ] defer

### P023 · modify · GM-10 (Avaliação de impacto algorítmico e direitos das pessoas afetadas)

**Avaliação de impacto com status jurídico explícito**

GM-10 deverá identificar a avaliação de impacto e as salvaguardas descritas como proposta de desenho, não como conteúdo confirmado do PL ou obrigação vigente. Para eventual implementação, propor modelos de documentação simplificados e assistência a pequenos agentes, mantendo salvaguardas proporcionais ao risco para todas as pessoas afetadas, independentemente do porte. Rever o desenho após conferência do texto oficial e estimativas de custo por porte e risco.

- Levantada por: business
- Sinais: propõe ajuste: 1 · sem posição: 7 estrato(s); genérica: serviria a qualquer país
- Fontes: GM-10, PL2338, BRF-POS-BIZ · tensões: T4

| Estrato | Posição | Assentos | Argumento |
|---|---|---|---|
| Reguladores / fiscalização | sem posição | 0/3 | - |
| Poder público operador | sem posição | 0/2 | - |
| Empresas / startups | propõe ajuste | 1/3 | a favor: GM-10 apresenta como mecanismo proposto uma avaliação de impacto cujo detalhamento foi inferido. Recomenda-se distingui-lo expressamente de obrigações confirmadas no texto do PL: mantê-lo como recomendação de desenho at… / propõe ajuste: GM-10 deverá identificar a avaliação de impacto e as salvaguardas descritas como proposta de desenho, não como conteúdo confirmado do PL ou obrigação vigente. Para eventual implementação, propor modelos de documentação … |
| Pesquisa interdisciplinar | sem posição | 0/3 | - |
| Sociedade civil e direitos | sem posição | 0/3 | - |
| Trabalhadores / profissões | sem posição | 0/2 | - |
| Grupos diretamente afetados | sem posição | 0/2 | - |
| Infraestrutura / ambiente | sem posição | 0/2 | - |


Decisão: [ ] accept   [ ] modify   [ ] reject   [ ] defer

### P033 · modify · GM-05 (Sistema Nacional de Regulação e Governança de IA (SIA), supervisionado pela ANPD)

**Sistema Nacional de Regulação e Governança de IA (SIA, proposto): ativação escalonada por gatilhos de capacidade e regime transitório setorial**

Redação proposta para GM-05: 'Sistema de coordenação proposto pelo substitutivo do PL 2338 aprovado no Senado (PL2338-SENADO), sem vigência legal enquanto tramita na Câmara dos Deputados (CTX-01, IND-PL2338-STATUS, PL2338). Para evitar cobertura meramente nominal e paralisia decisória diante do contingente restrito a 140 servidores dedicados à fiscalização de IA e da presença de unidades de governança em apenas 18% dos órgãos federais (CTX-05, IND-AI-INSPECTORS, BRF-CTX-GOVCAP), o componente não deve ser tratado como sede imediata de supervisão ex ante universal. Sua redação estabelece: (i) regime transitório imediato apoiado nos mandatos vigentes da ANPD sob a LGPD (GM-03, GM-13, CF-10) e dos reguladores setoriais existentes em suas respectivas competências (GM-14); e (ii) ativação escalonada das obrigações propostas para sistemas de alto risco e avaliação de impacto (GM-07, GM-10), uma vez aprovadas em lei, condicionada a gatilhos verificáveis de dotação orçamentária, quadro técnico efetivo e acordos de delegação setorial, priorizando-se a fiscalização responsiva sobre sistemas com incidentes documentados ou alto impacto sobre direitos fundamentais (BRF-POS-REG).' Quem é afetado: ANPD, reguladores setoriais, órgãos públicos e agentes econômicos sujeitos ao futuro marco legal. Evidência que mudaria esta posição: promulgação do PL 2338 acompanhada de provimento imediato de orçamento e quadro próprio de fiscais capaz de absorver a demanda de conformidade ex ante em escala nacional.

- Levantada por: regulators
- Sinais: propõe ajuste: 1 · sem posição: 7 estrato(s)
- Fontes: BRF-POS-REG, BRF-CTX-GOVCAP, PL2338, PL2338-SENADO, EBIA-TCU, CTX-01, CTX-05, IND-AI-INSPECTORS, GM-04, GM-05, GM-07, GM-10, GM-13, GM-14 · traços de contexto: CF-10, CF-13 · tensões: T1, T5

| Estrato | Posição | Assentos | Argumento |
|---|---|---|---|
| Reguladores / fiscalização | propõe ajuste | 1/3 | a favor: O desenho proposto para o Sistema Nacional de Regulação e Governança de IA (GM-05), combinado às obrigações amplas de alto risco e avaliação prévia (GM-07, GM-10) do PL 2338 (GM-04, PL2338-SENADO), incorre em excesso ao… / propõe ajuste: Redação proposta para GM-05: 'Sistema de coordenação proposto pelo substitutivo do PL 2338 aprovado no Senado (PL2338-SENADO), sem vigência legal enquanto tramita na Câmara dos Deputados (CTX-01, IND-PL2338-STATUS, PL23… |
| Poder público operador | sem posição | 0/2 | - |
| Empresas / startups | sem posição | 0/3 | - |
| Pesquisa interdisciplinar | sem posição | 0/3 | - |
| Sociedade civil e direitos | sem posição | 0/3 | - |
| Trabalhadores / profissões | sem posição | 0/2 | - |
| Grupos diretamente afetados | sem posição | 0/2 | - |
| Infraestrutura / ambiente | sem posição | 0/2 | - |


Decisão: [ ] accept   [ ] modify   [ ] reject   [ ] defer

### P036 · modify · GM-10 (Avaliação de impacto algorítmico e direitos das pessoas afetadas)

**Separar recomendação de impacto, projeto de lei e direito vigente**

Redação proposta para GM-10: «Avaliação de impacto prévia, explicação e contestação são recomendações de desenho cujo alcance no PL 2338/2023 depende de conferência do texto oficial atualizado; este componente não descreve obrigação vigente. O regime vigente da LGPD será apresentado separadamente, sem equiparar automaticamente o direito de solicitar revisão à garantia geral de revisão humana. Para IA pública, avaliar salvaguardas administrativas proporcionais ao efeito da decisão sobre pessoas afetadas, com fundamento e capacidade de execução identificados.» Atualizar a descrição após exame do texto legislativo e dos instrumentos administrativos aplicáveis.

- Levantada por: research
- Sinais: propõe ajuste: 1 · sem posição: 7 estrato(s)
- Fontes: GM-10, GM-03, LGPD, PL2338, CTX-01 · tensões: T4

| Estrato | Posição | Assentos | Argumento |
|---|---|---|---|
| Reguladores / fiscalização | sem posição | 0/3 | - |
| Poder público operador | sem posição | 0/2 | - |
| Empresas / startups | sem posição | 0/3 | - |
| Pesquisa interdisciplinar | propõe ajuste | 1/3 | a favor: O GM-10 especifica avaliação prévia, explicação e contestação como mecanismo esperado, mas seu conteúdo foi inferido, não confirmado no texto do PL em tramitação. Restringir sua descrição a hipótese de desenho até cotej… / propõe ajuste: Redação proposta para GM-10: «Avaliação de impacto prévia, explicação e contestação são recomendações de desenho cujo alcance no PL 2338/2023 depende de conferência do texto oficial atualizado; este componente não descr… |
| Sociedade civil e direitos | sem posição | 0/3 | - |
| Trabalhadores / profissões | sem posição | 0/2 | - |
| Grupos diretamente afetados | sem posição | 0/2 | - |
| Infraestrutura / ambiente | sem posição | 0/2 | - |


Decisão: [ ] accept   [ ] modify   [ ] reject   [ ] defer

### P040 · modify · GM-20 (IA Brasil: IA no serviço público (CPQD, Serpro e Dataprev))

**Condicionar IA Brasil a salvaguardas operacionais com transição**

GM-20 (IA Brasil: CPQD, Serpro e Dataprev) passa a condicionar nova implantação e expansão de IA em serviços federais a quatro cláusulas contratuais e operacionais: responsável identificável; comunicação compreensível da decisão automatizada; canal de contestação com revisão humana acessível; avaliação de impacto em direitos publicada ou cronograma público de adequação. Sistemas já em produção não são desligados: recebem adequação escalonada por impacto, começando por benefícios sociais e pelas negativas automatizadas relatadas (BRF-POS-AFF). No cenário de BRF-CTX-PUBSVC há 37 sistemas federais em produção, 6 com avaliação publicada e 2 com contestação humana documentada; manter difusão sem essas salvaguardas agrava o descompasso na transição de 2027 (CTX-03) enquanto o PL 2338 não é lei (CTX-01). Não cria barreira que colapse a operação; não adia proteção de quem já sofre negativa.

- Levantada por: civilSociety
- Sinais: propõe ajuste: 1 · sem posição: 7 estrato(s)
- Fontes: GM-20, GM-02, BRF-CTX-PUBSVC, BRF-POS-AFF, BRF-POS-CIV, CTX-01, CTX-03, IND-PUBLIC-AI-SYSTEMS · tensões: T5, T6

| Estrato | Posição | Assentos | Argumento |
|---|---|---|---|
| Reguladores / fiscalização | sem posição | 0/3 | - |
| Poder público operador | sem posição | 0/2 | - |
| Empresas / startups | sem posição | 0/3 | - |
| Pesquisa interdisciplinar | sem posição | 0/3 | - |
| Sociedade civil e direitos | propõe ajuste | 1/3 | a favor: GM-20 (IA Brasil: CPQD, Serpro e Dataprev) considera a difusão de IA no serviço público sem condicioná-la a salvaguardas operacionais. Manter como está agrava o descompasso já medido — 37 sistemas em produção, 6 com imp… / propõe ajuste: GM-20 (IA Brasil: CPQD, Serpro e Dataprev) passa a condicionar nova implantação e expansão de IA em serviços federais a quatro cláusulas contratuais e operacionais: responsável identificável; comunicação compreensível d… |
| Trabalhadores / profissões | sem posição | 0/2 | - |
| Grupos diretamente afetados | sem posição | 0/2 | - |
| Infraestrutura / ambiente | sem posição | 0/2 | - |


Decisão: [ ] accept   [ ] modify   [ ] reject   [ ] defer

### P043 · modify · GM-10 (Avaliação de impacto algorítmico e direitos das pessoas afetadas)

**GM-10 como recomendação de desenho com escalonamento para o setor público**

Modificar GM-10. A redação atual deve ser substituída por: 'Avaliação de impacto algorítmico e direitos das pessoas afetadas. Recomendação de desenho do conselho, não conteúdo confirmado do PL 2338, que segue em tramitação e não é obrigação vigente. O alcance efetivo deve ser cotejado com o texto oficial. Enquanto isso, no setor público federal, aplica-se avaliação escalonada: primeiro os sistemas em produção que decidem acesso a benefícios ou serviços, depois os de apoio interno, com publicação de resumo no painel público.' Risco de manter como está: a matriz conta impact-assessment como coberta, mas a cobertura é só inferida. Órgãos e gestores podem tratar um mecanismo proposto como dever vigente, ou ignorá-lo por completo. No mundo fictício só 6 dos 37 sistemas têm avaliação publicada (BRF-CTX-PUBSVC), e a capacidade de verificação é de 140 servidores (IND-AI-INSPECTORS, CTX-05). Por isso o escalonamento por impacto é condição de viabilidade, não adiamento. Mudaria minha posição se o texto oficial já trouxesse esse regime e um prazo para o setor público.

- Levantada por: publicOperators
- Sinais: propõe ajuste: 1 · sem posição: 7 estrato(s); genérica: serviria a qualquer país
- Fontes: GM-10, GM-04, CTX-01, CTX-05, BRF-CTX-PUBSVC, IND-AI-INSPECTORS, IND-PUBLIC-AI-SYSTEMS · tensões: T5

| Estrato | Posição | Assentos | Argumento |
|---|---|---|---|
| Reguladores / fiscalização | sem posição | 0/3 | - |
| Poder público operador | propõe ajuste | 1/2 | a favor: Excesso de premissa: o GM-10 entra no modelo como 'mecanismo esperado em marcos baseados em risco', proposto e com tópicos inferidos. Ele não é obrigação vigente e seu conteúdo não está documentado no pacote. A matriz c… / propõe ajuste: Modificar GM-10. A redação atual deve ser substituída por: 'Avaliação de impacto algorítmico e direitos das pessoas afetadas. Recomendação de desenho do conselho, não conteúdo confirmado do PL 2338, que segue em tramita… |
| Empresas / startups | sem posição | 0/3 | - |
| Pesquisa interdisciplinar | sem posição | 0/3 | - |
| Sociedade civil e direitos | sem posição | 0/3 | - |
| Trabalhadores / profissões | sem posição | 0/2 | - |
| Grupos diretamente afetados | sem posição | 0/2 | - |
| Infraestrutura / ambiente | sem posição | 0/2 | - |


Decisão: [ ] accept   [ ] modify   [ ] reject   [ ] defer

### P046 · modify · GM-07 (Regime de alto risco, incluindo o uso em saúde)

**Alto risco condicionado ao texto conferido e à capacidade**

Modificar GM-07. O componente deve dizer: o regime reforçado de alto risco, inclusive o uso em saúde que a imprensa associa ao texto do Senado (PL2338-SENADO), não é obrigação vigente; o alcance exato não foi conferido no texto oficial, e CTX-01 e IND-PL2338-STATUS mantêm o PL na Câmara, com votação adiada. Até a lei, GM-07 não autoriza catálogo amplo nem supervisão de IA em saúde além do que a LGPD já impõe a dados pessoais sensíveis (GM-03). CF-05 é hipótese de trabalho, não classificação legal. Se o texto que vier a vigorar classificar saúde como alto risco, a aplicação entra por faixas de dano, começando por sistemas públicos já em produção, e só se expande depois que o piso de capacidade mostrar que a carga cabe no quadro. Risco de manter como está: tratar proposta como dever fiscalizável, com 140 servidores fictícios (IND-AI-INSPECTORS, BRF-CTX-GOVCAP, BRF-POS-REG), e custo de conformidade que esta perspectiva tende a subestimar (ponto cego; T4). Não se fixa isenção por porte sem o texto oficial. Evidência que muda a posição: substitutivo oficial atualizado e estimativa de carga por faixa.

- Levantada por: regulators
- Sinais: propõe ajuste: 1 · sem posição: 7 estrato(s)
- Fontes: BRF-POS-REG, BRF-CTX-GOVCAP, BRF-POS-BIZ, PL2338, PL2338-SENADO, CTX-01, IND-PL2338-STATUS, IND-AI-INSPECTORS, GM-06, GM-07 · traços de contexto: CF-05 · tensões: T4, T5

| Estrato | Posição | Assentos | Argumento |
|---|---|---|---|
| Reguladores / fiscalização | propõe ajuste | 1/3 | a favor: GM-07 considera um regime reforçado de alto risco que a imprensa associa ao uso de IA na saúde (PL2338-SENADO); o próprio modelo avisa que o alcance exato precisa ser conferido no texto, e GM-06 e GM-07 não são obrigaçã… / propõe ajuste: Modificar GM-07. O componente deve dizer: o regime reforçado de alto risco, inclusive o uso em saúde que a imprensa associa ao texto do Senado (PL2338-SENADO), não é obrigação vigente; o alcance exato não foi conferido … |
| Poder público operador | sem posição | 0/2 | - |
| Empresas / startups | sem posição | 0/3 | - |
| Pesquisa interdisciplinar | sem posição | 0/3 | - |
| Sociedade civil e direitos | sem posição | 0/3 | - |
| Trabalhadores / profissões | sem posição | 0/2 | - |
| Grupos diretamente afetados | sem posição | 0/2 | - |
| Infraestrutura / ambiente | sem posição | 0/2 | - |


Decisão: [ ] accept   [ ] modify   [ ] reject   [ ] defer

### P050 · modify · GM-10 (Avaliação de impacto algorítmico e direitos das pessoas afetadas)

**Não tratar AIA proposta como cobertura vigente**

Redação proposta para GM-10: o componente declara no enunciado que avaliação de impacto algorítmico e direitos de explicação e contestação nele descritos são mecanismo proposto e inferido, não obrigação vigente. O PL 2338 não é lei (CTX-01, IND-PL2338-STATUS). Manter GM-10 como se cobrisse impact-assessment e rights-redress é excesso de cobertura aparente: no cenário fictício, só 6 de 37 sistemas federais em produção têm avaliação de impacto publicada e 2 têm canal de contestação humana (BRF-CTX-PUBSVC, IND-PUBLIC-AI-SYSTEMS). Para IA pública que já decide direitos sociais, publicar avaliação de impacto em direitos é dever administrativo imediato, distinto deste componente e não adiado à aprovação do marco — adiamento deixa sem salvaguarda quem já sofre negativa sem explicação (BRF-POS-AFF). Mudaria de posição se a ficha oficial do PL, nesta data, já tornasse a AIA vigente.

- Levantada por: affectedGroups
- Sinais: propõe ajuste: 1 · sem posição: 7 estrato(s)
- Fontes: BRF-CTX-PUBSVC, BRF-POS-AFF, CTX-01, CTX-03, GM-10, GM-03 · tensões: T5, T4, T6

| Estrato | Posição | Assentos | Argumento |
|---|---|---|---|
| Reguladores / fiscalização | sem posição | 0/3 | - |
| Poder público operador | sem posição | 0/2 | - |
| Empresas / startups | sem posição | 0/3 | - |
| Pesquisa interdisciplinar | sem posição | 0/3 | - |
| Sociedade civil e direitos | sem posição | 0/3 | - |
| Trabalhadores / profissões | sem posição | 0/2 | - |
| Grupos diretamente afetados | propõe ajuste | 2/2 | propõe ajuste: Modificar GM-10 para desvincular a exigibilidade de explicação e contestação humana de decisões automatizadas que interfiram na concessão de direitos sociais da futura aprovação legislativa do PL 2338 (CTX-01), fundamen… / propõe ajuste: Redação proposta para GM-10: o componente declara no enunciado que avaliação de impacto algorítmico e direitos de explicação e contestação nele descritos são mecanismo proposto e inferido, não obrigação vigente. O PL 23… |
| Infraestrutura / ambiente | sem posição | 0/2 | - |


Decisão: [ ] accept   [ ] modify   [ ] reject   [ ] defer

### P057 · modify · GM-05 (Sistema Nacional de Regulação e Governança de IA (SIA), supervisionado pela ANPD)

**SIA registrado como projeto, fora da coordenação vigente**

Enquanto o PL 2338/2023 não for lei — em 14/11/2026 segue na Câmara, com votações adiadas, status proposed (CTX-01, IND-PL2338-STATUS; aprovação do Senado em PL2338-SENADO) — o SIA não é sede de coordenação do modelo, não cria poder de fiscalização de IA e não amplia o mandato vigente da ANPD além da LGPD (GM-03, GM-13). A execução do PBIA permanece no grupo do MCTI (GM-15, PBIA-DOC). Obrigações de alto risco e de avaliação de impacto não decorrem deste componente. Se a lei for sancionada, o componente é reescrito a partir do texto oficial e só prevê supervisão plena depois de estimativa pública de pessoal e orçamento da autoridade designada. Mudaria a proposta a lei sancionada e dotação compatível com o mandato nela definido.

- Levantada por: research
- Sinais: propõe ajuste: 2 · sem posição: 6 estrato(s)
- Fontes: PL2338, PL2338-SENADO, CTX-01, CTX-02, CTX-03, LGPD, PBIA-DOC, CF-10 · traços de contexto: CF-10 · tensões: T1

| Estrato | Posição | Assentos | Argumento |
|---|---|---|---|
| Reguladores / fiscalização | propõe ajuste | 1/3 | propõe ajuste: Modificar GM-05. O componente deve dizer: o Sistema Nacional de Regulação e Governança de IA é arquitetura proposta pelo PL 2338, no projeto supervisionada pela autoridade de proteção de dados, e não é sede vigente de c… |
| Poder público operador | sem posição | 0/2 | - |
| Empresas / startups | sem posição | 0/3 | - |
| Pesquisa interdisciplinar | propõe ajuste | 1/3 | a favor: O excesso não é registrar o projeto. É tratar GM-05, o SIA supervisionado pela ANPD, como arquitetura de coordenação do modelo quando o status é proposed. O PL 2338 não é obrigação vigente: aprovado no Senado em 10/12/2… / propõe ajuste: Enquanto o PL 2338/2023 não for lei — em 14/11/2026 segue na Câmara, com votações adiadas, status proposed (CTX-01, IND-PL2338-STATUS; aprovação do Senado em PL2338-SENADO) — o SIA não é sede de coordenação do modelo, n… |
| Sociedade civil e direitos | sem posição | 0/3 | - |
| Trabalhadores / profissões | sem posição | 0/2 | - |
| Grupos diretamente afetados | sem posição | 0/2 | - |
| Infraestrutura / ambiente | sem posição | 0/2 | - |

- Sob `pl2338-stalled`: Sob pl2338-stalled, premissa e não previsão, IND-PL2338-STATUS permanece proposed e o PL não é votado em 2027. C0148-R2 continua válido por inteiro: o excesso não é registrar o projeto, é tratar GM-05 como arquitetura de coordenação do mode

Decisão: [ ] accept   [ ] modify   [ ] reject   [ ] defer

### P064 · modify · GM-10 (Avaliação de impacto algorítmico e direitos das pessoas afetadas)

**Avaliação de impacto: distinguir recomendação, projeto e direito vigente**

Avaliação de impacto e direitos das pessoas afetadas: recomendação de desenho baseada em risco, cujo alcance no PL 2338 deve ser conferido no texto oficial atualizado. Separar, na descrição do componente, os direitos já aplicáveis sob a LGPD das avaliações, explicações e formas de contestação aqui recomendadas; não apresentar estas últimas como obrigações vigentes ou como conteúdo confirmado do projeto. Se o texto oficial confirmar exigências específicas, atualizar a descrição e estimar sua carga de verificação antes de propor sua execução.

- Levantada por: regulators
- Sinais: propõe ajuste: 1 · sem posição: 7 estrato(s)
- Fontes: GM-10, GM-03, PL2338, LGPD, BRF-POS-BIZ, CTX-01 · tensões: T4

| Estrato | Posição | Assentos | Argumento |
|---|---|---|---|
| Reguladores / fiscalização | propõe ajuste | 1/3 | a favor: Reformular GM-10: sua avaliação prévia de impacto e seus direitos de explicação e contestação aparecem como mecanismo esperado, não como regras cujo alcance esteja confirmado no texto legislativo disponível. Mantê-los s… / propõe ajuste: Avaliação de impacto e direitos das pessoas afetadas: recomendação de desenho baseada em risco, cujo alcance no PL 2338 deve ser conferido no texto oficial atualizado. Separar, na descrição do componente, os direitos já… |
| Poder público operador | sem posição | 0/2 | - |
| Empresas / startups | sem posição | 0/3 | - |
| Pesquisa interdisciplinar | sem posição | 0/3 | - |
| Sociedade civil e direitos | sem posição | 0/3 | - |
| Trabalhadores / profissões | sem posição | 0/2 | - |
| Grupos diretamente afetados | sem posição | 0/2 | - |
| Infraestrutura / ambiente | sem posição | 0/2 | - |


Decisão: [ ] accept   [ ] modify   [ ] reject   [ ] defer

### P068 · modify · GM-10 (Avaliação de impacto algorítmico e direitos das pessoas afetadas)

**Módulo de impacto no trabalho na avaliação de impacto**

Modificar GM-10: a avaliação de impacto inclui módulo de impacto sobre o trabalho (tarefas, avaliação de desempenho, emprego) e consulta a representantes dos trabalhadores, para sistemas públicos e privados de alto efeito. A proporcionalidade é por efeito e risco, não só por porte, e o GM-10 deve ser marcado como proposta de desenho, não como conteúdo confirmado do PL. Dos 37 sistemas federais, só 6 têm avaliação publicada (BRF-CTX-PUBSVC, fictício).

- Levantada por: business
- Sinais: contra: 3 · dividido: 2 · sem posição: 3 estrato(s); contestada
- Fontes: BRF-POS-BIZ, PL2338, GM-10, CTX-01 · tensões: T4

| Estrato | Posição | Assentos | Argumento |
|---|---|---|---|
| Reguladores / fiscalização | contra | 2/3 | contra: Contesta-se C0124-R2 sob dois fundamentos regulatorios. Primeiro, o achado presume que GM-10 imponha auditorias procedimentais extensas e confirmadas, quando o proprio modelo explicita que GM-10 tem conteudo inferido e … (versão anterior) / contra: A preocupação com custos de pequenas empresas merece exame, mas GM-10 não estabelece auditoria extensa obrigatória antes de toda implantação: é um mecanismo proposto cujo detalhamento foi inferido. Contesto tratar esse … (versão anterior) |
| Poder público operador | sem posição | 0/2 | - |
| Empresas / startups | dividido | 2/3 | a favor: Revisão acolhendo as contestações (C0158-R3, C0162-R3, C0164-R3, C0178-R3, C0181-R3, C0184-R3, C0190-R3): reconhece-se que GM-10 é mecanismo proposto com conteúdo inferido e que o PL 2338 não é lei vigente (CTX-01, IND-… / propõe ajuste: Redação proposta para GM-10: Condicionar a regulamentação futura da avaliação prévia de impacto algorítmico à adoção de regime procedimental simplificado, padronizado e proporcional ao porte econômico de startups e empr… |
| Pesquisa interdisciplinar | contra | 1/3 | contra: A preocupação com custos para startups merece exame, mas GM-10 descreve um mecanismo esperado e inferido; não estabelece auditoria extensa e universal, nem comprova que o texto do PL imponha esse encargo a startups. O P… (versão anterior) |
| Sociedade civil e direitos | sem posição | 0/3 | - |
| Trabalhadores / profissões | dividido | 2/2 | contra: Contesto a premissa de encargo já definido: o GM-10 descreve um mecanismo esperado e inferido, não especifica auditorias extensas nem custos. Simplificação pode ser considerada, mas o porte, isoladamente, não demonstra … (versão anterior) / propõe ajuste: Modificar GM-10: a avaliação de impacto inclui módulo de impacto sobre o trabalho (tarefas, avaliação de desempenho, emprego) e consulta a representantes dos trabalhadores, para sistemas públicos e privados de alto efei… |
| Grupos diretamente afetados | sem posição | 0/2 | - |
| Infraestrutura / ambiente | contra | 1/2 | contra: Contesto a caracterização de GM-10 como exigência de auditorias extensas e custosas: o componente descreve avaliação de impacto esperada, mas não especifica tais auditorias nem seus custos. A simplificação para startups… (versão anterior) |


Decisão: [ ] accept   [ ] modify   [ ] reject   [ ] defer

### P070 · modify · GM-10 (Avaliação de impacto algorítmico e direitos das pessoas afetadas)

**Não tratar GM-10 como vigente; não adiar quem já sofre negativa**

Reviso a conclusão de C0102-R2; mantenho o diagnóstico. As contestações procedem onde a redação anterior adia a avaliação integral e reduz a contestação a um patamar mínimo: isso ignora operação já em curso. BRF-CTX-PUBSVC, premissa fictícia, descreve 37 sistemas federais em produção, 6 com avaliação de impacto publicada e 2 com canal de contestação humana (IND-PUBLIC-AI-SYSTEMS). BRF-POS-AFF relata negativas automatizadas sem explicação. Não é encargo futuro. Retiro o adiamento para sistemas já em produção que negam, restringem ou condicionam direito, e retiro a contestação mínima como piso. Para esses sistemas o piso é dever vigente da LGPD (GM-03): revisão de decisão fundada unicamente em tratamento automatizado, com explicação compreensível e canal humano acessível, a cargo do gestor agora — não espera do PL 2338, que segue em tramitação e não é obrigação vigente (CTX-01, GM-04), nem da posse de janeiro de 2027 (CTX-03). O excesso que ainda justifica modify em GM-10 é outro. O componente entra como mecanismo esperado, com tópicos inferidos, e não documenta o texto do projeto. Contá-lo como cobertura já exigível para todos os 37, sem fila por impacto sobre direitos e sem custeio explícito no orçamento anual, gera insegurança jurídica do gestor (BRF-POS-PUBOP) e não repara o dano já relatado. Reformulação pedida: separar no GM-10 o que o texto oficial confirmar do que é recomendação deste conselho; fila documentada com os sistemas em produção que negam ou restringem direito na frente, avaliados no ciclo orçamentário corrente; os demais entram por impacto, com custo explícito, sem dispensar a revisão da LGPD. O que mudaria a posição: texto oficial do substitutivo com o alcance da avaliação, e a lista dos 37 por efeito sobre benefícios, hoje ausente. A redação anterior subestimou o ponto cego desta perspectiva sintética — a experiência de quem contesta a decisão.

- Levantada por: publicOperators
- Sinais: a favor: 1 · contra: 2 · sem posição: 5 estrato(s); contestada
- Fontes: BRF-CTX-PUBSVC, BRF-POS-AFF, BRF-POS-PUBOP, LGPD, GM-03, GM-04, GM-10, CTX-01, CTX-03, IND-PUBLIC-AI-SYSTEMS · tensões: T5, T6

| Estrato | Posição | Assentos | Argumento |
|---|---|---|---|
| Reguladores / fiscalização | sem posição | 0/3 | - |
| Poder público operador | a favor | 1/2 | a favor: GM-10 trata avaliação de impacto algorítmico e direitos de explicação e contestação como mecanismo esperado, com tópicos só inferidos, e não está em vigor. Mantê-lo sem restrição — avaliação integral para sistemas públi… (versão anterior) / a favor: Reviso a conclusão de C0102-R2; mantenho o diagnóstico. As contestações procedem onde a redação anterior adia a avaliação integral e reduz a contestação a um patamar mínimo: isso ignora operação já em curso. BRF-CTX-PUB… |
| Empresas / startups | sem posição | 0/3 | - |
| Pesquisa interdisciplinar | sem posição | 0/3 | - |
| Sociedade civil e direitos | contra | 3/3 | contra: Contesto o adiamento da avaliação integral de impacto (GM-10) com contestação só mínima. O próprio BRF-CTX-PUBSVC — premissa fictícia — já descreve 37 sistemas federais em produção, 6 com avaliação de impacto publicada … (versão anterior) / contra: Contesto o adiamento da avaliação integral de impacto em GM-10 para sistemas públicos. O argumento de custo e fila é válido como priorização, mas adiar a avaliação ignora que 37 sistemas federais já operam, só 6 têm ava… (versão anterior) |
| Trabalhadores / profissões | sem posição | 0/2 | - |
| Grupos diretamente afetados | contra | 2/2 | contra: O diagnóstico de que GM-10 é mecanismo esperado e não vigente procede; a conclusão de adiar avaliação integral e manter só contestação mínima não. Com 37 sistemas federais já em produção, 6 com avaliação de impacto publ… (versão anterior) / contra: Contesta-se a proposição de postergar salvaguardas essenciais e fixar a contestação em um patamar meramente 'mínimo'. Beneficiários de programas sociais já sofrem negativas automatizadas desprovidas de explicação compre… (versão anterior) |
| Infraestrutura / ambiente | sem posição | 0/2 | - |


Decisão: [ ] accept   [ ] modify   [ ] reject   [ ] defer

### P077 · modify · GM-20 (IA Brasil: IA no serviço público (CPQD, Serpro e Dataprev))

**Adequação Escalonada de Salvaguardas e Contestação em IA Pública**

Modificar o componente GM-20 para condicionar a expansão de sistemas de IA nos serviços públicos federais à implementação de plano escalonado de conformidade que assegure auditoria de viés, justificativa inteligível e garantia de canais acessíveis de contestação com revisão humana efetiva, priorizando a regularização dos sistemas que impactam diretamente concessão, suspensão ou indeferimento de benefícios sociais e serviços essenciais.

- Levantada por: civilSociety
- Sinais: contra: 1 · propõe ajuste: 1 · sem posição: 6 estrato(s); contestada
- Fontes: BRF-CTX-PUBSVC, BRF-POS-AFF, BRF-POS-CIV, BRF-POS-PUBOP, LGPD · traços de contexto: CF-01, CF-13 · tensões: T5, T6

| Estrato | Posição | Assentos | Argumento |
|---|---|---|---|
| Reguladores / fiscalização | sem posição | 0/3 | - |
| Poder público operador | contra | 2/2 | contra: Contesto o alcance, não o diagnóstico. O descompasso está medido: 37 sistemas em produção, 6 com avaliação publicada, 2 com contestação humana (BRF-CTX-PUBSVC). A cláusula de barreira que condiciona a operação de GM-20 … (versão anterior) / contra: Contesto a 'cláusula de barreira' que condiciona a operação de IA em serviços essenciais à prévia existência de revisão humana, sem regra de transição. No mundo simulado, 35 dos 37 sistemas federais em produção não têm … (versão anterior) |
| Empresas / startups | sem posição | 0/3 | - |
| Pesquisa interdisciplinar | sem posição | 0/3 | - |
| Sociedade civil e direitos | propõe ajuste | 1/3 | a favor: Em resposta às ponderações de C0167-R3 e C0171-R3 sobre o risco de colapso operacional dos 37 sistemas federais em produção (BRF-CTX-PUBSVC), revisa-se o alcance do excesso em GM-20. O excesso não reside na automação em… / propõe ajuste: Modificar o componente GM-20 para condicionar a expansão de sistemas de IA nos serviços públicos federais à implementação de plano escalonado de conformidade que assegure auditoria de viés, justificativa inteligível e g… |
| Trabalhadores / profissões | sem posição | 0/2 | - |
| Grupos diretamente afetados | sem posição | 0/2 | - |
| Infraestrutura / ambiente | sem posição | 0/2 | - |


Decisão: [ ] accept   [ ] modify   [ ] reject   [ ] defer


## Q3. Especificidades do contexto para uma vantagem competitiva distintiva (19)

### P003 · modify · GM-18 (Modelos de linguagem em português)

**Avaliação de modelos em português para tarefas profissionais**

Redação proposta: Financiar avaliações independentes de modelos em português brasileiro em tarefas profissionais e variedades regionais, com participação remunerada de trabalhadores e proteção de dados. Publicar desempenho, custos e limitações em comparação com alternativas disponíveis. A combinação da escala linguística brasileira com sua base científica pública pode gerar avaliações difíceis de reproduzir sem conhecimento desse contexto, mas é uma hipótese, não vantagem comprovada. Custos elevados ou desempenho inferior nas comparações justificariam redimensionar o programa.

- Levantada por: workers
- Sinais: propõe ajuste: 1 · sem posição: 7 estrato(s)
- Fontes: GM-18, CF-03, CF-09, CF-11 · traços de contexto: CF-03, CF-09, CF-11 · tensões: T3

| Estrato | Posição | Assentos | Argumento |
|---|---|---|---|
| Reguladores / fiscalização | sem posição | 0/3 | - |
| Poder público operador | sem posição | 0/2 | - |
| Empresas / startups | sem posição | 0/3 | - |
| Pesquisa interdisciplinar | sem posição | 0/3 | - |
| Sociedade civil e direitos | sem posição | 0/3 | - |
| Trabalhadores / profissões | propõe ajuste | 1/2 | a favor: A escala do português brasileiro, combinada à base científica pública, pode favorecer modelos e avaliações adaptados a tarefas profissionais brasileiras, uma combinação menos reproduzível sem acesso a esse contexto ling… / propõe ajuste: Redação proposta: Financiar avaliações independentes de modelos em português brasileiro em tarefas profissionais e variedades regionais, com participação remunerada de trabalhadores e proteção de dados. Publicar desempe… |
| Grupos diretamente afetados | sem posição | 0/2 | - |
| Infraestrutura / ambiente | sem posição | 0/2 | - |


Decisão: [ ] accept   [ ] modify   [ ] reject   [ ] defer

### P007 · modify · GM-18 (Modelos de linguagem em português)

**Modelos e avaliações para o português brasileiro**

Vincular o desenvolvimento de modelos em português a acesso competitivo à computação para pesquisa pública e pequenas empresas e a avaliações independentes, publicadas por variedades do português brasileiro. A combinação hipotética da escala linguística brasileira com a base científica pública pode produzir avaliações adaptadas ao contexto local difíceis de reproduzir sem essa experiência. Publicar custos de computação e operação e comparar qualidade e custo com alternativas; rever o programa se os resultados não sustentarem a vantagem. A dependência de chips e o impacto energético permanecem riscos.

- Levantada por: infrastructure
- Sinais: propõe ajuste: 1 · sem posição: 7 estrato(s)
- Fontes: CF-02, CF-03, CF-09, CF-12, PBIA-HPC, GM-18 · traços de contexto: CF-02, CF-03, CF-09, CF-12 · tensões: T1, T2

| Estrato | Posição | Assentos | Argumento |
|---|---|---|---|
| Reguladores / fiscalização | sem posição | 0/3 | - |
| Poder público operador | sem posição | 0/2 | - |
| Empresas / startups | sem posição | 0/3 | - |
| Pesquisa interdisciplinar | sem posição | 0/3 | - |
| Sociedade civil e direitos | sem posição | 0/3 | - |
| Trabalhadores / profissões | sem posição | 0/2 | - |
| Grupos diretamente afetados | sem posição | 0/2 | - |
| Infraestrutura / ambiente | propõe ajuste | 1/2 | a favor: Vincular GM-18 a acesso competitivo à computação nacional para pesquisa pública e pequenas empresas, com avaliações públicas de desempenho em português brasileiro e custos de operação plurianuais. A combinação da escala… / propõe ajuste: Vincular o desenvolvimento de modelos em português a acesso competitivo à computação para pesquisa pública e pequenas empresas e a avaliações independentes, publicadas por variedades do português brasileiro. A combinaçã… |


Decisão: [ ] accept   [ ] modify   [ ] reject   [ ] defer

### P014 · modify · GM-03 (Lei Geral de Proteção de Dados (Lei 13.709/2018))

**Contestação acessível unificada na infraestrutura digital pública nacional**

O Brasil pode estruturar uma vantagem distintiva de governança ao articular sua infraestrutura pública digital nacional de ampla escala (Pix e gov.br, CF-01) com os órgãos de controle externo e a cultura de contestabilidade pública (CF-13). Em vez de tratar direitos e explicabilidade apenas como conformidade reativa, o país deve modificar a aplicação prática do regime de direitos da LGPD (GM-03) integrando diretamente ao portal gov.br um módulo padronizado de explicação em linguagem acessível e protocolo direto de reanálise humana de decisões algorítmicas estatais. Esse arranjo transforma a inclusão social e o devido processo digital em ativo regulatório próprio e de alta confiança, alicerçado em ativos estatais que outras nações em desenvolvimento não possuem de forma unificada.

- Levantada por: affectedGroups
- Sinais: a favor: 1 · sem posição: 7 estrato(s); só o estrato autor se pronunciou; REVISÃO JURÍDICA
- Fontes: LGPD, BRF-CTX-PUBSVC, BRF-POS-AFF · traços de contexto: CF-01, CF-13 · tensões: T6

| Estrato | Posição | Assentos | Argumento |
|---|---|---|---|
| Reguladores / fiscalização | sem posição | 0/3 | - |
| Poder público operador | sem posição | 0/2 | - |
| Empresas / startups | sem posição | 0/3 | - |
| Pesquisa interdisciplinar | sem posição | 0/3 | - |
| Sociedade civil e direitos | sem posição | 0/3 | - |
| Trabalhadores / profissões | sem posição | 0/2 | - |
| Grupos diretamente afetados | a favor | 1/2 | a favor: O Brasil pode estruturar uma vantagem distintiva de governança ao articular sua infraestrutura pública digital nacional de ampla escala (Pix e gov.br, CF-01) com os órgãos de controle externo e a cultura de contestabili… |
| Infraestrutura / ambiente | sem posição | 0/2 | - |


Decisão: [ ] accept   [ ] modify   [ ] reject   [ ] defer

### P020 · modify · GM-20 (IA Brasil: IA no serviço público (CPQD, Serpro e Dataprev))

**IA pública sobre trilhos abertos de gov.br e Pix**

A vantagem distintiva não é adotar IA no governo — isso se copia. É obrigar a IA de serviço público a operar sobre trilhos que a hipótese de trabalho atribui ao Brasil em escala populacional: identidade e serviços digitais (gov.br) e pagamentos instantâneos (Pix) (CF-01, asserção, não achado). Poucos países juntam esses dois trilhos a empresas públicas de tecnologia já dentro do Estado (GM-20). Desenho: modificar GM-20 para que CPQD, Serpro e Dataprev sejam integradoras de interfaces abertas sobre esses trilhos, com portabilidade e mais de um fornecedor apto, e não porta de entrada exclusiva. O ganho de produtividade não exige reconstruir identidade e pagamento em cada contrato nem ampliar a dependência de nuvem estrangeira (CF-12, BRF-CTX-COMPUTE, premissa). Custo: padrão de interface e cláusula de compras no orçamento anual, não novo supercomputador (GM-17). Risco: se a interface virar gateway obrigatório das três estatais, o lock-in só muda de fornecedor privado para público — conflito desta perspectiva, avaliada por metas de digitalização (BRF-POS-PUBOP). A vantagem deixa de ser distintiva se a cobertura de CF-01 não se confirmar ou se o padrão não for exigível na lei de licitações. Não se afirma adesão da população.

- Levantada por: publicOperators
- Sinais: a favor: 1 · sem posição: 7 estrato(s); só o estrato autor se pronunciou
- Fontes: PBIA-DOC, BRF-POS-PUBOP, BRF-CTX-COMPUTE, GM-17, GM-20, CF-01, CF-12 · traços de contexto: CF-01, CF-12 · tensões: T2

| Estrato | Posição | Assentos | Argumento |
|---|---|---|---|
| Reguladores / fiscalização | sem posição | 0/3 | - |
| Poder público operador | a favor | 1/2 | a favor: A vantagem distintiva não é adotar IA no governo — isso se copia. É obrigar a IA de serviço público a operar sobre trilhos que a hipótese de trabalho atribui ao Brasil em escala populacional: identidade e serviços digit… |
| Empresas / startups | sem posição | 0/3 | - |
| Pesquisa interdisciplinar | sem posição | 0/3 | - |
| Sociedade civil e direitos | sem posição | 0/3 | - |
| Trabalhadores / profissões | sem posição | 0/2 | - |
| Grupos diretamente afetados | sem posição | 0/2 | - |
| Infraestrutura / ambiente | sem posição | 0/2 | - |

- Sob `new-government-priorities`: Premissa de cenário, não previsão: o governo empossado em 2027 redefine prioridades e a coordenação institucional da IA. O resultado eleitoral não está no pacote (CTX-03); não infiro a direção da mudança. C0103-R2 só continua válido em part

Decisão: [ ] accept   [ ] modify   [ ] reject   [ ] defer

### P024 · modify · GM-18 (Modelos de linguagem em português)

**Avaliações independentes para o português brasileiro**

GM-18 deverá financiar avaliações independentes e reproduzíveis de modelos em português brasileiro e variedades regionais, com acesso competitivo à computação e divulgação de resultados, custos e metodologia, respeitados os direitos sobre dados. A combinação da escala linguística brasileira com a base científica pública pode gerar testes contextualizados difíceis de reproduzir sem esse conhecimento local; não garante superioridade competitiva. Comparações de qualidade e custo com alternativas internacionais poderão confirmar ou refutar a hipótese.

- Levantada por: business
- Sinais: propõe ajuste: 1 · sem posição: 7 estrato(s)
- Fontes: GM-18, PBIA-HPC, LGPD, CF-03, CF-09 · traços de contexto: CF-03, CF-09 · tensões: T2

| Estrato | Posição | Assentos | Argumento |
|---|---|---|---|
| Reguladores / fiscalização | sem posição | 0/3 | - |
| Poder público operador | sem posição | 0/2 | - |
| Empresas / startups | propõe ajuste | 1/3 | a favor: GM-18 poderia financiar avaliações independentes e conjuntos de teste para português brasileiro e variedades regionais, com acesso competitivo à computação e publicação dos resultados. A combinação hipotética da escala … / propõe ajuste: GM-18 deverá financiar avaliações independentes e reproduzíveis de modelos em português brasileiro e variedades regionais, com acesso competitivo à computação e divulgação de resultados, custos e metodologia, respeitado… |
| Pesquisa interdisciplinar | sem posição | 0/3 | - |
| Sociedade civil e direitos | sem posição | 0/3 | - |
| Trabalhadores / profissões | sem posição | 0/2 | - |
| Grupos diretamente afetados | sem posição | 0/2 | - |
| Infraestrutura / ambiente | sem posição | 0/2 | - |


Decisão: [ ] accept   [ ] modify   [ ] reject   [ ] defer

### P027 · modify · GM-10 (Avaliação de impacto algorítmico e direitos das pessoas afetadas)

**Contestabilidade e transparência algorítmica nativas acopladas à infraestrutura gov.br e instâncias de controle**

O Brasil dispõe de uma oportunidade ímpar de converter salvaguardas de direitos em vantagem competitiva distintiva ao acoplar mecanismos padronizados de contestabilidade, explicação algorítmica e transparência ativa diretamente à infraestrutura digital pública unificada (CF-01, gov.br) e ao ecossistema de controle externo e defensoria (CF-13, MP, TCU, Defensoria Pública). Em vez de tratar direitos como fricção regulatória, criar uma arquitetura de IA pública auditável por design com botão unificado de recurso humano via gov.br gera confiança institucional e estabelece um padrão internacional exportável de transparência pública. A vantagem é altamente distintiva porque decorre da escala de uma plataforma pública digital com mais de 150 milhões de identidades (CF-01) associada à cultura institucionalizada de controle externo e contestabilidade (CF-13), algo inviável em nações com serviços digitais fragmentados. O custo envolve adequar sistemas legados e treinar servidores para responder recursos em tempo razoável.

- Levantada por: civilSociety
- Sinais: a favor: 1 · sem posição: 7 estrato(s); só o estrato autor se pronunciou
- Fontes: BRF-POS-CIV, BRF-CTX-PUBSVC, LGPD, BRF-POS-PUBOP · traços de contexto: CF-01, CF-13 · tensões: T5, T6

| Estrato | Posição | Assentos | Argumento |
|---|---|---|---|
| Reguladores / fiscalização | sem posição | 0/3 | - |
| Poder público operador | sem posição | 0/2 | - |
| Empresas / startups | sem posição | 0/3 | - |
| Pesquisa interdisciplinar | sem posição | 0/3 | - |
| Sociedade civil e direitos | a favor | 1/3 | a favor: O Brasil dispõe de uma oportunidade ímpar de converter salvaguardas de direitos em vantagem competitiva distintiva ao acoplar mecanismos padronizados de contestabilidade, explicação algorítmica e transparência ativa dir… |
| Trabalhadores / profissões | sem posição | 0/2 | - |
| Grupos diretamente afetados | sem posição | 0/2 | - |
| Infraestrutura / ambiente | sem posição | 0/2 | - |


Decisão: [ ] accept   [ ] modify   [ ] reject   [ ] defer

### P030 · modify · GM-16 (Painel público de acompanhamento do PBIA)

**Registro público de IA estatal com contestação multicanal**

Modificar GM-16 (painel público) ou criar registro público de sistemas de IA estatais, separado do painel do PBIA. Campos mínimos: finalidade, órgão responsável, fornecedor, existência de avaliação de impacto e canal de contestação, com link de contestação no gov.br e alternativa presencial/telefônica. Implantação em fases, começando pelos sistemas que afetam benefícios. A vantagem é hipótese: depende de CF-01 e CF-13, que são traços de contexto não verificados. Não condicionar a supervisão contínua da ANPD à pilha Pix/SUS, ponto que retiro por falta de base jurídica e de capacidade.

- Levantada por: civilSociety
- Sinais: propõe ajuste: 1 · sem posição: 7 estrato(s)
- Fontes: BRF-CTX-PUBSVC, EBIA-TCU, PBIA-AXES, BRF-CTX-GOVCAP · traços de contexto: CF-01, CF-13, CF-07 · tensões: T6, T5

| Estrato | Posição | Assentos | Argumento |
|---|---|---|---|
| Reguladores / fiscalização | sem posição | 0/3 | - |
| Poder público operador | sem posição | 0/2 | - |
| Empresas / startups | sem posição | 0/3 | - |
| Pesquisa interdisciplinar | sem posição | 0/3 | - |
| Sociedade civil e direitos | propõe ajuste | 1/3 | a favor: Vantagem distintiva: a infraestrutura pública digital de escala nacional (gov.br, Pix; CF-01) combinada com a cultura de contestação e controle externo (CF-13) permite um registro público nacional de sistemas de IA esta… / propõe ajuste: Modificar GM-16 (painel público) ou criar registro público de sistemas de IA estatais, separado do painel do PBIA. Campos mínimos: finalidade, órgão responsável, fornecedor, existência de avaliação de impacto e canal de… |
| Trabalhadores / profissões | sem posição | 0/2 | - |
| Grupos diretamente afetados | sem posição | 0/2 | - |
| Infraestrutura / ambiente | sem posição | 0/2 | - |


Decisão: [ ] accept   [ ] modify   [ ] reject   [ ] defer

### P037 · modify · GM-18 (Modelos de linguagem em português)

**Modelos e avaliações reproduzíveis para o português brasileiro**

Redação proposta para GM-18: «Além de desenvolver modelos em português, selecionar competitivamente equipes científicas independentes para produzir avaliações reproduzíveis por variedades do português brasileiro e tarefas definidas, com acesso publicado e limitado à capacidade de GM-17. Divulgar métodos, resultados, custos de operação e limites dos testes; abrir apenas dados e artefatos cuja divulgação seja compatível com direitos e proteção de dados, sem pressupor abertura de bases sensíveis ou de línguas indígenas.» A vantagem é uma hipótese ligada à escala linguística e à base científica brasileiras, não uma consequência automática de instalar um supercomputador. Comparações de desempenho, custo e acesso com alternativas externas deverão orientar a continuidade do programa.

- Levantada por: research
- Sinais: propõe ajuste: 1 · sem posição: 7 estrato(s)
- Fontes: GM-18, GM-17, PBIA-HPC, CF-03, CF-09, CF-14 · traços de contexto: CF-03, CF-09, CF-14 · tensões: T2

| Estrato | Posição | Assentos | Argumento |
|---|---|---|---|
| Reguladores / fiscalização | sem posição | 0/3 | - |
| Poder público operador | sem posição | 0/2 | - |
| Empresas / startups | sem posição | 0/3 | - |
| Pesquisa interdisciplinar | propõe ajuste | 1/3 | a favor: Transformar o GM-18 de desenvolvimento de modelos em português em um programa de modelos e avaliações reproduzíveis: reservar acesso à infraestrutura do GM-17 para equipes científicas independentes, publicar resultados … / propõe ajuste: Redação proposta para GM-18: «Além de desenvolver modelos em português, selecionar competitivamente equipes científicas independentes para produzir avaliações reproduzíveis por variedades do português brasileiro e taref… |
| Sociedade civil e direitos | sem posição | 0/3 | - |
| Trabalhadores / profissões | sem posição | 0/2 | - |
| Grupos diretamente afetados | sem posição | 0/2 | - |
| Infraestrutura / ambiente | sem posição | 0/2 | - |


Decisão: [ ] accept   [ ] modify   [ ] reject   [ ] defer

### P041 · add · rights-redress

**Contestação de IA pública via gov.br, justiciável**

Traços CF-01 (gov.br e Pix em escala nacional) e CF-13 (TCU, Ministério Público e Judiciário) permitem um desenho difícil de copiar: o gov.br como ponto obrigatório de explicação em linguagem leiga, pedido de revisão humana e prazo rastreável para decisões automatizadas dos serviços federais, interoperável com registro público dos sistemas, em vez de canais fragmentados por órgão. A vantagem nasce da infraestrutura pública já habitada pela população e de controle externo já capaz de tornar política de IA justiciável (EBIA-TCU), não de um portal novo. Custo: integrar os 37 sistemas em produção (IND-PUBLIC-AI-SYSTEMS; BRF-CTX-PUBSVC). Risco: excluir quem está fora do gov.br (CF-11); o canal digital não pode ser exclusivo. Complementa GM-03; não espera GM-04. Evidência que enfraqueceria a tese: cobertura do gov.br concentrada longe dos grupos com negativas automatizadas relatadas em BRF-POS-AFF.

- Levantada por: civilSociety
- Sinais: a favor: 1 · sem posição: 7 estrato(s); só o estrato autor se pronunciou
- Fontes: CF-01, CF-13, CF-11, BRF-CTX-PUBSVC, BRF-POS-AFF, EBIA-TCU, GM-03, GM-04, IND-PUBLIC-AI-SYSTEMS · traços de contexto: CF-01, CF-13 · tensões: T6

| Estrato | Posição | Assentos | Argumento |
|---|---|---|---|
| Reguladores / fiscalização | sem posição | 0/3 | - |
| Poder público operador | sem posição | 0/2 | - |
| Empresas / startups | sem posição | 0/3 | - |
| Pesquisa interdisciplinar | sem posição | 0/3 | - |
| Sociedade civil e direitos | a favor | 1/3 | a favor: Traços CF-01 (gov.br e Pix em escala nacional) e CF-13 (TCU, Ministério Público e Judiciário) permitem um desenho difícil de copiar: o gov.br como ponto obrigatório de explicação em linguagem leiga, pedido de revisão hu… |
| Trabalhadores / profissões | sem posição | 0/2 | - |
| Grupos diretamente afetados | sem posição | 0/2 | - |
| Infraestrutura / ambiente | sem posição | 0/2 | - |


Decisão: [ ] accept   [ ] modify   [ ] reject   [ ] defer

### P047 · modify · GM-20 (IA Brasil: IA no serviço público (CPQD, Serpro e Dataprev))

**Exigibilidade na pilha pública já existente**

A vantagem distintiva não é criar outra autoridade, e sim fazer a exigibilidade circular na pilha que o contexto brasileiro já descreve em escala. CF-01 (Pix e gov.br, hipótese de trabalho), CF-05 (SUS de escala nacional; uso em saúde como alto risco só segundo a imprensa) e CF-10 (ANPD já em operação na LGPD, capacidade para IA em dúvida) permitem um desenho difícil de copiar: contestação e explicação de decisão automatizada do poder público no próprio gov.br, trilha de auditoria no operador de GM-20 (Serpro e Dataprev) e supervisão amostral pela autoridade de dados já existente, em vez de inspeção caso a caso incompatível com IND-AI-INSPECTORS. CF-13 e EBIA-TCU indicam que controle externo já incide sobre política de IA e pode amostrar sistemas públicos; não há fonte de posição de TCU, MP ou Judiciário no pacote, e esta perspectiva não fala por eles. Poucos países reúnem identidade e serviços digitais de cobertura ampla, sistema único de saúde público e autoridade de dados já aplicada a decisão automatizada (GM-03). Custo e risco: concentração de logs, vigilância administrativa, dependência de poucos operadores e sobrecarga da ANPD — interesse institucional desta perspectiva, não prova de capacidade. Proposta: modificar GM-20 para tornar esse trilho condição de operação, com base na LGPD vigente, sem esperar o SIA (GM-05, proposed). Não é transparência genérica: sem gov.br e sem SUS o multiplicador desaparece. A posição cai se CF-01 ou CF-05 forem refutados, ou se os sistemas de GM-20 não tratarem dado pessoal nem negarem benefício.

- Levantada por: regulators
- Sinais: a favor: 1 · sem posição: 7 estrato(s); só o estrato autor se pronunciou
- Fontes: LGPD, BRF-CTX-GOVCAP, BRF-CTX-PUBSVC, EBIA-TCU, PL2338-SENADO, IND-AI-INSPECTORS, GM-03, GM-05, GM-13, GM-20, CF-01, CF-05, CF-10, CF-13 · traços de contexto: CF-01, CF-05, CF-10, CF-13 · tensões: T5, T6

| Estrato | Posição | Assentos | Argumento |
|---|---|---|---|
| Reguladores / fiscalização | a favor | 1/3 | a favor: A vantagem distintiva não é criar outra autoridade, e sim fazer a exigibilidade circular na pilha que o contexto brasileiro já descreve em escala. CF-01 (Pix e gov.br, hipótese de trabalho), CF-05 (SUS de escala naciona… |
| Poder público operador | sem posição | 0/2 | - |
| Empresas / startups | sem posição | 0/3 | - |
| Pesquisa interdisciplinar | sem posição | 0/3 | - |
| Sociedade civil e direitos | sem posição | 0/3 | - |
| Trabalhadores / profissões | sem posição | 0/2 | - |
| Grupos diretamente afetados | sem posição | 0/2 | - |
| Infraestrutura / ambiente | sem posição | 0/2 | - |

- Sob `new-government-priorities`: Sob new-government-priorities (governo empossado em 2027 redefine prioridades e coordenação; coordinationChange; resultado eleitoral fora do pacote, CTX-03), C0137-R2 permanece válido só na pilha legal, não no veículo de coordenação de 2026

Decisão: [ ] accept   [ ] modify   [ ] reject   [ ] defer

### P051 · modify · GM-20 (IA Brasil: IA no serviço público (CPQD, Serpro e Dataprev))

**Contestação no trilho Pix/gov.br como vantagem distinta**

Complemento de GM-20 (hipótese de desenho, não obrigação extraída da LGPD): a mesma calha de identidade e pagamento em escala nacional (Pix e gov.br, CF-01) deve poder entregar, no ato da negativa de benefício, explicação em linguagem leiga, pedido de revisão e prazo rastreável, com via ao controle externo (CF-13, EBIA-TCU). Não é portal único nem só digital: convive com canais presenciais e telefônicos equivalentes (CF-11). A distinção não é transparência genérica — é usar a calha que a pessoa afetada já percorre, tornada justiciável. Custo: integração nos sistemas em produção e atendimento presencial onde a conectividade falha. Risco: exclusão se o trilho digital for o único. O pacote não documenta que decisões de benefícios já trafeguem por Pix/gov.br; a tese cai se isso for refutado.

- Levantada por: affectedGroups
- Sinais: propõe ajuste: 1 · sem posição: 7 estrato(s)
- Fontes: CF-01, CF-13, CF-11, CF-12, GM-03, GM-20, LGPD, EBIA-TCU, IND-FOREIGN-COMPUTE-SHARE · traços de contexto: CF-01, CF-13, CF-11 · tensões: T6

| Estrato | Posição | Assentos | Argumento |
|---|---|---|---|
| Reguladores / fiscalização | sem posição | 0/3 | - |
| Poder público operador | sem posição | 0/2 | - |
| Empresas / startups | sem posição | 0/3 | - |
| Pesquisa interdisciplinar | sem posição | 0/3 | - |
| Sociedade civil e direitos | sem posição | 0/3 | - |
| Trabalhadores / profissões | sem posição | 0/2 | - |
| Grupos diretamente afetados | propõe ajuste | 1/2 | a favor: A combinação de Pix e gov.br em escala nacional (CF-01), controle externo que pode tornar a governança justiciável (CF-13, EBIA-TCU) e LGPD já em vigor (GM-03) não se reduz a transparência genérica: a mesma calha de ide… / propõe ajuste: Complemento de GM-20 (hipótese de desenho, não obrigação extraída da LGPD): a mesma calha de identidade e pagamento em escala nacional (Pix e gov.br, CF-01) deve poder entregar, no ato da negativa de benefício, explicaç… |
| Infraestrutura / ambiente | sem posição | 0/2 | - |


Decisão: [ ] accept   [ ] modify   [ ] reject   [ ] defer

### P058 · modify · GM-18 (Modelos de linguagem em português)

**Avaliações reproduzíveis em português, sem abertura uniforme de dados sensíveis**

O desenvolvimento de modelos em português na infraestrutura nacional (PBIA-HPC, GM-17) passa a exigir acesso competitivo de equipes científicas independentes, com critérios públicos de fila não exclusiva de quem executa o plano, e publicação de conjuntos de teste e resultados por variedades do português brasileiro, em licença de reuso científico, com método apoiado pelo GM-21. Não unifica abertura de dados de saúde nem de biodiversidade, que seguem a LGPD e regimes próprios não desenhados aqui, e não cria regra sobre línguas indígenas, sem posição documentada no pacote. Não se encampa arquitetura que reúna língua, saúde e biodiversidade sob GM-18. Hipótese, não achado: a escala do português com baixa representação em corpora (CF-03) mais a base científica pública (CF-09) pode gerar avaliações difíceis de copiar; mercado amplo e o rótulo de soberania não bastam, e a dependência de nuvem estrangeira (CF-12) permanece. Custo: operação do HPC depois de 2028. Mudaria a hipótese comparação pública de qualidade, custo e acesso regional — o censo fictício concentra 71% dos especialistas no Sudeste (BRF-CTX-TALENT) — ou texto oficial que já imponha esse desenho.

- Levantada por: research
- Sinais: propõe ajuste: 1 · sem posição: 7 estrato(s)
- Fontes: PBIA-HPC, PBIA-DOC, BRF-POS-RES, CF-03, CF-09, CF-12, CF-14, GM-17, GM-21 · traços de contexto: CF-03, CF-09, CF-14, CF-12 · tensões: T1, T2

| Estrato | Posição | Assentos | Argumento |
|---|---|---|---|
| Reguladores / fiscalização | sem posição | 0/3 | - |
| Poder público operador | sem posição | 0/2 | - |
| Empresas / startups | sem posição | 0/3 | - |
| Pesquisa interdisciplinar | propõe ajuste | 1/3 | a favor: A vantagem distintiva não é abrir ciência, prática copiável por qualquer país. A hipótese, não o achado, é que a governança do modelo em português pode nascer de um traço difícil de copiar: escala continental do portugu… / propõe ajuste: O desenvolvimento de modelos em português na infraestrutura nacional (PBIA-HPC, GM-17) passa a exigir acesso competitivo de equipes científicas independentes, com critérios públicos de fila não exclusiva de quem executa… |
| Sociedade civil e direitos | sem posição | 0/3 | - |
| Trabalhadores / profissões | sem posição | 0/2 | - |
| Grupos diretamente afetados | sem posição | 0/2 | - |
| Infraestrutura / ambiente | sem posição | 0/2 | - |


Decisão: [ ] accept   [ ] modify   [ ] reject   [ ] defer

### P065 · modify · GM-18 (Modelos de linguagem em português)

**Modelos em português com avaliações independentes e regionais**

Modelos de linguagem em português: além de desenvolver modelos, apoiar avaliações independentes e reutilizáveis de desempenho em tarefas de serviço público, discriminadas por variedades do português brasileiro e contextos regionais. Publicar métodos, resultados e custo computacional, com acesso à infraestrutura sujeito a orçamento e proteção de dados; o centro de transparência poderá apoiar os testes, sem assumir fiscalização. A hipótese de vantagem difícil de copiar combina a escala e diversidade linguística brasileiras com a base científica pública, mas não está demonstrada: comparar qualidade, custo e acesso com alternativas antes de ampliar o programa. Evitar publicar dados pessoais ou corpora sensíveis como condição dos testes.

- Levantada por: regulators
- Sinais: propõe ajuste: 1 · sem posição: 7 estrato(s)
- Fontes: CF-03, CF-09, CF-14, GM-18, GM-21, PBIA-DOC · traços de contexto: CF-03, CF-09, CF-14 · tensões: T4

| Estrato | Posição | Assentos | Argumento |
|---|---|---|---|
| Reguladores / fiscalização | propõe ajuste | 1/3 | a favor: Modificar GM-18 para incluir, junto aos modelos em português, avaliações independentes e reutilizáveis de desempenho em serviços públicos, estratificadas por variedades do português brasileiro e contextos regionais; GM-… / propõe ajuste: Modelos de linguagem em português: além de desenvolver modelos, apoiar avaliações independentes e reutilizáveis de desempenho em tarefas de serviço público, discriminadas por variedades do português brasileiro e context… |
| Poder público operador | sem posição | 0/2 | - |
| Empresas / startups | sem posição | 0/3 | - |
| Pesquisa interdisciplinar | sem posição | 0/3 | - |
| Sociedade civil e direitos | sem posição | 0/3 | - |
| Trabalhadores / profissões | sem posição | 0/2 | - |
| Grupos diretamente afetados | sem posição | 0/2 | - |
| Infraestrutura / ambiente | sem posição | 0/2 | - |


Decisão: [ ] accept   [ ] modify   [ ] reject   [ ] defer

### P066 · modify · GM-17 (Infraestrutura nacional de computação (supercomputador e armazenamento))

**Energia para computação: omissão, não vantagem comprovada**

Revisão de C0152-R2 após C0195-R3: aceito que um critério de localização para data centers, por si só, é boa prática genérica e não constitui vantagem distintiva. Reclassifico o achado como omissão (energy-environment, add em GM-17), não como vantagem. O que mantenho: a demanda de data centers cresce 18% a.a. (BRF-CTX-COMPUTE) e há gargalo de transmissão (CF-02, BRF-POS-INF), e o modelo não diz como a capacidade do PBIA-HPC será atendida por energia e rede. Para PMEs usuárias, o efeito é no custo e na previsibilidade de preço da computação, e é aí que a lacuna pesa. Qualquer vantagem distintiva exigiria combinar a matriz renovável (CF-02) com oferta nacional de computação de baixo carbono para modelos em português (CF-03). Isso só se sustenta se o gargalo de transmissão for resolvido, e não há estimativa de energia adicional, emissões ou custo no pacote. Trato isso como hipótese. Mudaria de posição com estimativas de capacidade de transmissão e custo por kWh nos locais candidatos.

- Levantada por: business
- Sinais: a favor: 1 · contra: 1 · sem posição: 6 estrato(s); contestada
- Fontes: BRF-CTX-COMPUTE, BRF-POS-INF, PBIA-HPC, GM-17 · traços de contexto: CF-02, CF-03, CF-12 · tensões: T2

| Estrato | Posição | Assentos | Argumento |
|---|---|---|---|
| Reguladores / fiscalização | contra | 1/3 | contra: Contesto C0152-R2 como vantagem competitiva. O trecho se apresenta como omissão — critério de localização diante de demanda de data centers de 18% a.a. (BRF-CTX-COMPUTE) e gargalo de transmissão (CF-02, BRF-POS-INF) — e… (versão anterior) |
| Poder público operador | sem posição | 0/2 | - |
| Empresas / startups | a favor | 1/3 | a favor: Omissão (add): a matriz acusa lacunas em regional-inequality, participation e energy-environment. Para PMEs, o ponto mais concreto é a energia: a demanda de data centers cresce 18% a.a. (BRF-CTX-COMPUTE) e há gargalo de… (versão anterior) / a favor: Revisão de C0152-R2 após C0195-R3: aceito que um critério de localização para data centers, por si só, é boa prática genérica e não constitui vantagem distintiva. Reclassifico o achado como omissão (energy-environment, … |
| Pesquisa interdisciplinar | sem posição | 0/3 | - |
| Sociedade civil e direitos | sem posição | 0/3 | - |
| Trabalhadores / profissões | sem posição | 0/2 | - |
| Grupos diretamente afetados | sem posição | 0/2 | - |
| Infraestrutura / ambiente | sem posição | 0/2 | - |


Decisão: [ ] accept   [ ] modify   [ ] reject   [ ] defer

### P069 · modify · GM-18 (Modelos de linguagem em português)

**Infraestrutura de Benchmarks e Avaliação Abertos em GM-18**

Redação proposta para GM-18: Integrar ao desenvolvimento de modelos em língua portuguesa (GM-18) uma infraestrutura aberta de conjuntos de dados curados, testes de avaliação comparativa (benchmarks) e ferramentas de aferição de desempenho acessíveis a empresas nacionais e desenvolvedores locais, articulando os esforços aos recursos de GM-17 e GM-21 para mitigar gargalos estruturais de escala.

- Levantada por: business
- Sinais: contra: 3 · dividido: 1 · sem posição: 4 estrato(s); contestada
- Fontes: BRF-POS-BIZ, BRF-CTX-COMPUTE, PBIA-DOC, PBIA-HPC, GM-17, GM-18, GM-21 · traços de contexto: CF-03, CF-07, CF-12 · tensões: T2

| Estrato | Posição | Assentos | Argumento |
|---|---|---|---|
| Reguladores / fiscalização | contra | 1/3 | contra: Contesta-se C0125-R2 por apresentar como vantagem competitiva distintiva (Q3) uma pratica generica de fomento a modelos soberanos que apenas repete o escopo ja previsto em GM-17 e GM-18 (PBIA-DOC, PBIA-HPC), sem especif… (versão anterior) |
| Poder público operador | sem posição | 0/2 | - |
| Empresas / startups | dividido | 2/3 | a favor: Revisão frente às contestações (C0160-R3, C0163-R3, C0182-R3, C0189-R3, C0192-R3): acolhe-se a crítica de que a mera combinação de mercado amplo (CF-07) e língua continental (CF-03) constitui retórica industrial genéric… / propõe ajuste: Redação proposta para GM-18: Integrar ao desenvolvimento de modelos em língua portuguesa (GM-18) uma infraestrutura aberta de conjuntos de dados curados, testes de avaliação comparativa (benchmarks) e ferramentas de afe… |
| Pesquisa interdisciplinar | contra | 2/3 | contra: Contestação de Q3 genérico. O trecho visível deriva vantagem distintiva da escala do português (CF-03, asserção), do mercado interno (CF-07, asserção), de GM-18 e do supercomputador (GM-17), e chama os modelos de sobera… (versão anterior) / contra: Contesta-se a formulação de vantagem competitiva distintiva (Q3) em C0125-R2 por apoiar o desenvolvimento de modelos em português (GM-18) e o uso do supercomputador (GM-17) essencialmente na combinação entre escala de f… (versão anterior) |
| Sociedade civil e direitos | sem posição | 0/3 | - |
| Trabalhadores / profissões | sem posição | 0/2 | - |
| Grupos diretamente afetados | sem posição | 0/2 | - |
| Infraestrutura / ambiente | contra | 1/2 | contra: Contesto a tese de vantagem de C0125-R2. Ela combina o português em escala (CF-03) e o mercado doméstico (CF-07) com modelos 'soberanos' (GM-18) e o supercomputador (GM-17), mas não enfrenta o fato de que 85% da GPU usa… (versão anterior) |


Decisão: [ ] accept   [ ] modify   [ ] reject   [ ] defer

### P071 · modify · GM-18 (Modelos de linguagem em português)

**Computação de baixo carbono condicionada, com critério de acesso**

Revisão após C0193-R3: aceito que a matriz renovável (CF-02) isolada não é vantagem distintiva, pois é copiável por países com perfil semelhante, e que ela só vale se o gargalo de transmissão for resolvido e a demanda de data centers (18% a.a., BRF-CTX-COMPUTE) não consumir a folga. Rebaixo a tese a hipótese condicional: a parte potencialmente distintiva é a combinação de computação de baixo carbono com o português em escala (CF-03) e com a base científica pública (CF-09), sob alocação pública de computação (GM-17/GM-18) com critérios explícitos. Critérios propostos: reserva de cota para PMEs, startups e equipes científicas, com seleção competitiva e publicação de resultados. A computação só seria rotulada de baixo carbono mediante dados por local e horário de operação (eletricidade adicional, emissões, água, capacidade de transmissão). Não tenho estimativa de custo energético por usuário e não a inventarei. Mudaria minha posição se estudos de transmissão mostrarem que não há folga nos locais candidatos, ou se o custo da computação nacional ficar acima do da nuvem estrangeira sem ganho de qualidade em português.

- Levantada por: infrastructure
- Sinais: a favor: 1 · contra: 1 · sem posição: 6 estrato(s); contestada
- Fontes: BRF-POS-INF, BRF-CTX-COMPUTE, PBIA-HPC · traços de contexto: CF-02, CF-03, CF-09 · tensões: T2

| Estrato | Posição | Assentos | Argumento |
|---|---|---|---|
| Reguladores / fiscalização | sem posição | 0/3 | - |
| Poder público operador | sem posição | 0/2 | - |
| Empresas / startups | contra | 1/3 | contra: Contesto parcialmente C0145-R2: a oferta de computação de baixo carbono com matriz renovável (CF-02) só vira vantagem se o gargalo de transmissão for resolvido e a demanda de data centers, que cresce 18% a.a. (BRF-CTX-C… (versão anterior) |
| Pesquisa interdisciplinar | sem posição | 0/3 | - |
| Sociedade civil e direitos | sem posição | 0/3 | - |
| Trabalhadores / profissões | sem posição | 0/2 | - |
| Grupos diretamente afetados | sem posição | 0/2 | - |
| Infraestrutura / ambiente | a favor | 1/2 | a favor: Vantagem (Q3): combinar matriz renovável (CF-02) e português do Brasil em escala (CF-03) para uma oferta de computação de baixo carbono dedicada a modelos e avaliações em português (GM-18). Desenho: manter GM-18 e vincu… (versão anterior) / a favor: Revisão após C0193-R3: aceito que a matriz renovável (CF-02) isolada não é vantagem distintiva, pois é copiável por países com perfil semelhante, e que ela só vale se o gargalo de transmissão for resolvido e a demanda d… |


Decisão: [ ] accept   [ ] modify   [ ] reject   [ ] defer

### P074 · modify · GM-13 (Autoridade Nacional de Proteção de Dados (ANPD))

**ANPD: protocolo escalonado de auditoria assíncrona por logs agregados nos catálogos gov.br e SUS sob a LGPD**

Redação proposta para GM-13 (hipótese de desenho): 'Autoridade Nacional de Proteção de Dados (ANPD), operando sob seu mandato legal vigente na LGPD (GM-03, LGPD, CF-10) e em articulação mediante acordos técnicos com reguladores setoriais (GM-14), o Centro Nacional de Transparência Algorítmica da UFMG (GM-21, CF-09) e órgãos de controle externo (CF-13, EBIA-TCU), institui um protocolo de auditoria algorítmica escalonada e assíncrona para sistemas de IA de alto impacto integrados à infraestrutura pública digital (gov.br, CF-01) e à rede de saúde pública (SUS, CF-05). Sem realizar varredura em tempo real nem acessar dados pessoais brutos de transações ou prontuários — preservando a minimização de dados sensíveis da LGPD e respeitando o limite operacional de 140 servidores de fiscalização (CTX-05, IND-AI-INSPECTORS, BRF-CTX-GOVCAP) —, a exigibilidade opera como requisito de homologação nos catálogos do gov.br e do SUS: sistemas em produção exportam periodicamente logs agregados e anonimizados de taxas de erro, disparidade decisória, revisões solicitadas e tempo de resposta a contestações (BRF-POS-AFF, BRF-CTX-PUBSVC), aplicando-se regime simplificado de autodeclaração padronizada para PMEs e startups (BRF-POS-BIZ). A vantagem é distintiva por converter infraestruturas públicas de escala populacional (CF-01, CF-05) e a cultura de controle externo (CF-13) em multiplicador de fiscalização seletiva baseada em risco.' Quem é afetado: ANPD, reguladores setoriais, gestores do gov.br e SUS, fornecedores de IA (com proporcionalidade para PMEs) e cidadãos. Evidência que mudaria esta posição: parecer jurídico ou estudo técnico demonstrando inviabilidade de exportação de logs agregados nos catálogos gov.br e SUS ou incompatibilidade com a LGPD.

- Levantada por: regulators
- Sinais: contra: 3 · dividido: 1 · sem posição: 4 estrato(s); contestada; REVISÃO JURÍDICA
- Fontes: BRF-POS-REG, BRF-CTX-GOVCAP, BRF-CTX-PUBSVC, BRF-POS-PUBOP, BRF-POS-AFF, BRF-POS-BIZ, LGPD, PL2338, PL2338-SENADO, EBIA-TCU, CTX-01, CTX-05, IND-AI-INSPECTORS, IND-PUBLIC-AI-SYSTEMS, IND-PL2338-STATUS, GM-03, GM-05, GM-07, GM-13, GM-14, GM-20, GM-21 · traços de contexto: CF-01, CF-05, CF-09, CF-10, CF-13 · tensões: T4, T5, T6

| Estrato | Posição | Assentos | Argumento |
|---|---|---|---|
| Reguladores / fiscalização | dividido | 3/3 | a favor: Em resposta às contestações (C0161-R3, C0166-R3, C0168-R3, C0170-R3, C0172-R3, C0175-R3, C0180-R3 e C0194-R3), revisa-se a tese e sua classificação para hipótese, delimitando a base jurídica vigente, a proteção de dados… / propõe ajuste: Redação proposta para GM-13 (hipótese de desenho): 'Autoridade Nacional de Proteção de Dados (ANPD), operando sob seu mandato legal vigente na LGPD (GM-03, LGPD, CF-10) e em articulação mediante acordos técnicos com reg… |
| Poder público operador | contra | 2/2 | contra: Contesto como vantagem distintiva e como desenho operacional. Supervisão algorítmica contínua da ANPD (GM-13) acoplada a gov.br, Pix e SUS não cabe na premissa fictícia de 140 servidores e 18% dos órgãos com unidade de … (versão anterior) / contra: O achado Q3 propõe supervisão algorítmica contínua acoplada diretamente aos barramentos gov.br, Pix e SUS. Ele extrapola as fontes, mas não está classificado como hipótese. CF-01 e CF-05 são asserções de contexto, e nen… (versão anterior) |
| Empresas / startups | sem posição | 0/3 | - |
| Pesquisa interdisciplinar | contra | 1/3 | contra: Contestação: o título e o trecho visível alteram o mandato operacional da ANPD (GM-13) para supervisão algorítmica contínua acoplada a gov.br, Pix e SUS. BRF-POS-REG alerta déficit de pessoal e orçamento e pede fiscaliz… (versão anterior) |
| Sociedade civil e direitos | contra | 3/3 | contra: Contesto a tese de vantagem distintiva em supervisão algorítmica contínua da ANPD (GM-13) acoplada a gov.br, Pix e SUS. CF-01 e CF-05 são hipóteses de trabalho; usar a pilha digital existente para fiscalizar é prática g… (versão anterior) / contra: Fragilidade: a supervisão algorítmica contínua acoplada aos barramentos gov.br, Pix e SUS depende da ANPD, que tem mandato de IA apenas proposto (GM-05) e conta, no mundo simulado, com 140 fiscais de IA (IND-AI-INSPECTO… (versão anterior) |
| Trabalhadores / profissões | sem posição | 0/2 | - |
| Grupos diretamente afetados | sem posição | 0/2 | - |
| Infraestrutura / ambiente | sem posição | 0/2 | - |


Decisão: [ ] accept   [ ] modify   [ ] reject   [ ] defer

### P075 · modify · GM-18 (Modelos de linguagem em português)

**Programa Nacional de Corpora Soberanos em Camadas, Modelos Abertos e Benchmarks em Português Brasileiro**

Redação proposta para GM-18: 'Programa Nacional de Corpora Soberanos em Camadas, Modelos Abertos e Benchmarks em Português Brasileiro: Desenvolvimento de modelos, corpora curados e avaliações públicas na infraestrutura nacional (GM-17), estruturado em três camadas com regimes jurídicos distintos: (1) Camada de Ciência Aberta Linguística e Cultural, com dados, pesos abertos e benchmarks públicos reproduzíveis para o português brasileiro, suas variedades regionais e línguas indígenas (CF-03, CF-14), validados por instituições científicas públicas (CF-09, GM-21); (2) Camada de Saúde Pública Controlada, mediante pesquisa federada e ambientes seguros sobre dados do SUS (CF-05), estritamente vinculada ao regime de dados pessoais sensíveis da LGPD vigente (GM-03) e às salvaguardas de alto risco consideradas no PL 2338 (GM-07, PL2338-SENADO, CTX-01); (3) Camada de Bioeconomia e Biodiversidade Soberana (CF-04), condicionada a protocolos de soberania, consentimento prévio e repartição de benefícios com povos indígenas e comunidades tradicionais.' Mecanismo e afetados: mobiliza ativos intransferíveis do contexto brasileiro para reduzir a sub-representação linguística e a dependência externa sem violar direitos de titulares ou direitos coletivos, afetando pesquisadores, desenvolvedores nacionais, gestores do SUS e comunidades tradicionais. Evidência que mudaria a posição: prova empírica de que modelos estrangeiros fechados já atendem com paridade de custo e acurácia às variedades linguísticas e domínios locais ou inviabilidade técnica/jurídica da camada federada sob a LGPD.

- Levantada por: research
- Sinais: contra: 2 · dividido: 1 · sem posição: 5 estrato(s); contestada; dissenso registrado
- Fontes: BRF-POS-RES, PBIA-HPC, PBIA-DOC, LGPD, PL2338-SENADO, CTX-01, GM-03, GM-07, GM-17, GM-18, GM-21 · traços de contexto: CF-03, CF-04, CF-05, CF-09, CF-14 · tensões: T1, T2, T4

| Estrato | Posição | Assentos | Argumento |
|---|---|---|---|
| Reguladores / fiscalização | sem posição | 0/3 | - |
| Poder público operador | contra | 1/2 | contra: O achado propõe uma única infraestrutura de dados abertos, corpora e pesos abertos que reúne língua, saúde (CF-05) e biodiversidade (CF-04). Ele não distingue os regimes de cada tipo de dado. Dados de saúde são sensívei… (versão anterior) |
| Empresas / startups | sem posição | 0/3 | - |
| Pesquisa interdisciplinar | dividido | 3/3 | propõe ajuste: Redação proposta para GM-18: 'Programa Nacional de Corpora Soberanos em Camadas, Modelos Abertos e Benchmarks em Português Brasileiro: Desenvolvimento de modelos, corpora curados e avaliações públicas na infraestrutura … / a favor: Mantém-se, com registro de posição fundamentada frente à contestação C0244-R5, a proposta de modificação de GM-18 (C0205-R4, consolidada na emenda C0260-R5) para instituir uma arquitetura de ciência aberta e corpora sob… |
| Sociedade civil e direitos | sem posição | 0/3 | - |
| Trabalhadores / profissões | sem posição | 0/2 | - |
| Grupos diretamente afetados | sem posição | 0/2 | - |
| Infraestrutura / ambiente | contra | 1/2 | contra: Contesto parcialmente C0205-R4: a arquitetura em camadas para corpora e pesos abertos sobre GM-17 segue sem estimativa de capacidade, energia e custo de operação contínuos. Sem esses números, ela disputa a mesma computa… |


Decisão: [ ] accept   [ ] modify   [ ] reject   [ ] defer

### P076 · modify · GM-03 (Lei Geral de Proteção de Dados (Lei 13.709/2018))

**Protocolo único de contestação multicanal na IA pública**

Modificar GM-20 (hipótese). Redação proposta: 'Toda decisão automatizada ou apoiada por IA que negue ou reduza acesso a serviço ou benefício federal gera um número único de protocolo, vinculado à identidade gov.br quando houver. O protocolo pode ser aberto e acompanhado por canal digital, presencial ou telefônico, com explicação em linguagem leiga, pedido de revisão nos termos da LGPD (GM-03) e prazo rastreável. O protocolo fica disponível ao controle externo.' Transição escalonada: primeiro os sistemas que decidem benefícios sociais, depois os demais. No mundo fictício, 35 dos 37 sistemas não têm canal de contestação humana documentado (BRF-CTX-PUBSVC), e beneficiários relatam negativas sem explicação (BRF-POS-AFF). Por que seria distintivo: a escala de gov.br (CF-01, asserção), somada a um controle externo atuante (CF-13), permite que o mesmo protocolo seja rastreável de ponta a ponta. Um país sem identidade digital nacional difundida teria de construir essa base primeiro. A via multicanal responde ao CF-11. Riscos: custo de atendimento presencial no Norte e no Nordeste, e concentração de dados de contestação, sujeita à LGPD. Ressalva: o PL 2338 não está vigente (CTX-01), e a revisão necessariamente humana é proposta de desenho, não decorre da LGPD. Reconheço o ponto cego deste assento sobre a experiência de quem contesta; mudaria a posição se a avaliação com usuários mostrasse abandono maior no protocolo do que nos canais atuais.

- Levantada por: publicOperators
- Sinais: propõe ajuste: 1 · dividido: 1 · sem posição: 6 estrato(s); contestada; REVISÃO JURÍDICA
- Fontes: CF-01, CF-11, CF-13, GM-03, GM-13, LGPD, BRF-CTX-PUBSVC, BRF-POS-AFF, BRF-POS-PUBOP, CTX-01, IND-PUBLIC-AI-SYSTEMS · traços de contexto: CF-01, CF-13, CF-11 · tensões: T6

| Estrato | Posição | Assentos | Argumento |
|---|---|---|---|
| Reguladores / fiscalização | sem posição | 0/3 | - |
| Poder público operador | propõe ajuste | 1/2 | a favor: Vantagem (hipótese), revisada após C0177-R3 e C0186-R3, que procedem. Retiro a expressão 'canal único'. Uma calha só digital contradiz o CF-11 que eu mesmo citei e deixa sem via quem já relata negativas sem explicação (… / propõe ajuste: Modificar GM-20 (hipótese). Redação proposta: 'Toda decisão automatizada ou apoiada por IA que negue ou reduza acesso a serviço ou benefício federal gera um número único de protocolo, vinculado à identidade gov.br quand… |
| Empresas / startups | sem posição | 0/3 | - |
| Pesquisa interdisciplinar | sem posição | 0/3 | - |
| Sociedade civil e direitos | sem posição | 0/3 | - |
| Trabalhadores / profissões | sem posição | 0/2 | - |
| Grupos diretamente afetados | dividido | 2/2 | contra: Contesta-se a proposição do gov.br como 'canal único' de explicação e contestação humana. Em contextos de profunda desigualdade regional e baixa conectividade (CF-11), concentrar a contestabilidade exclusivamente em mei… (versão anterior) / a favor: Apoia-se a revisão apresentada em C0206-R4 ao substituir o conceito excludente de 'canal único' pela garantia expressa de contestação com acesso multicanal integrado à pilha pública. Essa abordagem protege de maneira ef… |
| Infraestrutura / ambiente | sem posição | 0/2 | - |

- Sob `new-government-priorities`: Sob o ramo new-government-priorities, a tese C0206-R4 preserva sua robustez. Independentemente de alterações na coordenação ministerial ou nas prioridades executivas da nova gestão em 2027, o protocolo unificado de contestação com acesso mu

Decisão: [ ] accept   [ ] modify   [ ] reject   [ ] defer

## Dissenso registrado

- C0205-R4: Mantém-se, com registro de posição fundamentada frente à contestação C0244-R5, a proposta de modificação de GM-18 (C0205-R4, consolidada na emenda C0260-R5) para instituir uma arquitetura de ciência aberta e corpora soberanos em três camadas sobre a infraestrutura nacional (GM-17). A objeção de C024
