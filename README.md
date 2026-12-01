# Catálogo interactivo SENCICO · Sector agua potable y saneamiento

Versión web interactiva (3D) del catálogo de carreras profesionales técnicas de SENCICO con enfoque dual:

- **Redes de Agua Potable y Aguas Residuales**: 3 años, semipresencial, 3 360 horas, 136 créditos.
- **Producción de Agua Potable y Tratamiento de Aguas Residuales**: 3 años, semipresencial, 3 184 horas, 129 créditos.

Inicio: marzo 2027.

## Qué incluye
- Maqueta 3D (Three.js) del ciclo urbano del agua, con puntos interactivos que llevan a cada carrera.
- Ficha por carrera: módulos en tarjetas giratorias, malla curricular en carrusel 3D, formación dual, inversión y empleabilidad.
- Diseño responsive (laptop y celular), modo claro/oscuro, movimiento reducido respetado.

## Publicación
Sitio estático, sin compilación. Se publica con **GitHub Pages** (Settings → Pages → Deploy from a branch → `main` / root).

Enlaces directos a cada carrera: `#redes` y `#produccion`.

## Uso sin conexión
Hay dos formas, y ninguna necesita internet después:

1. **App instalable (PWA).** Al abrir el sitio por primera vez, un *service worker* (`sw.js`) guarda todos los archivos. Desde ahí funciona sin conexión y puede instalarse con el botón «Instalar app» (Chrome/Edge/Android) o con Compartir → «Agregar a inicio» (iPhone).
2. **Archivo único** `catalogo-sencico-offline.html` (≈2,3 MB). Lleva todo incrustado: fuentes, three.js e imágenes. Se abre con doble clic, se copia a una USB o se envía por WhatsApp o correo.

### Al cambiar el contenido
1. Edita `index.html` (o las imágenes en `img/`).
2. Regenera el archivo único: `python3 tools/build_offline.py`
3. Sube la versión de caché en `sw.js` (`sencico-v1` → `sencico-v2`) para que los dispositivos instalados reciban la actualización.

## Estructura
```
index.html                     página completa (HTML + CSS + JS)
catalogo-sencico-offline.html  versión de un solo archivo (generada)
sw.js, manifest.webmanifest    app instalable y caché sin conexión
img/                           fotografías y logos extraídos del catálogo PDF
fonts/, vendor/                Montserrat y three.js r128 locales (sin CDN)
icons/                         iconos de la app
tools/build_offline.py         genera el archivo único
```

Contenido basado en el catálogo oficial de SENCICO. Información oficial: https://escuela.sencico.gob.pe/
