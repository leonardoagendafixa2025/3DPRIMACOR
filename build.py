#!/usr/bin/env python3
"""Junta src/, assets/ e vendor/ em um único HTML. Uso: python3 build.py"""
import base64
from pathlib import Path

raiz = Path(__file__).parent
ler = lambda n: (raiz / "src" / n).read_text(encoding="utf-8")
vendor = lambda n: (raiz / "vendor" / n).read_text(encoding="utf-8")
b64png = lambda n: "data:image/png;base64," + base64.b64encode((raiz / "src" / "assets" / n).read_bytes()).decode()

app = ler("app.js").replace("/*IMPORT_UI*/", ler("importar-ui.js")).replace("/*IMPOSICAO_UI*/", ler("imposicao-ui.js")).replace("/*BIBLIOTECA_UI*/", ler("biblioteca-ui.js"))
body = ler("body.html").replace("/*LOGO_LIGHT*/", b64png("logo-light.png")).replace("/*LOGO_DARK*/", b64png("logo-dark.png"))
js = "\n".join([ler("models.js"), ler("viewer3d.js"), ler("leitores.js"), ler("paineis.js"), ler("imposicao.js"), app])
fontes = ('<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Barlow:wght@400;600'
          '&family=Barlow+Semi+Condensed:wght@400;600;700&display=swap">')
fav_b64 = b64png("favicon.png")
icones = (f'<link rel="icon" type="image/png" href="{fav_b64}">\n'
          '<link rel="shortcut icon" href="favicon.ico">\n'
          f'<link rel="apple-touch-icon" href="{fav_b64}">\n')
cabeca = f"<title>PRIMACOR GRÁFICA — CAD 3D de Embalagem</title>\n{icones}{fontes}\n<style>\n{ler('styles.css')}</style>\n"

def lib(nome, texto):
    return f'<script type="text/plain" id="lib-{nome}">{texto.replace("</script", "<" + chr(92) + "/script")}</script>\n'

wasm = base64.b64encode((raiz / "vendor" / "libredwg-web.wasm.gz").read_bytes()).decode()
dwg = lib("dwg", vendor("dwg.js")) + f'<script type="text/plain" id="wasm-dwg">{wasm}</script>\n'
# o arquivo local leva o leitor de PDF embutido; a página publicada usa o CDN
pdf = lib("pdf", vendor("pdf.min.js")) + lib("pdfworker", vendor("pdf.worker.min.js"))

corpo = lambda libs: f"{body}{libs}<script>\n{js}</script>\n"
dist = raiz / "dist"
dist.mkdir(exist_ok=True)
(dist / "artifact.html").write_text(
    '<meta name="claude:viewport-fit-sides" content="cover">\n' + cabeca + corpo(dwg), encoding="utf-8")
html_completo = (
    '<!doctype html>\n<html lang="pt-BR"><head><meta charset="utf-8">'
    '<meta name="viewport" content="width=device-width,initial-scale=1">\n'
    + cabeca + "</head><body>\n" + corpo(pdf + dwg) + "</body></html>\n"
)
(dist / "vinco.html").write_text(html_completo, encoding="utf-8")
(dist / "index.html").write_text(html_completo, encoding="utf-8")
(raiz / "vinco.html").write_text(html_completo, encoding="utf-8")
(raiz / "index.html").write_text(html_completo, encoding="utf-8")
print("dist/vinco.html, dist/index.html, vinco.html e index.html gerados com sucesso!")
