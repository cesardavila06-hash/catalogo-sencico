#!/usr/bin/env python3
"""Genera catalogo-sencico-offline.html: un solo archivo con todo incrustado
(fuentes, three.js e imágenes) para abrirlo sin internet.
Uso: python3 tools/build_offline.py   (desde la raíz del repositorio)"""
import base64, re, pathlib
root = pathlib.Path(__file__).resolve().parent.parent
html = (root / 'index.html').read_text(encoding='utf-8')
MIME = {'.jpg': 'image/jpeg', '.png': 'image/png', '.woff2': 'font/woff2'}
def uri(rel):
    f = root / rel
    return f'data:{MIME[f.suffix]};base64,' + base64.b64encode(f.read_bytes()).decode()

# 1. fuentes incrustadas
css = (root / 'fonts/fonts.css').read_text()
css = re.sub(r'url\(([^)]+\.woff2)\)', lambda m: f'url({uri("fonts/" + m.group(1))})', css)
html = html.replace('<link rel="stylesheet" href="fonts/fonts.css">', f'<style>{css}</style>')
# 2. sin manifest ni enlaces a iconos externos; favicon incrustado
html = re.sub(r'<link rel="manifest"[^>]*>\n?', '', html)
html = re.sub(r'<link rel="apple-touch-icon"[^>]*>\n?', '', html)
html = html.replace('<link rel="icon" href="icons/icon-192.png">', f'<link rel="icon" href="{uri("icons/icon-192.png")}">')
# 3. imágenes (atributos src, url() en CSS y cadenas en JS)
html = re.sub(r'img/[\w\-]+\.(?:jpg|png)', lambda m: uri(m.group(0)), html)
# 4. three.js incrustado y arranque directo de la escena
three = (root / 'vendor/three-r128.min.js').read_text(encoding='utf-8').replace('</script', '<\\/script')
loader = re.search(r"const s=document\.createElement\('script'\);s\.src='vendor/three-r128\.min\.js';.*?document\.body\.appendChild\(s\);", html, re.S)
assert loader, 'no se encontró el cargador de three.js'
html = html.replace(loader.group(0), "try{start3d()}catch(e){console.error(e);no3d()}")
html = html.replace('<script>\n{\nconst EMP', f'<script>{three}</script>\n<script>\n{{\nconst EMP', 1)
# 5. marca de versión de archivo único
html = html.replace('<html lang="es">', '<html lang="es" data-single="1">', 1)
out = root / 'catalogo-sencico-offline.html'
out.write_text(html, encoding='utf-8')
print(out.name, round(out.stat().st_size / 1024 / 1024, 2), 'MB')
