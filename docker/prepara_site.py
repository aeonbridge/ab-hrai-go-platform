#!/usr/bin/env python3
"""Prepara web/ para o contêiner: a landing vira a página inicial.

    web/index.html (observatório e app do participante)  ->  web/app.html
    web/plataforma/index.html (landing, com os caminhos reescritos para a raiz)  ->  web/index.html

O servidor (hraigo_server.py) entrega app.html em "/?sala=..." (o link do QR); "/" sem sala mostra a landing.
O GitHub Pages não passa por aqui e continua com o observatório na raiz e a landing em /plataforma/.
Uso: python3 docker/prepara_site.py <pasta web>
"""
import re
import sys
from pathlib import Path


def landing_na_raiz(html: str) -> str:
    html = html.replace('href="../"', 'href="app.html"').replace('href="../#', 'href="app.html#')
    return re.sub(r'(href|src)="\.\./', r'\1="', html)


def main(web: Path) -> None:
    index, landing = web / "index.html", web / "plataforma" / "index.html"
    if not landing.is_file():
        raise SystemExit("landing não encontrada em " + str(landing))
    if (web / "app.html").exists():
        raise SystemExit("web/app.html já existe: preparo já aplicado")
    index.rename(web / "app.html")
    index.write_text(landing_na_raiz(landing.read_text(encoding="utf-8")), encoding="utf-8")


if __name__ == "__main__":
    main(Path(sys.argv[1]))
