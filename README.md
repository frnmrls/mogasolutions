# MOGA Solutions

Web de MOGA Solutions. HTML, CSS y JavaScript sin dependencias.

## La web completa: `web/`

56 páginas: 26 servicios, 11 zonas, 7 guías, precios, preguntas, contacto y textos legales. `web/` se genera, así que los cambios se hacen en `sitio/`:

```sh
python3 sitio/generar.py      # escribe web/
# solo si cambian títulos o pantallas (necesita Playwright); después, generar otra vez:
python3 sitio/generar.py --vista /tmp/vista && node sitio/imagenes.js /tmp/vista
```

- `sitio/tarifa.txt`: **todos los precios**. Se cambia ahí y se genera de nuevo: la página de precios, los servicios, la portada, los packs, las preguntas y los datos para Google los leen de ese fichero. `sitio/estatico/js/tarifa.js` busca, suma y pasa lo elegido al formulario.
- `sitio/config.py`: dominio, correo, WhatsApp, teléfono y perfiles. Lo vacío no se enseña.
- `sitio/contenido/`: textos de servicios, zonas y guías. `necesidades.txt` son las seis necesidades (y «Algo no funciona») que ordenan el menú, la portada, la página de servicios, los precios y el formulario: qué servicios se ven primero, cuáles van en «También hacemos» y por dónde empezar. En cada servicio, `G:` es lo que se lleva el cliente y `F:` lo que puede esperar.
- `sitio/contenido/terceros.txt`: lo que el cliente paga a otras empresas (dominio, alojamiento, licencias), con importes orientativos de diciembre de 2026. Hay que revisarlos cada seis meses. `ejemplos.txt` son los presupuestos completos de la página de precios: el generador los suma con `tarifa.txt` y `terceros.txt`. `casos.txt` son los de precio «desde», que se suman con las líneas `suma:` de la tarifa. `glosario.txt` explica las palabras técnicas, y cada página enseña las que usa.
- Tono: primero el nombre corriente y después, entre paréntesis, el técnico.
- `sitio/paginas.py` y `sitio/generar.py`: plantillas, datos estructurados, `sitemap.xml`, `robots.txt` y `llms.txt`.
- `sitio/negocios.json` y `sitio/pantallas/_tablero.html`: los cuatro negocios inventados de la portada y el tablero que recorre la cámara (`js/portada.js`).
- `sitio/escenas/`: las fotos son renders propios hechos con Blender y pasados a WebP (`a_webp.py`). `escenas.py` tiene los cuatro negocios de ejemplo, que salen en la portada y en los municipios. `servicios.py` tiene una escena por servicio (`s-<servicio>-alta`, `-ancha` y un recorte cuadrado para las guías); las pantallas y papeles que aparecen en ellas se dibujan antes con `node pantallas.js <carpeta>`, donde también va la letra en `mona.ttf`. `base.py` son las piezas comunes. Qué se ve en cada una y su color oscuro están en `ESCENA`, en `generar.py`.
- `sitio/pantallas/`: las pantallas de ejemplo. `sitio/estatico/`: estilos, código, fotos y tipografía (Mona Sans, SIL OFL 1.1).

### Formulario, sin servidor

El formulario se envía con [Web3Forms](https://web3forms.com) (plan gratuito, 250 mensajes al mes). Para activarlo, crear allí una clave con el correo que recibirá los mensajes, pegarla en `WEB3FORMS` dentro de `sitio/config.py` y generar de nuevo. La clave puede ser pública. Con ella vacía no se envía nada: el formulario enseña el mensaje para copiarlo y lo avisa.

### Alojamiento

`wrangler.jsonc` publica la carpeta `web/` en Cloudflare Workers, sin compilar nada. Conectado el repositorio en Cloudflare, cada cambio en la rama de producción se publica solo. Las cabeceras de seguridad están en `CABECERAS`, en `sitio/generar.py`.

Mientras `INDEXAR` sea `False` en `sitio/config.py`, la web pide a los buscadores que no la muestren. Antes de ponerlo en `True`: dominio definitivo en `DOMINIO`, contacto, clave del formulario y datos del titular en los textos legales.

# Propuestas anteriores

## Verla en local

```sh
python3 -m http.server 8000
```

y abrir <http://localhost:8000>.

## Tres propuestas

- `/`: las piezas del logotipo se transforman en cada servicio.
- `/propuesta-b/`: un edificio en 3D (three.js, incluido en `vendor/`) que se recorre de la azotea al sótano. Textos en `index.html`, escena en `js/edificio.js`. Tipografía Familjen Grotesk, SIL OFL 1.1.
- `/propuesta-c/`: titulares grandes y paneles que se apilan, uno por servicio, con una pantalla de ejemplo animada hecha en HTML y CSS. Tipografía Mona Sans, SIL OFL 1.1.

## Antes de publicar una propuesta

- Rellenar `CONTACTO` al principio de `js/main.js` de la propuesta elegida (correo y WhatsApp). Los botones de envío aparecen solos.
- Añadir aviso legal y política de privacidad con los datos del titular.

## Dónde está cada cosa

- `index.html`: textos y estructura.
- `css/styles.css`: colores (variables al principio), tipografía y maquetación.
- `js/piezas.js`: las 14 piezas del logotipo y las figuras que forman.
- `js/main.js`: animación al hacer scroll, escáner de seguridad y formulario.

Con «reducir movimiento» activado en el sistema, las figuras cambian sin animación.
Tipografías: Gabarito e Instrument Sans, ambas con licencia SIL OFL 1.1.
