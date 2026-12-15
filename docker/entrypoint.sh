#!/bin/sh
# Sobe o Postgres e o servidor dentro do mesmo contêiner. O banco só escuta no socket unix: nenhuma porta de banco fica exposta.
set -eu
PGDATA="${PGDATA:-/var/lib/postgresql/data}"
PGBIN="$(ls -d /usr/lib/postgresql/*/bin | head -n 1)"
SOCK=/var/run/postgresql
mkdir -p "$PGDATA" "$SOCK" /var/lib/hraigo
chown -R postgres:postgres "$PGDATA" "$SOCK"
chown app:app /var/lib/hraigo
chmod 700 "$PGDATA"

if [ ! -s "$PGDATA/PG_VERSION" ]; then
  echo "primeira partida: criando o banco"
  gosu postgres "$PGBIN/initdb" -D "$PGDATA" --auth-local=peer --auth-host=reject --encoding=UTF8 --locale=C.UTF-8 >/dev/null
fi
gosu postgres "$PGBIN/pg_ctl" -D "$PGDATA" -w -t 60 \
  -o "-c listen_addresses='' -c unix_socket_directories=$SOCK -c max_connections=60 -c shared_buffers=64MB" start >/dev/null

# papel e banco do aplicativo (idempotente); o esquema é reaplicado a cada partida
gosu postgres psql -h "$SOCK" -v ON_ERROR_STOP=1 -qtA -d postgres <<'SQL'
select 'create role app login' where not exists (select 1 from pg_roles where rolname = 'app')\gexec
select 'create database hraigo owner app' where not exists (select 1 from pg_database where datname = 'hraigo')\gexec
SQL
gosu app psql -h "$SOCK" -d hraigo -v ON_ERROR_STOP=1 -q -f /app/docker/db/schema.sql >/dev/null

parar() {
  echo "encerrando"
  [ -n "${APP_PID:-}" ] && kill -TERM "$APP_PID" 2>/dev/null || true
  gosu postgres "$PGBIN/pg_ctl" -D "$PGDATA" -m fast -w stop >/dev/null 2>&1 || true
  exit 0
}
trap parar TERM INT
gosu app /opt/venv/bin/python /app/docker/server/hraigo_server.py &
APP_PID=$!
wait "$APP_PID" || true
parar
