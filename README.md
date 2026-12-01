# Portafolio de Raúl Alberto Hechavarría Mantilla

Portafolio personal como desarrollador backend (Python / FastAPI). Es una web de una sola página hecha con [Reflex](https://reflex.dev) (Python) y exportada como sitio estático (HTML, CSS y JS).

Está basado en la plantilla [portafolio-template](https://github.com/mouredev/portafolio-template) de MoureDev (licencia Apache 2.0, ver [LICENSE](./LICENSE)).

## Requisitos

- Python 3.11 o superior (probado con 3.12)
- `unzip` (solo para generar el build estático con `build.sh`)

Reflex descarga su propio Node.js/Bun la primera vez que se ejecuta, así que no hace falta instalarlo aparte.

## Ejecutar en local

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
reflex init      # solo la primera vez
reflex run
```

La web queda en <http://localhost:3000>.

### Si el proyecto está en una partición NTFS

En una partición NTFS (por ejemplo, un disco compartido con Windows), Linux no puede cargar las librerías nativas de pydantic ni de Next.js (`failed to map segment from shared object`). En ese caso, deja el entorno virtual y la carpeta `.web` en la partición Linux:

```bash
python3 -m venv ~/.venvs/portafolio
source ~/.venvs/portafolio/bin/activate
pip install -r requirements.txt

mkdir -p ~/.cache/reflex-web/portafolio
ln -s ~/.cache/reflex-web/portafolio .web   # antes de "reflex init"

reflex init
reflex run
```

Así es como está configurado ahora en este equipo.

## Dónde editar el contenido

Todo el contenido está en **[`assets/data/data.json`](./assets/data/data.json)**. Los componentes no tienen textos escritos a mano.

| Clave | Qué es |
|---|---|
| `url` | URL pública del portafolio. Se usa en `og:url` y para que `og:image` sea absoluta. Déjala vacía en local. |
| `title`, `description`, `image` | SEO: `<title>`, meta description e imagen de Open Graph. |
| `name`, `skill`, `location`, `avatar` | Cabecera. |
| `media` | Email, CV (`/data/cv.pdf`), GitHub y LinkedIn. Si una clave está vacía, su botón no se muestra. |
| `about` | Texto de "Sobre mí". |
| `technologies` / `learning` | Tecnologías que uso y tecnologías que estoy aprendiendo. |
| `experience`, `projects`, `training` | Listas de entradas. Campos opcionales: `technologies`, `date`, `certificate`, `image`, `url`, `github`. |
| `extras` | Tarjetas con imagen (cursos, certificados, charlas...). |
| `_todo` | Notas internas. Las claves que empiezan por `_` no se muestran en la web. |

Las secciones con la lista vacía no se renderizan.

- Iconos generales: identificadores de [Lucide](https://lucide.dev/icons/) (por ejemplo `shopping-cart`).
- Iconos de tecnologías: clases de [Devicon](https://devicon.dev/) (por ejemplo `devicon-python-plain`). Si una tecnología no tiene icono, usa `devicon-devicon-plain`.

### Archivos estáticos (`assets/`)

| Archivo | Uso |
|---|---|
| `avatar.jpg` | Foto (400×400). |
| `og-image.jpg` | Vista previa al compartir el enlace (1200×630). |
| `favicon.ico`, `apple-touch-icon.png` | Iconos del sitio. |
| `project_ecommerce.jpg` | Captura del proyecto E-commerce. |
| `extra_ia.jpg` | Miniatura del certificado del curso de IA. |
| `data/cv.pdf` | CV descargable. |
| `data/certificado-desarrollo-ia.pdf` | Certificado del curso (comprimido para la web). |

Para cambiar la foto, sustituye `avatar.jpg` por otra imagen cuadrada de unos 400 px y regenera `og-image.jpg` y `favicon.ico`.

### Tema visual

El tema (oscuro, acento `grass`, bordes redondeados) se define en `rx.theme(...)` dentro de [`portafolio/portafolio.py`](./portafolio/portafolio.py). Para probar otros, descomenta `rx.theme_panel()`, elige una configuración en el navegador y copia los valores a `rx.theme(...)`.

## Estructura

```
assets/                 # Imágenes, PDFs y data.json (se sirven desde la raíz del sitio)
portafolio/
├── portafolio.py       # Página, tema y metadatos SEO
├── data.py             # Carga data.json en clases
├── views/              # Secciones: header, sobre mí, tecnologías, info, extra, footer
├── components/         # Piezas reutilizables (botones, badges, tarjetas...)
└── styles/styles.py    # Tamaños y hojas de estilo
build.sh                # Build estático para Vercel
vercel.json             # Configuración de despliegue
```

## Build estático

```bash
bash build.sh
```

Crea un entorno virtual temporal, exporta el frontend y deja el sitio estático en `public/`. Para probarlo:

```bash
python3 -m http.server 8080 -d public
```

## Despliegue en Vercel

El proyecto ya tiene `vercel.json` y `build.sh` configurados:

1. Sube el repositorio a GitHub.
2. En [Vercel](https://vercel.com), crea un proyecto nuevo e importa el repositorio. No hace falta cambiar ninguna opción: Vercel lee `vercel.json`, ejecuta `build.sh` y publica `public/`.
3. Cuando tengas la URL definitiva (por ejemplo, un subdominio de `raudev-h.pro`), ponla en `url` dentro de `data.json` y en `deploy_url` dentro de `rxconfig.py`, y vuelve a desplegar. Así funcionan las vistas previas en redes sociales y el `sitemap.xml` apunta a tu dominio.

Cualquier hosting estático (GitHub Pages, Netlify, Cloudflare Pages...) sirve igual: publica el contenido de `public/` generado por `build.sh`.
