# Contrato do contexto curado (SCSE, curadoria 0.2.0)

Módulo do **HRAI-GO: Human-centred Regulatory AI, Governance Observatory** que define o que o conselho envia a cada
assento numa rodada quando a curadoria está ligada: em vez do histórico inteiro de achados, um **estado estruturado**
produzido depois de cada rodada.

**Namespace:** `https://hrai-go.aeonbridge.io/ontology/scse/curadoria#` (prefixo `scc:`) · importa o módulo SCSE 1.2.0.

## O que o contrato mapeia

| Classe | O que é | Reusa do SCSE |
|---|---|---|
| `scc:CuratedContext` | o estado enviado aos assentos da rodada seguinte; 1 por rodada e execução, encadeado por `previousContext`, com `stateHash` e `ledgerHash` | `prov:Entity` |
| `scc:Curation` / `scc:CuratorAgent` | o ato de curar e o modelo que o fez (`provider`, `model`, `method` = `model` ou `deterministic`, tokens, `promptHash`, `fallbackReason`, `placedByEngine`) | `prov:Activity`, `prov:SoftwareAgent` |
| `scc:ArgumentCluster` | achados sobre a mesma substância, com uma lente só e um `gist` do curador | membros são `scse:ArgumentClaim` |
| `scc:OpenChallenge` | dissenso explícito: quem contestou o quê, com o trecho literal do autor | `scse:ArgumentClaim`, `scse:PerspectiveAgent` |
| `scse:MinorityOpinion` | opinião minoritária preservada | classe SCSE |
| `scc:EvidenceRequest` | pedido de evidência em aberto | — |

Fontes, traços de contexto, tensões e ramos continuam referidos **por ID** (`citesSource`, `citesContextFeature`,
`relatesToTension`, `underBranch`): o crítico confere cada achado contra o trecho original da fonte, nunca contra o
resumo.

## Quem preenche o quê (`scc:filledBy`)

- **Motor (código):** IDs, autor, estrato, status, apoios, contestações, dissenso, fontes, trechos literais, hashes.
- **Curador (modelo):** só o agrupamento (`hasCluster`, `hasMember`) e o `gist` de cada cluster (até 240 caracteres).

Essa fronteira limita o enquadramento de um único modelo: ele agrupa e descreve, mas não altera quem disse o quê, nem
apaga contestação ou opinião minoritária.

## Invariantes checadas a cada rodada (`scse.curation.validate`)

- **I1** todo achado público ativo aparece exatamente uma vez (como membro de cluster ou como contestação).
- **I2** toda contestação ativa aparece como `OpenChallenge`, igual ao registro.
- **I3** toda opinião minoritária é preservada.
- **I4** um cluster não mistura lentes.
- **I5** todo ID citado existe no snapshot congelado.
- **I6** os trechos são prefixos literais do texto do autor; os campos do motor são iguais aos do registro.
- **I7** `stateHash` é o SHA-256 do JSON canônico sem o próprio `stateHash`.

## Mudanças da 0.2.0 (lacunas achadas ao ligar o curador às rodadas)

- O `@id` de um cluster (`K01`, `K02`…) se mantém de uma rodada para a outra enquanto ele tiver membros: o assento
  acompanha o mesmo grupo ao longo do debate.
- Cada achado leva o próprio `topic` e `componentId`: um cluster feito pelo modelo pode juntar tópicos, e a 0.1.0
  perdia essa informação. Leva também o `title` dado pelo autor (`dcterms:title`).
- A `Curation` registra `promptHash` (SHA-256 do que o curador leu, para auditar o enquadramento de cada rodada),
  `fallbackReason` (por que o agrupamento do modelo não foi usado) e `placedByEngine` (quantos achados novos o
  curador deixou de fora, repetiu ou pôs na lente errada, e o motor agrupou em código).

## Como ligar numa execução

```bash
PYTHONPATH=src python3 -m scse run scenarios/governanca-brasil/GOV-BR-001.json --curator deterministic ...
```

- `--curator off` (padrão): comportamento anterior, histórico completo.
- `--curator deterministic`: o motor agrupa em código (mesma lente, tópico, componente e ramo); nenhuma chamada extra.
- `--curator model`: um modelo curador (perfil `curator` em `config/scse/models.toml`, tier `light`) agrupa só os
  achados novos de cada rodada e escreve os `gist`; `--curator-provider rotate` (padrão) alterna o provider a cada
  rodada, ou fixe um com `--curator-provider anthropic`. Resposta inválida cai no agrupamento em código.

A partir da R3 os assentos leem o contexto curado no lugar da ClaimMemory. Na R4 (revisão) e na R7 (opinião
minoritária) cada assento vê só os clusters com achados seus e as contestações a eles, porque as ações dessas rodadas
só tocam os próprios achados. Cada instância sai em `rep-XX/curated-context.jsonl`, o evento `context.curated` vai
ao registro com o `stateHash`, e o resumo (chamadas, tokens, custo do curador) vai a `run-manifest.json`. Uma
instância que viole o contrato não é enviada: a rodada usa o histórico completo e o registro ganha `context.invalid`.

## Arquivos

- `SCSE_Curated_Context.ttl`: a ontologia (OWL 2, Turtle).
- `schemas/scse/curated-context.context.jsonld`: mapeia cada chave JSON a um termo da ontologia.
- `schemas/scse/curated-context.schema.json`: forma das instâncias (JSON Schema 2020-12).
- `src/scse/curation.py`: instancia o contrato a partir do estado da rodada e valida.
- `src/scse/curator.py`: liga o contrato às rodadas (modos, chamada do curador, rotação, recuos).
- `tests/scse/test_curation.py`: ontologia ↔ contexto JSON-LD ↔ schema ↔ instâncias, e detecção de adulteração.
- `tests/scse/test_curator.py`: as rodadas com o curador, só com o provider simulado.
