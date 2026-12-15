# syntax=docker/dockerfile:1
# HRAI-GO: a solução completa num só contêiner (site + API + Postgres), sem depender de nenhuma máquina local nem do Supabase.
#   docker build -t hraigo --build-arg BUILD_COMMIT=$(git rev-parse --short HEAD) .
#   docker run -d --name hraigo --init -p 8080:8080 -v hraigo-pg:/var/lib/postgresql/data -v hraigo-seg:/var/lib/hraigo hraigo

# ---- 1. inventário: gera web/inventario (cópias para download e miniaturas dos PDFs) a partir do repositório
FROM python:3.12-slim-bookworm AS inventario
RUN apt-get update && apt-get install -y --no-install-recommends poppler-utils && rm -rf /var/lib/apt/lists/*
WORKDIR /repo
COPY . .
ARG BUILD_COMMIT=""
ARG BUILD_BRANCH=""
ARG SALA_VPS_URL=""
ENV BUILD_COMMIT=$BUILD_COMMIT BUILD_BRANCH=$BUILD_BRANCH SALA_VPS_URL=$SALA_VPS_URL
RUN python3 scripts/build_inventario.py

# ---- 2. imagem final: Postgres 16 + Python + o servidor
FROM postgres:16-bookworm
RUN apt-get update && apt-get install -y --no-install-recommends python3 python3-venv ca-certificates \
    && rm -rf /var/lib/apt/lists/* \
    && useradd --system --no-create-home --shell /usr/sbin/nologin app
COPY docker/server/requirements.txt /tmp/requirements.txt
RUN python3 -m venv /opt/venv && /opt/venv/bin/pip install --no-cache-dir -r /tmp/requirements.txt
WORKDIR /app
COPY docker/server /app/docker/server
COPY docker/db /app/docker/db
COPY docker/entrypoint.sh /app/docker/entrypoint.sh
RUN chmod 0755 /app/docker/entrypoint.sh
COPY web /app/web
# sala real do conselho GOV-BR-001: replay da execução completa, estático (o mesmo que o Pages publica em /conselho/)
COPY docs/relatorios/perguntas-norteadoras/apresentacao-polis /app/web/conselho
COPY --from=inventario /repo/web/inventario /app/web/inventario
COPY docker/prepara_site.py /tmp/prepara_site.py
RUN /opt/venv/bin/python /tmp/prepara_site.py /app/web && rm /tmp/prepara_site.py
ENV HRAIGO_WEB=/app/web HRAIGO_PORT=8080 HRAIGO_SALA=cin-1712
EXPOSE 8080
VOLUME ["/var/lib/postgresql/data", "/var/lib/hraigo"]
HEALTHCHECK --interval=20s --timeout=4s --start-period=40s --retries=3 \
  CMD ["/opt/venv/bin/python", "-c", "import urllib.request,sys; sys.exit(0 if urllib.request.urlopen('http://127.0.0.1:8080/api/saude', timeout=3).status == 200 else 1)"]
STOPSIGNAL SIGTERM
ENTRYPOINT ["/app/docker/entrypoint.sh"]
