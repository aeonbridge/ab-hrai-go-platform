# HRAI-GO em contêiner: site, API e Postgres num só lugar

Um contêiner roda o site (`web/`, com o inventário já gerado), uma API pequena e o **Postgres 16**. Substitui o Supabase
para a participação ao vivo e não depende do notebook de ninguém.

```sh
docker compose up -d --build        # http://localhost:8080  (a sala padrão é cin-1712)
python3 docker/smoke.py             # teste ponta a ponta contra o contêiner no ar
docker/limpar-sala.sh cin-1712      # apaga as respostas da sala depois da sessão (LGPD)
```

## Como funciona

O site foi escrito para o `supabase-js` e usa só três coisas: sessão anônima, ler e gravar a tabela `respostas`, e o canal de
tempo real. Aqui cada uma tem um substituto, e **`app.js` e `sala-leitura.js` não mudaram**:

| O site pede | No Supabase | No contêiner |
|---|---|---|
| Sessão anônima | GoTrue (`signInAnonymously`) | `POST /api/auth/anon` devolve `{pid, token}`; o token é `pid.HMAC(segredo, pid)` |
| Ler e gravar `respostas` | PostgREST + RLS | `GET/POST /api/respostas`; o servidor tira o `pid` do token, nunca do corpo, e o Postgres repete as regras de formato |
| Tempo real | Realtime (`postgres_changes`) | `GET /api/stream` (Server-Sent Events) alimentado por `LISTEN/NOTIFY` |

O navegador recebe `web/vendor/hraigo-db.js` no lugar de `vendor/supabase.js` (só no contêiner; no GitHub Pages continua o
`supabase-js`). O servidor também gera `/config.js` e `/evento.js`. O esquema (`docker/db/schema.sql`) reúne as quatro
migrações de `supabase/migrations/` sem `auth.uid()`, RLS nem publicação de realtime.

O Postgres escuta **só no socket unix** do contêiner: nenhuma porta de banco fica exposta. O servidor roda como usuário `app`,
sem privilégio de superusuário. Só a porta 8080 escuta.

## Variáveis

| Variável | Padrão | Para quê |
|---|---|---|
| `HRAIGO_SALA` | `cin-1712` | sala a que o site leva quem chega sem `?sala=` |
| `HRAIGO_PUBLIC_URL` | vazio | endereço público (`https://sala.exemplo.org`); entra no QR code e no inventário |
| `HRAIGO_SECRET` | gerado no volume | assina os tokens; defina para manter as sessões se recriar o volume |
| `HRAIGO_TRUST_PROXY` | vazio | `1` se houver proxy na frente (usa `CF-Connecting-IP` / `X-Forwarded-For` nos limites por IP) |
| `HRAIGO_LIM_TOKENS_IP_MIN` | 300 | sessões novas por IP por minuto (uma sala inteira divide o Wi-Fi) |
| `HRAIGO_LIM_ESCRITAS_PID_MIN` | 90 | gravações por pessoa por minuto |
| `HRAIGO_MAX_PESSOAS_SALA` | 1500 | pessoas por sala |
| `HRAIGO_BIND` / `HRAIGO_PORTA` | `127.0.0.1` / `8080` | só no compose: onde publicar a porta |

Dados em dois volumes: `hraigo-pg` (banco) e `hraigo-seg` (segredo dos tokens). **Não há TLS no contêiner**: ponha na frente um
proxy (Caddy, nginx) ou um túnel (Cloudflare Tunnel): sem HTTPS o celular marca a página como insegura e o token de sessão viaja em claro.
Para publicar na internet, use `HRAIGO_BIND=0.0.0.0` **só atrás desse proxy**.

Backup: `docker exec hraigo gosu postgres pg_dump -h /var/run/postgresql hraigo > hraigo.sql`.
A imagem é construída para a arquitetura da máquina que a constrói: numa VPS amd64, construa lá (`docker compose up -d --build`).

## Avaliação: Postgres no contêiner ou continuar no Supabase?

