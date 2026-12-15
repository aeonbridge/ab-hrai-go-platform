#!/bin/sh
# Apaga todas as respostas de uma sala (LGPD: não guardar além do necessário).
# Uso: docker/limpar-sala.sh <sala> [nome-do-contêiner]
set -eu
sala="${1:?informe a sala, por exemplo cin-1712}"
cont="${2:-hraigo}"
case "$sala" in *[!a-z0-9-]*|"") echo "sala inválida" >&2; exit 2;; esac
docker exec "$cont" gosu app psql -h /var/run/postgresql -d hraigo -qtA -c "delete from respostas where sala = '$sala' returning 1" | wc -l | xargs echo "linhas apagadas:"
