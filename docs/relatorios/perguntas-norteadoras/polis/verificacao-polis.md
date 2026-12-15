# HRAI-GO — verificação das 3 perguntas norteadoras no Polis

> **Correção (14/12/2026):** a versão de 12/12 dizia 24 perguntas, 20 especulativas, e que a rodada de T1 tinha falhado. O total certo é 31 perguntas, 27 especulativas. O mapeamento abaixo foi feito antes de T1 aparecer e não cita as perguntas de T1.
12/12/2026. Contexto Polis "Governança de inteligência artificial no Brasil como estratégia de nação" (acesso: https://go.aeonbridge.io/regulation-ai-br) (v1, pronto às 15:28 UTC; 10 tensões, 13 atores, 105 fontes em 43 domínios, 0 localidades).

## Método
- Contexto criado no Polis a partir do enquadramento do relatório técnico (RT-VIS-03): governança de IA como estratégia de nação, não só princípios.
- Rodadas de perguntas por tensão, com peso na lente Especulativa ("E se?"), modo de contexto "Atual — B0 + entidades de B3" (o modo "Completo" estava indisponível no servidor: model_capacity_unknown).
- Rodadas: T2 Investimento vs governança (todas as lentes, Especulativa 7) — 11 perguntas; T3 Deveres vs escassez (Especulativa 7) — 6; T5 Dados do SUS (Especulativa 7) — 7; T1 Soberania computacional (Especulativa 7) — 7 (a tela mostrou "failed" até 15:46, mas a rodada terminou às 15:46:16Z).
- Total: 31 perguntas, 27 especulativas. 0 respondentes humanos.
- Texto bruto de cada pergunta: polis-perguntas-raw.md (mesma pasta).

## Mapeamento às perguntas norteadoras

### QN1 — Especificidades do Brasil (o que a resposta inicial não captura)
| Pergunta Polis | O que desafia na resposta inicial |
|---|---|
| Ativo real: infraestrutura ou supervisão / controle contratual e manutenção (T2-1, T5-1) | QN1 trata Nuvem Soberana (R$1 bi) como especificidade. O Polis pergunta se soberania é presença física ou capacidade de sair, substituir e auditar. A especificidade precisa ser reformulada como "dependência da pilha", não "investimento em nuvem". |
| Energia e território / Energia não basta (T5-6, T3-6) | QN1 usa 89,2% renováveis como vantagem. O Polis aponta concentração em SP, Campinas, RJ e pressão local (água, transmissão). Vantagem nacional ≠ benefício territorial. |
| Brasil exportador de computação soberana (T2-4) | Abre uma especificidade que a QN1 não lista: posição geoeconômica, não só uso doméstico. |
| SUS como laboratório público / RNDS federada (T5-5, T3-5, T2-3) | QN1 cita "dados do SUS" como ativo. O Polis questiona se fragmentação e qualidade tornam a representatividade ilusória; sugere federado e local em vez de centralizado. |

### QN2 — O que está sendo considerado e não deveria (ou não da forma atual)
| Pergunta Polis | Leitura |
|---|---|
| Conformidade por camadas / Avaliação compartilhada (T5-3, T3-3) | Reforça QN2 (art. 25 vs. déficit de 530 mil), mas troca "não deveria" por "não assim": avaliação escalonada, modelos padronizados, auditoria amostral. Alerta: sem proporcionalidade, pune quem a lei quer fortalecer; risco de oligopólio de avaliadores. |
| Governança antes da escala (T5-2, T3-2) | Reforça QN2 (arts. 34/49 vs. 0,45%). Propõe condição: expansão vinculada a marcos de fiscalização. Sem isso, conformidade vira "teatro regulatório". |
| SIA sem ANPD no centro / Coordenação com fricção (T2-2, T5-4, T3-4) | Questiona a premissa da QN1 de que a ANPD deve coordenar. Alternativa: rede de reguladores setoriais. Ponto de debate, não conclusão. |

### QN3 — O que não está sendo considerado e deveria
| Pergunta Polis | Leitura |
|---|---|
| Déficit de talentos como nova dependência externa (T2-5) | Novo: a falta de 530 mil profissionais empurra para consultorias estrangeiras. Dependência de pessoas, não só de chips. |
| Cade como autoridade central de facto (T2-6) | Novo: concentração de mercado pode tornar o Cade o regulador real de IA antes do SIA existir. |
| Exigência jurídica como motor de mercado de confiança (T2-7) | Novo: inversão do ônus da prova (CDC) pode criar mercado de auditoria e seguro, em vez de só custo. |
| SIA da dependência / governo inteiro (T5-7) | Reforça QN3 (sem financiamento estável do SIA) e amplia: o que falta é integração de lei, PBIA, compras públicas, formação e dados numa cadeia decisória. |
| Orçamento da ANPD (T2, lente Investigativa) | Dado novo: orçamento atualizado da ANPD em 2025 ≈ R$19,57 mi/ano (Portal da Transparência), contra R$103,25 mi previstos no PBIA para todo o período. Sustenta QN3 com número. |

## Correções sugeridas no relatório
- Renováveis: 89,2% é dado de 2023 (BEN 2024). O dado de 2024 é 88,2% (EPE, Anuário 2025). Atualizar para 88,2% (2024) ou citar o ano.
- Governança no PBIA: 103,25 / 23.030 = 0,448%. "0,45%" e "0,4%" são arredondamentos; padronizar em 0,45%.
- Incluir o orçamento anual da ANPD (≈ R$19,6 mi em 2025) ao lado do valor do PBIA.

## Limites desta verificação
- As perguntas são geradas por IA a partir do contexto. Nenhuma foi avaliada por pessoas (0 respondentes). São hipóteses para debate, não evidência.
- Modo "Completo" indisponível: as perguntas viram só o panorama (B0) e as entidades (B3), sem cadeia de valor, território, sinais e pessoas.
- 0 localidades no contexto (bloco B2 vazio).
- As perguntas fogem da tensão: em T5 (dados do SUS), só 1 de 7 trata de dados do SUS; as demais repetem temas de T3. O agente usa o panorama geral, não a tensão em foco.
- T3 devolveu 6 de 7 pedidas; uma veio com corpo vazio (a UI mostrou "Hipótese:" no lugar).
- O status "failed" aparece por minutos em rodadas que depois terminam (T1, T3 e T5): a tela inicial não é confiável. T1 terminou com 7 perguntas e repete quase os mesmos temas de T3 e T5; a novidade é compras públicas ("Comprador âncora ou dependente").
- Algumas citações do contexto vêm de fontes não oficiais (notícias, consultorias). Para o relatório, citar só a fonte primária.
