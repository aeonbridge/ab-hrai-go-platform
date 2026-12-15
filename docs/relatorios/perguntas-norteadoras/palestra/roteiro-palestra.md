> Cópia em Markdown do roteiro da palestra de 17/12 (Claude Doc "HRAI-GO: governança de IA para o Brasil como nação (apresentação, 17/12)", versão de 12/12/2026). **Correção desta cópia (14/12/2026):** o Doc ainda diz 24 perguntas, 20 especulativas, e que a rodada de soberania computacional falhou; aqui estão os números certos, 31 e 27. O deck no Google Slides tem o mesmo erro; a lista do que mudar está em `slides-mudancas.md`. **Atualização do conselho (14/12/2026, tarde):** o slide 9 usa a execução completa do GOV-BR-001 (`../conselho-GOV-BR-001/README.md`), não o piloto nem o ensaio com 14 participantes.

# HRAI-GO: governança de IA para o Brasil como nação

Dec 12, 2026 · @Jefferson Cunha

## Premissas

Apresentação final da disciplina Ética em Inteligência Artificial (CIn-UFPE), 15 minutos, sobre a plataforma HRAI-GO e o que ela responde às três perguntas norteadoras do relatório técnico RT-VIS-03.

- **Público:** professor e turma da disciplina; supõe familiaridade com ética de IA, não com ontologias nem com o PL 2338/2023.
- **Formato:** 10 slides em 14 minutos; tempos indicados por slide. Os tempos são estimados: ninguém cronometrou a fala ainda.
- **Fonte dos números:** o relatório de resposta inicial do repositório (aprovado pelo autor, D-11, sujeito a mudança). Não reconferi PBIA, EPE ou o texto do Senado nas fontes primárias.
- **Polis:** (acesso: https://go.aeonbridge.io/regulation-ai-br) contexto criado em 12/12 com o escopo do HRAI-GO e o relatório QN como recurso; as perguntas especulativas vêm da lente "E se?". São geradas por modelo, não por pessoas.
- **Estrutura:** segue a proposta original da disciplina (o que fiz, ontologia base, perguntas BR x outras jurisdições, Shadow Council com decisão humana).

## Tese central e arco

**Tese em uma frase:** o Brasil não precisa de um "AI Act tropical"; precisa de uma governança de IA que caiba na sua capacidade instalada, e a proposta atual importa obrigações sem o pessoal e o orçamento para cumpri-las, enquanto deixa de fora o que é especificamente brasileiro.

Os três números que sustentam a tese, todos do relatório QN:

- **0,45%:** parcela do PBIA para governança (Eixo 5: R$ 103,25 mi de R$ 23,03 bi), contra o limiar de 5% aprovado pelo autor (D-09).
- **530 mil:** déficit estimado de profissionais de TIC entre 2021 e 2025, que torna a avaliação de impacto obrigatória (art. 25) difícil de cumprir.
- **0 artigos:** nenhum artigo dos arts. 45 a 49 do texto do Senado vincula orçamento ao SIA.

| Bloco | Pergunta que responde | Tempo |
| --- | --- | --- |
| 1. Problema | Por que não basta copiar princípios? | 1,5 min |
| 2. Método | Como comparar jurisdições sem usar o AI Act como régua? | 3 min |
| 3. Resultados | O que o grafo responde a QN1, QN2 e QN3? | 4 min |
| 4. E se? | O que a resposta inicial ainda não viu? | 1 min |
| 5. Conselho sintético | O que muda quando modelos se contestam, e onde começa a decisão humana? | 3 min |
| 6. Fechamento | O que muda para o Brasil e para a ética de IA? | 1,5 min |

## Roteiro slide a slide

**Antes de começar:** abra a sala ao vivo (`../apresentacao-polis/ao-vivo/README.md`) e deixe o QR code projetado enquanto a turma chega; entrar não pode gastar tempo de fala. Peça a alguém para moderar.

Dez slides em 14 minutos, com 1 minuto de folga. Se atrasar, corte o slide 4 para uma frase e deixe só duas perguntas no slide 8.

1. **Título (0:30).** Na tela: "HRAI-GO: governança de IA para o Brasil como nação", nome, disciplina.
   - Fala: "Vou mostrar uma plataforma que tenta responder uma pergunta simples: o que o Brasil tem de específico que um marco de IA deveria levar em conta?"
2. **Problema (1:00).** Na tela: QN1 em destaque, com "e não apenas princípios e valores afins" sublinhado.
   - Quase todo marco de IA começa por princípios: transparência, justiça, supervisão humana. Eles são necessários e quase idênticos entre países.
   - O risco é o Brasil aprovar a mesma lista sem perguntar se tem pessoal, orçamento e dados para cumpri-la.
   - Transição: "Para responder isso sem achismo, precisei de um método."
3. **O que fiz (1:30).** Na tela: modelos de governança agrupados por epistemologia; jurisdições do corpus (Brasil, UE, China, EUA, Reino Unido).
   - Levantei os modelos de governança de IA e agrupei pela forma como cada um produz conhecimento sobre risco.
   - Montei um corpus com o texto do Senado do PL 2338/2023, o PBIA e os instrumentos das outras jurisdições.
4. **Ontologia base (1:30).** Na tela: diagrama simples, instrumento → artigo → obrigação → capacidade exigida; as 3 QN ligadas às perguntas de competência.
   - A ontologia permite comparar sem tomar nenhum país como régua: cada valor comparado aponta a fonte, ou diz "não codificado".
   - Regra de leitura: todo item de QN2 e QN3 precisa citar a especificidade de QN1 em que se apoia.
5. **QN1, especificidades (1:20).** Na tela: as 8 especificidades em 3 grupos: exclusivas do Brasil (soberania computacional, LLM em português, responsabilidade via CDC), de contexto (matriz 88,2% (2024) renovável, déficit de TIC, SUS, orçamento de governança), de intensidade (SIA coordenando reguladores).
   - Diga logo: a maior parte das comparações aparece como "não codificado". É um limite do corpus, não uma conclusão.
6. **QN2, considerado e não deveria (1:20).** Na tela: dois cartões. Avaliação de impacto obrigatória (art. 25) × déficit de 530 mil profissionais. Fiscalização e acreditação (arts. 34 e 49) × 0,45% do PBIA.
   - O ponto ético: uma obrigação que não pode ser fiscalizada vira papel, e o custo recai sobre quem não consegue contratar consultoria.
7. **QN3, não considerado e deveria (1:20).** Na tela: SIA sem fonte estável de financiamento; treino de modelos com dados do SUS sem regra específica.
   - O SUS é ao mesmo tempo o maior ativo de dados de saúde do país e a maior exposição de dados sensíveis em uso estatal.
   - Transição: "Até aqui é o que o grafo responde. Agora, o que ele ainda não perguntou."
8. **E se? (1:00).** Na tela: 31 perguntas, 27 especulativas, 0 respondentes; 2 perguntas especulativas do Polis, escolhidas na seção de verificação abaixo, cada uma ligada à QN que tensiona.
   - Explique a lente: perguntas "e se?" geradas para alta divergência, não respostas.
   - Feche com a pergunta que mais incomoda a resposta inicial.
9. **Conselho sintético e decisão humana (3:00, com 40 segundos de voto).** Na tela: a sala 3D de `../apresentacao-polis/` (seção "Vinte assentos em oito estratos"), depois três números: 39 contestações, 12 teses revistas, 108 de 152 afirmações além das fontes.
   - Deixe a sala rodar uns 15 segundos: "Vinte assentos sintéticos, quatro provedores, sete rodadas. Entre as rodadas, o motor recolhe as respostas e manda o contexto da próxima."
   - **O que a contestação mudou:** um assento propôs o gov.br como canal único de contestação. Outros lembraram quem não tem acesso digital. Ele refez: o gov.br vira o protocolo, não a porta. Foram 12 teses revistas depois de contestadas.
   - **A frase do slide:** "O grafo me deu 8 especificidades; o conselho deu mais peso a outras três, que agora preciso verificar." São controle externo e cultura de contestação, gov.br e Pix, e desigualdade regional. O conselho escolheu entre 14 traços que eu pus no cenário; não descobriu estes três.
   - **Sala ao vivo:** "Agora é com vocês: peguem o celular e digam se estas três se sustentam, se vocês contestam ou se falta fonte." Espere uns 30 segundos no slide "Estas três devem orientar o modelo brasileiro?" e leia só o que chamar atenção. Se a sala falhar, siga sem ela.
   - **O que mexe na nossa resposta:** dois assentos aceitaram que a matriz renovável, sozinha, não é vantagem brasileira, porque outros países podem replicar. Isso questiona um item da QN1 que eu aprovei.
   - **A proposta mais apoiada:** contestação presencial, por telefone e em linguagem simples onde o acesso digital é desigual (6 de 20 assentos, de 3 provedores).
   - **O freio:** outro modelo auditou as afirmações e achou que 108 de 152, sete em cada dez, vão além das fontes. "Por isso o conselho propõe e eu decido, e a decisão fica registrada."
   - Diga que os assentos e os números do mundo são fictícios, que houve uma réplica só e que o ensaio com pessoas reais está pendente.
10. **Limites e fechamento (1:30).** Na tela: três limites ("não codificado", corpus desigual, simulação ≠ consulta) e a tese em uma frase.
    - Frase final: "Governança ética de IA não é só escolher bons princípios. É garantir que exista quem os cumpra."

## Verificação no Polis

**Método.** Criei no Polis o contexto "Governança de inteligência artificial no Brasil como estratégia de nação" a partir do enquadramento do relatório técnico (10 tensões, 13 atores, 105 fontes). Rodei perguntas em quatro tensões, com peso na lente Especulativa ("E se?"): Investimento vs governança (11 perguntas, todas as lentes), Deveres vs escassez (6), Dados do SUS (7) e Soberania computacional (7). Resultado: 31 perguntas, 27 especulativas, nenhuma ainda avaliada por pessoas.

### O que voltou, por pergunta norteadora

**QN1, especificidades do Brasil.** O Polis não nega as especificidades da resposta inicial, mas muda o recorte de três delas:

- **Ativo real:** soberania não é ter a nuvem no país, é conseguir sair, substituir e auditar a pilha sem colapso. A Nuvem Soberana deixa de ser a especificidade; a dependência da pilha passa a ser.
- **Energia e território:** a matriz renovável atrai data centers, mas concentrados em SP, Campinas e RJ, com pressão local sobre água e transmissão. Vantagem nacional não garante benefício territorial.
- **Dados do SUS:** a RNDS (6,4 bi de registros) é ativo público, mas fragmentação e qualidade podem tornar a representatividade ilusória. O caminho sugerido é federado e local, não treino centralizado.
- Nova: o Brasil como **exportador de computação soberana**, uma posição geoeconômica que a QN1 não lista.

**QN2, o que está sendo considerado e não deveria.** As perguntas reforçam os dois itens da resposta inicial, mas trocam "não deveria" por "não assim":

- **Avaliação de impacto (art. 25):** escalonar por porte, finalidade e risco, com modelos padronizados e auditoria amostral. Sem proporcionalidade, a regra pune os atores brasileiros que deveria fortalecer, e há risco de oligopólio de avaliadores.
- **Governança antes da escala (arts. 34/49):** vincular a expansão a marcos verificáveis de fiscalização. Sem isso, conformidade vira teatro regulatório.
- **ANPD no centro do SIA:** o Polis questiona a premissa e propõe uma rede de reguladores setoriais. Fica como ponto de debate.

**QN3, o que não está sendo considerado e deveria.** Aqui estão as contribuições mais novas:

- **Talentos como dependência externa:** o déficit de 530 mil profissionais empurra para consultorias estrangeiras. Dependência de pessoas, não só de chips.
- **Cade como regulador de facto:** a concentração de mercado pode tornar o Cade a autoridade real de IA antes de o SIA funcionar.
- **Responsabilidade civil como mercado:** a inversão do ônus da prova pode gerar mercado de auditoria e seguro, não só custo.
- **Integração de governo inteiro:** falta articular lei, PBIA, compras públicas, formação e dados numa cadeia de decisão.
- **Orçamento da ANPD:** cerca de R$ 19,6 milhões por ano em 2025, contra R$ 103,25 milhões previstos no PBIA para todo o plano. É o número que sustenta a QN3.

### Para o slide 8 ("E se?")

1. E se o ativo real da soberania for o controle contratual e a manutenção, não a nuvem no país?
2. E se o déficit de talentos virar a nova dependência externa?
3. E se o Cade se tornar o regulador de IA de facto?
4. E se a energia renovável não bastar para gerar benefício no território?

### Correções para o relatório

- **Renováveis:** 89,2% é o dado de 2023. O de 2024 é 88,2% (EPE, Anuário 2025). Atualizar ou citar o ano.
- **Governança no PBIA:** 103,25 sobre 23.030 dá 0,448%. Padronizar em 0,45%.
- **ANPD:** incluir o orçamento anual ao lado do valor do PBIA.

### Limites (para dizer em sala)

- As perguntas são geradas por IA e ninguém respondeu ainda. São hipóteses para debate, não evidência.
- O modo de contexto completo estava indisponível no servidor, então as perguntas viram só o panorama e as entidades, sem território, sinais e pessoas. O contexto também saiu sem localidades.
- As perguntas fogem da tensão em foco: na tensão dos dados do SUS, só 1 de 7 tratava de dados do SUS. O agente usa o panorama geral.
- Uma rodada devolveu 6 de 7 perguntas, uma delas sem texto. A rodada de soberania computacional apareceu como falha por vários minutos e depois terminou com 7.
- Parte das fontes do contexto não é oficial. No relatório, citar só a fonte primária.

Esses limites são, eles mesmos, material para a fala: mostram onde a ferramenta ajuda (ampliar o espaço de perguntas) e onde não substitui a análise humana.

## Enquadramento crítico

Numa disciplina de ética, professor e turma vai atacar o método antes dos resultados. Diga os limites antes que perguntem; isso vira força, não fraqueza.

- **"Não codificado" não é "não tem".** Quase todas as comparações de QN1 com China, EUA, Reino Unido e UE dizem "não codificado". A especificidade brasileira é, por enquanto, uma ausência de comparação, não uma diferença demonstrada. Diga isso com essas palavras.
- **O corpus é desigual.** Para China há só as medidas de IA generativa e fontes secundárias; os textos chineses faltantes estão em aberto (D-12). Planos de investimento dos EUA, Reino Unido e UE não estão no corpus.
- **A régua implícita volta pela porta dos fundos.** A regra de leitura proíbe usar o AI Act como régua, mas QN2.1 compara o art. 25 com o art. 27 do AI Act. Defenda: a comparação mostra uma importação, não um padrão a seguir.
- **O limiar de 5% é decisão do autor.** O 0,45% só parece pequeno contra um limiar escolhido por você (D-09). Tenha a justificativa pronta ou apresente como hipótese.
- **Conselho simulado não é consulta pública.** Rodou com 20 assentos gerados por modelos; o ensaio com pessoas reais e o DecisionRecord humano (V-20 a V-22) estão pendentes.
- **Perguntas geradas por modelo herdam o viés do modelo.** O Polis amplia o espaço de perguntas, mas os arquétipos e a lente especulativa refletem o modelo que os gera. Elas servem para levantar hipóteses, não para validá-las.
- **QN3 está limitada.** A cobertura (PC4) depende do escopo de cobertura ainda não aprovado (D-10, P-03); os dois itens de QN3 são leitura do autor sobre o grafo, não detecção automática.

- **Modelos que se contestam também cedem fácil.** 12 de 12 teses contestadas na R3 foram revistas. Pode ser deliberação, pode ser complacência; com uma réplica não dá para separar.
- **O crítico é modelo.** Ele acha que 71% das afirmações extrapolam as fontes, mas ninguém conferiu esses veredictos à mão.

**Perguntas prováveis da turma, com resposta curta:**

1. "Por que não usar o AI Act como referência, se é o marco mais completo?" Porque completude não é aderência; a pergunta é o que cabe na capacidade brasileira.
2. "Quem decide o que entra na resposta?" O autor, com registro de decisão (D-11); a plataforma propõe, a pessoa decide, e a decisão fica rastreável.
3. "Isso não é só uma opinião com grafo em volta?" Cada item de QN2 e QN3 cita a especificidade e o artigo em que se apoia; dá para discordar de um item apontando a aresta do grafo.
4. "Quanto custa rodar esse conselho?" A execução completa custou US$ 11,89 no OpenRouter, para 129 chamadas. Resumir o contexto entre rodadas encolheu o que cada assento lê em cerca de 40%, mas o total ficou acima dos US$ 9,4 previstos, porque 44% da conta é o que os modelos escrevem e raciocinam.
5. "As três do conselho entram na QN1?" Ainda não. Falta fonte real, comparação com as outras jurisdições e decisão registrada. Dois dos três traços se apoiam em dados do mundo fictício do cenário.
6. "Se rodar de novo, dá a mesma coisa?" Não sei. Frente ao piloto incompleto, 20 das 28 propostas reapareceram, com os mesmos modelos. Falta replicar.
