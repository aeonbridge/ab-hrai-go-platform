# HRAI-GO · Observatório (site estático)

HRAI-GO = **Human-centred Regulatory AI, Governance Observatory** (ver `docs/NOMENCLATURA.md`).

Site independente: participação ao vivo por QR code, telão com agregados, base de conhecimento e monitoramento.
Sem CDN de terceiros (bibliotecas, three.js r128 e fontes ficam em `vendor/` e `fonts/`; licenças em `vendor/LICENCAS.md`).

Visual: tema `camara` do design system v2 (`design-system/docs/07-camara.md`). `assets/tokens.css` é **gerado**:
`python3 design-system/scripts/export_css.py camara web/assets/tokens.css`. Dados do modelo brasileiro em
`assets/modelo.js` (os mesmos do protótipo 3D); conteúdo editável em `assets/conteudo.js`.

## Rotas
- `#participar`: fluxo de 5 passos no celular (anônimo).
- `#ao-vivo`: telão para projeção (QR code, contagem, agregados, simulação de reserva).
- `#conhecimento` (começa pelo modelo brasileiro: 22 componentes e cobertura das 28 áreas) e `#monitoramento`: acesso individual.
- `apresentacao/`: **storytelling em 24 cenas**, do conceito à iteração contínua. A cena 1 mostra o passo a passo do que foi feito, e as cenas 2 a 11 detalham um passo cada (dez passos, com exemplos reais de taxonomia, ontologia e papéis do conselho, e o passo do Polis). A câmara se monta camada por camada; na cena 19 a plateia entra pelo QR code de verdade, e a última cena abre o replay da execução real do conselho. Teclas: setas ou espaço avançam, S simula chegadas, F tela cheia. Link direto para uma cena: `#cena-19`.
- `ao-vivo/`: **telão 3D ao vivo**. Quem entra pelo QR code vira uma luz no anel externo da câmara; cada escolha viaja até a tensão ou lacuna escolhida. Abre em **camadas** (entrada com QR code, modelo, conselho, lacunas, tensões, tudo): setas ou espaço avançam e voltam. `?camada=tudo` abre completo, como faz a apresentação. Na camada Tudo, as teclas 1 a 4 mudam a câmera; S simula chegadas; G liga ou desliga o giro. Sem WebGL, cai no painel 2D.
  - **Dois modos.** No celular (ou com `?modo=participante`, ou num aparelho que já participou) a câmara abre em **modo participante**: avatar e apelido da pessoa no topo, a própria luz destacada, e um painel com **Mesa** (contribuições da sala, com Apoio, Contesto e Falta fonte), **Minhas escolhas** (tensão, posição no eixo T5, lacuna e contribuição, que podem ser mudadas a qualquer momento) e **Agora** (o que a sala está fazendo). Tudo o que a pessoa faz vira feixe na câmara e aviso com avatar no telão.
  - **Telão do apresentador:** abra com `?telao=1` (a apresentação já faz isso na última cena). Sem esse parâmetro, um notebook que já participou abre como participante.
  - **Avatares:** cada pessoa recebe um avatar em pixel derivado do seu identificador anônimo (porte de pixel-avatar-lib, Apache 2.0), igual em todos os aparelhos, sem gravar nada a mais.
- `plataforma/`: **landing de uso**, do ponto de vista de quem participa: demonstração interativa dos cinco passos do celular (nada é enviado), o que a sala vê no telão, a mesa, três jeitos de entrar, dúvidas e possibilidades. Aceita `?sala=` e leva essa sala aos links de entrada. O hero 3D usa three.js puro e para fora da tela.
- `inventario/`: **índice de tudo o que o projeto produziu**, em 8 seções: palestra e salas ao vivo, relatórios técnicos (pré-visualização e download do PDF e do LaTeX), perguntas norteadoras e conselho, ontologias (.ttl/.owl) e consultas, cenários e esquemas, documentação, corpus regulatório e código. Tem busca e filtro por tipo. A página é estática; os dados e as cópias para download são **gerados** por `python3 scripts/build_inventario.py` (o fluxo do Pages e o deploy da VPS rodam o script; nada gerado é versionado). O endereço da sala no notebook (túnel, que muda a cada execução) pode ser informado na própria página, por `?pc=https://…` ou pela variável do repositório `SALA_PC_URL`; a sala da VPS, por `SALA_VPS_URL`. Só são aceitos endereços `https` em `trycloudflare.com`, `aeonbridge.io` ou `aeonbridge.com` (ou `localhost`).
- `camara/`: tour 3D guiado do Shadow Council, com alternativa sem WebGL.
A sala vem do parâmetro `?sala=`; o QR code já inclui a sala.

## Sem Supabase: contêiner
`docker compose up -d --build` sobe o site, uma API e o Postgres num só contêiner, com o mesmo código do site (`vendor/hraigo-db.js` faz o papel do `supabase-js`). Ver `docker/README.md`, que também traz a avaliação Supabase × Postgres.

## Publicar
1. **Supabase**: criar projeto (região São Paulo, `sa-east-1`), rodar `supabase/migrations/20261117000000_respostas_demo.sql` no SQL Editor e ativar *Authentication > Sign In / Providers > Allow anonymous sign-ins*.
2. **Variáveis do repositório** (Settings > Secrets and variables > Actions > *Variables*): `SUPABASE_URL` e `SUPABASE_ANON_KEY` (a chave anon é pública por desenho; a segurança vem das políticas RLS).
3. **GitHub Pages**: Settings > Pages > Source: *GitHub Actions*. Se o ambiente `github-pages` só permitir a branch padrão, incluir `claude/awesome-planck-wvuayj` em Settings > Environments > github-pages, ou fazer merge na `main`.
4. O workflow `.github/workflows/pages.yml` gera `config.js` e publica a pasta `web/` a cada push.

Sem as variáveis, o site roda em modo local (ensaio entre abas do mesmo navegador).

## Ensaio local
`python3 -m http.server 8765 --directory web` e abrir `http://localhost:8765/#ao-vivo`.
