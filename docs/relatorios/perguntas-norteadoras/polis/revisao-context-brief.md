# Revisão do Context Brief do Polis

Revisão do *Context Brief* "Governança de inteligência artificial no Brasil como estratégia de nação — HRAI-GO" (HRAI-GO: Human-centred Regulatory AI, Governance Observatory), gerado pelo Polis (Sphinx, [AeonBridge Co.](https://aeonbridge.com/)). Autor do trabalho: Jefferson Wellington da Cunha. Revisão feita com apoio de IA em 15/12/2026; nenhuma conclusão abaixo foi conferida por especialista humano.

- **Documento revisado:** versão v1 de 12/12/2026, emitida em 15/12/2026, 39 páginas, contexto `ef690b4f-e432-491e-8fa7-21e34c440e5c`.
- **Contexto online:** https://go.aeonbridge.io/regulation-ai-br (o link curto redireciona para o contexto acima; o acesso depende de conta no Polis, que não verifiquei).
- **Cópia pública:** `context-brief-polis.pdf` (mesma pasta), com as páginas 1 a 35. Ficam de fora as páginas 36 a 39 (seção 07, Pessoas-Chave), por serem uma lista de pessoas físicas extraída de quadros societários (ver item 8). A cópia completa fica com o autor.
- **Para que serve no projeto:** é o contexto de onde saem as 31 perguntas do Polis (`polis-perguntas-raw.md`). É hipótese gerada por IA, sem respondentes humanos.

## O que o documento traz

| Bloco | Conteúdo |
|---|---|
| Capa | 10 tensões-chave, 13 atores e 12 fluxos, 17 entidades com saliência (a 1ª é a ANPD), 11 sinais (1 oportunidade, 2 ameaças, 8 ambíguos), 21 "pessoas-chave" em 7 organizações, localidades "não gerado nesta versão" |
| 01 Context Brief | prompt original, escopo, números, PESTEL, 20 prompts orientadores (5 de QN1, 5 de QN2, 10 de QN3), 105 fontes |
| 02 Tensões-chave | as 10 tensões, cada uma com texto e citações |
| 03 Cadeia de valor | 13 atores, 12 fluxos, dependências críticas |
| 04 Perfis de localidade | vazio ("0 município(s)") |
| 05 Saliência | 17 entidades e detalhe de cada uma |
| 06 Sinais | 11 sinais, matriz de exposição por ator, números do PBIA |
| 07 Pessoas-chave | quadro societário de 7 CNPJs |

## O que confere com o repositório

| Dado | Context Brief | Repositório | Situação |
|---|---|---|---|
| Investimento total do PBIA | R$ 23,03 bi (R$ 23 bi) | R$ 23,03 bi (`relatorio-QN.md`) | confere |
| Governança no PBIA | R$ 103,25 mi | R$ 103,25 mi | confere |
| Matriz renovável | 88,2% (2024) | `relatorio-QN.md`: 89,2% (2023) | diverge; já anotado em `verificacao-polis.md` |
| Nuvem Soberana | R$ 1 bi | R$ 1 bi | confere |
| Perguntas, tensões, fontes | 10 tensões, 105 fontes | `verificacao-polis.md`: 10 tensões, 13 atores, 105 fontes em 43 domínios | confere |
| Rodadas T1, T2, T3, T5 | tensões 01, 02, 03 e 05 do brief | `polis-perguntas-raw.md` | a numeração das rodadas é a das tensões do brief (ver "Complemento") |

## Problemas encontrados

Do mais importante ao menos importante.

1. **Circularidade.** O prompt original do contexto traz a resposta inicial da plataforma ("a verificar") com os números dela: 0,45% do PBIA, déficit de profissionais, dados do SUS, inversão do ônus da prova, falta de fonte de financiamento do SIA. As tensões e os prompts orientadores devolvem esses mesmos temas. Por isso, o Polis **tensiona** a resposta inicial, mas não a **verifica** de forma independente. Quando uma tensão repete um item da QN, isso não é confirmação.
2. **RNDS com dois números.** A seção 01 diz 6,4 bilhões de registros (dez/2026, fonte [5]). A seção 03 diz "mais de 4,7 bilhões" (fonte [5], que é outra, porque a lista de fontes reinicia a cada seção). Um dos dois está desatualizado ou é de outra medida. Para slide, use o número com data e fonte, ou nenhum.
3. **Duas potências que não se comparam.** A seção 03 cita 6,2 Pflop/s para o Sinapad. As seções 05 e 06 citam 7.200 petaflops para o supercomputador previsto em Macaíba. Provavelmente são métricas diferentes (precisão numérica distinta), mas o documento não diz. Não os coloque lado a lado.
4. **0,4% é arredondamento.** 103,25 / 23.030 = 0,448%. O repositório padronizou 0,45%. O brief usa 0,4% nas tensões e nos números, e o prompt original usa "cerca de 0,45%".
5. **Localidades inconsistentes.** A capa diz "não gerado nesta versão" e a seção 04 tem "0 município(s)". Mas a seção 01 lista quatro localidades-chave (Brasília, São Paulo, Campinas, Rio de Janeiro) com IPS e empresas da cadeia em branco. O mapa só mostra os contornos. Não há dado territorial do contexto.
6. **Fluxos todos "gargalo".** Os 12 fluxos da cadeia de valor levam o rótulo GARGALO, então o rótulo não distingue nada. Alguns não são fluxos de valor: "Senado Federal → ANPD" (tipo *power*) é um ato legislativo, e "Serpro → Dataprev" descreve uma exigência sobre a nuvem pública, não uma troca entre as duas.
7. **Cargos não verificados.** O brief diz que Luciana Santos é ministra do MCTI, Waldemar Ortunho Júnior diretor-presidente da ANPD e Miriam Wimmer diretora da ANPD. As fontes são de 2024 e 2025. Em dezembro de 2026, num ano eleitoral, isso precisa ser conferido antes de citar cargo num slide. Eduardo Gomes e Rodrigo Pacheco aparecem pelo papel que tiveram na relatoria e na autoria do projeto, o que não depende de cargo atual.
8. **"Pessoas-chave" não é o que o nome diz.** As 21 pessoas da seção 07 são o quadro societário e de administradores de duas estatais (Dataprev 14, Serpro 7), tirado do cadastro de CNPJ. Os outros cinco CNPJs (ANPD, LNCC, Ministério da Saúde, Senado, UFRN) têm 0 pessoas. Não são as quatro pessoas nomeadas na saliência. Por serem dados pessoais de pessoas físicas num repositório público, a cópia pública omite essa seção.
9. **Fontes de qualidade desigual.** Há notícias, consultorias e blogs ao lado de fontes primárias. O texto do PL aparece hospedado em site de imprensa. A fonte [71] tem, como título, um aviso de isenção da Consultoria Legislativa, e a [61] é um conjunto de dados do Hugging Face. A [101] e a [102] são a mesma página, e as [103] a [105] repetem uma única notícia. A fonte [1] tem o título "Te Brazilian Landscape". Para citar, vá à fonte primária.
10. **Numeração de citações.** As citações [n] reiniciam em cada seção. Em "[5]", só o contexto diz de qual lista.
11. **Texto do gerador.** "immediate" (em inglês) no horizonte dos sinais e "1 oportunidades" na capa.
12. **Texto do PL.** A análise se apoia no texto aprovado pelo Senado. As fontes incluem material da comissão especial da Câmara (por exemplo, o substitutivo e as contribuições da ANPD), mas o brief não diz o que mudou. Quem apresentar "o texto" deve dizer que é o do Senado.

## Complemento

### As 10 tensões do Polis e o projeto

A numeração das rodadas do Polis (T1, T2, T3, T5) é a das tensões do brief. É diferente da numeração das seis sementes do conselho (T1 a T6), que são outras tensões.

| # | Tensão do brief | Rodada de perguntas | Onde aparece na QN (resposta inicial) | Semente do conselho mais próxima (pelo título) |
|---|---|---|---|---|
| 01 | Soberania computacional × dependência da pilha tecnológica | T1, 7 perguntas | QN1 | T2 Soberania computacional × custo e energia |
| 02 | Investimento em capacidade × capacidade de governança | T2, 11 perguntas | QN1, QN3 | T1 Continuidade do plano × supervisão e avaliação |
| 03 | Deveres de conformidade × escassez de especialistas | T3, 6 perguntas | QN1, QN2 | T4 Direitos × custo de conformidade; T5 Auditoria × capacidade de fiscalizar |
| 04 | Coordenação nacional × fragmentação regulatória | não rodou | QN1 | T5 (em parte) |
| 05 | Valor público dos dados do SUS × direitos e qualidade | T5, 7 perguntas | QN1, QN3 | nenhuma |
| 06 | Vantagem renovável × efeitos territoriais e de rebote | não rodou | QN1 | T2 (em parte) |
| 07 | Responsabilidade civil × prevenção técnica | não rodou | QN1, QN2 | T6 Eficiência × contestação humana (em parte) |
| 08 | Eficiência de aglomeração × coesão territorial | não rodou | nenhuma | T3 Difusão da IA × emprego e desigualdade regional (em parte) |
| 09 | Aprendizado internacional × transplante institucional | não rodou | QN3 (arquitetura comparada) | nenhuma |
| 10 | Estratégia de nação × execução setorial desconectada | não rodou | QN3 | nenhuma |

Leitura, que é minha comparação de títulos e não foi testada pelo conselho:

- **Seis das dez tensões não geraram perguntas** (04, 06 a 10). As 31 perguntas cobrem só as tensões 01, 02, 03 e 05.
- **Os dados do SUS (05) não são semente do conselho**, embora sejam tensão do Polis, item da QN1 e da QN3. Se a plateia perguntar, é uma lacuna real da execução GOV-BR-001.
- **A tensão 08 não aparece na QN.** É a única que traz algo que a resposta inicial não tinha: a concentração de infraestrutura no Sudeste (São Paulo, Campinas, Rio de Janeiro). Hoje ela é só uma tensão, sem pergunta do Polis e sem item na QN3. Cabe ao autor decidir se vira item.
- **A tensão 09 já é o aviso de QN1:** o AI Act não pode ser a régua implícita. Aqui o Polis concorda com a regra do projeto, mas por dedução do prompt (item 1).

### Para citar na palestra

- Diga "o contexto foi gerado pelo Polis a partir do enquadramento do projeto, e a resposta inicial estava no prompt". É a ressalva que sustenta o resto.
- Use números do brief só com fonte primária e ano: R$ 103,25 mi de R$ 23,03 bi (PBIA); 88,2% de renováveis (EPE, 2024). Evite RNDS e petaflops (itens 2 e 3).
- Não cite cargos de pessoas sem conferir (item 7).

## O que não verifiquei

- Nenhuma das 105 fontes foi aberta. Conferi a coerência interna do documento e a comparação com os arquivos do repositório.
- Não verifiquei os números de energia, de talentos (530 mil, 797 mil) nem os da RNDS na origem.
- Não verifiquei os cargos atuais citados no item 7.
- O mapeamento das tensões às sementes do conselho compara só os títulos. Não li as proposições do conselho para cada uma.
- Não conferi a versão do AI Act nem os atos europeus citados nas fontes [90] e [92].