O que já não depende do notebook: o site no GitHub Pages e o Supabase na nuvem. Só a sala do notebook
(`scripts/ao_vivo/servidor.py` com túnel) depende da máquina local, e ela continua como está. Esta imagem é uma segunda via
para a **mesma** participação, que também não depende de ninguém além do host onde roda.

| Critério | Supabase (como está) | Postgres no contêiner |
|---|---|---|
| Esforço até a palestra | zero; já configurado | pronto e testado localmente; falta rodar na VPS e ensaiar com celulares |
| Operação | gerenciada | sua: host, backup, TLS, atualizações; um host só é ponto único de falha |
| Sessões anônimas por IP | o Supabase limita por IP (valor a conferir no painel do projeto) | `HRAIGO_LIM_TOKENS_IP_MIN`, padrão 300/min |
| Dados | região `sa-east-1` (São Paulo) | no seu host; apagar com `limpar-sala.sh` |
| Tempo real | Realtime (WebSocket) | SSE por `LISTEN/NOTIFY`; o cliente relê a sala ao reconectar |
| Código próprio a manter | nenhum | ~400 linhas de servidor (token, limites, validação, tempo real) e ~80 do shim do navegador |
| Segurança | RLS mantida por terceiros | a regra "só escreve a própria linha" mora no servidor; vale revisar antes de abrir ao público |
| Escala testada | não medi | 150 pessoas e 40 ouvintes ao mesmo tempo, abaixo |

**Recomendação.** O contêiner é viável e funciona com o site sem alterá-lo, então a migração é tecnicamente segura. Para a
palestra de 17/12, escolha **uma** das duas vias depois de ensaiar com celulares reais, porque o QR code aponta para uma só:
use o contêiner como via principal se a VPS e o proxy estiverem de pé até quarta; senão, siga com o Supabase, que já está no ar.
Depois da palestra, o contêiner passa a ser a via padrão: o dado fica seu, sem limite de plano e sem projeto que pausa por inatividade
(confira se é o caso do seu plano).

## O que foi medido e o que não foi

Medido no Docker deste computador (arm64, 150 pessoas × 5 respostas, 40 navegadores ouvindo, tudo na mesma máquina que o gerador
de carga, que é de Python e compete pelo processador):

- 750 gravações sem erro; 100% dos 30 000 eventos de tempo real chegaram.
- Sem ouvintes: ~300 gravações/s, mediana 390 ms com as 150 pessoas chegando juntas.
- Com 40 ouvintes: ~105 gravações/s e mediana ~1,3 s. O servidor chegou a ~180% de CPU repartindo 30 000 eventos; o gerador de
  carga também consome CPU, então esses atrasos exageram o que uma plateia real sentiria (as pessoas respondem em minutos, não numa rajada).
- O banco e as sessões sobrevivem a `docker restart`.

**Não verificado:** VPS real, HTTPS e proxy, Safari/Firefox e celulares reais contra este backend, mais de 150 pessoas, ataques
(o limite por IP e a assinatura do token foram testados, não uma revisão de segurança), arquitetura amd64.
A sala do notebook (`servidor.py`) não está nesta imagem.

## Deploy automático

A VPS acompanha a `main`: um timer do systemd roda `docker/deploy-auto.sh` a cada 2 minutos. Se a `main` mudou, ele constrói a
imagem e só então troca o contêiner; se o build falhar, o contêiner antigo continua no ar. Nada de segredo sai da VPS (o GitHub
não acessa a máquina). Durante a troca o site fica fora do ar por alguns segundos e o telão reconecta sozinho.

```sh
# instalação (uma vez, como root na VPS, com o repositório em /opt/hraigo/repo e o .env já criado)
cp docker/systemd/hraigo-deploy.* /etc/systemd/system/ && systemctl daemon-reload && systemctl enable --now hraigo-deploy.timer
journalctl -u hraigo-deploy -n 20          # histórico
touch /opt/hraigo/NO_DEPLOY                # congelar (palestra); rm para liberar
```
Um push na `main` entra em produção sem revisão: congele antes de uma apresentação.
