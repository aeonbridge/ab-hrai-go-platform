#!/bin/sh
# Deploy automático por polling: a VPS vê se a branch mudou no GitHub, constrói e só então troca o contêiner.
# Nenhum segredo sai da VPS e o GitHub não precisa de acesso a ela (o repositório é público).
#   - build falhou: o contêiner antigo continua servindo e a próxima rodada tenta de novo.
#   - congelar (por exemplo durante a palestra): touch /opt/hraigo/NO_DEPLOY   (liberar: rm)
# Instalação: docker/systemd/README no fim deste arquivo e em docker/README.md.
set -eu
DIR="${HRAIGO_DIR:-/opt/hraigo/repo}"
BRANCH="${HRAIGO_BRANCH:-main}"
ESTADO="${HRAIGO_ESTADO:-/opt/hraigo/deployed}"
log() { echo "$(date -u +%FT%TZ) $*"; }

exec 9>/var/lock/hraigo-deploy.lock
flock -n 9 || exit 0
[ -e /opt/hraigo/NO_DEPLOY ] && exit 0

cd "$DIR"
git fetch -q origin "$BRANCH"
NOVO="$(git rev-parse FETCH_HEAD)"
[ "$(cat "$ESTADO" 2>/dev/null || true)" = "$NOVO" ] && exit 0

log "novo commit $NOVO na $BRANCH: construindo"
git checkout -q -B "$BRANCH" FETCH_HEAD
sed -i "s/^BUILD_COMMIT=.*/BUILD_COMMIT=$(git rev-parse --short HEAD)/; s/^BUILD_BRANCH=.*/BUILD_BRANCH=$BRANCH/" .env
docker compose --profile tls build -q || { log "build falhou; o contêiner atual continua no ar"; exit 1; }
docker compose --profile tls up -d
for i in $(seq 1 40); do
  if curl -fsS http://127.0.0.1:8080/api/saude >/dev/null 2>&1; then
    echo "$NOVO" > "$ESTADO"; log "no ar: $NOVO"; docker image prune -f >/dev/null 2>&1 || true; exit 0
  fi
  sleep 3
done
log "contêiner não ficou saudável em 2 minutos: verifique docker logs hraigo"; exit 1
