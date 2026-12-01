import reflex as rx
from portafolio import data
from portafolio.styles.styles import BASE_STYLE, MAX_WIDTH, STYLESHEETS, EmSize, Size
from portafolio.views.about import about
from portafolio.views.extra import extra
from portafolio.views.footer import footer
from portafolio.views.header import header
from portafolio.views.info import info
from portafolio.views.tech_stack import tech_stack

DATA = data.data


def sections() -> list[rx.Component]:
    # Las secciones sin contenido en data.json no se renderizan.
    items = [
        about(DATA.about),
        rx.divider(),
        tech_stack("Tecnologías", DATA.technologies)
    ]
    if DATA.learning:
        items.append(tech_stack("Aprendiendo", DATA.learning))
    for title, entries in (
        ("Experiencia", DATA.experience),
        ("Proyectos", DATA.projects),
        ("Formación", DATA.training)
    ):
        if entries:
            items.append(info(title, entries))
    if DATA.extras:
        items.append(extra(DATA.extras))
    return items


def index() -> rx.Component:
    return rx.center(
        # rx.theme_panel(),
        rx.vstack(
            header(DATA),
            rx.el.main(
                rx.vstack(
                    *sections(),
                    spacing=Size.MEDIUM.value,
                    width="100%"
                ),
                width="100%"
            ),
            rx.divider(),
            footer(DATA.name, DATA.media),
            spacing=Size.MEDIUM.value,
            padding_x=EmSize.MEDIUM.value,
            padding_y=EmSize.BIG.value,
            max_width=MAX_WIDTH,
            width="100%"
        )
    )


app = rx.App(
    stylesheets=STYLESHEETS,
    style=BASE_STYLE,
    html_lang="es",
    head_components=[
        rx.el.link(rel="icon", href="/favicon.ico", sizes="any"),
        rx.el.link(rel="apple-touch-icon", href="/apple-touch-icon.png")
    ],
    theme=rx.theme(
        appearance="dark",
        accent_color="grass",
        radius="full"
    )
)

title = DATA.title
description = DATA.description
# Open Graph necesita URLs absolutas: se usan en cuanto "url" esté definida en data.json.
# Reflex genera la meta og:image a partir del parámetro "image" de add_page.
image = f"{DATA.url}{DATA.image}"

meta = [
    {"property": "og:type", "content": "website"},
    {"property": "og:locale", "content": "es_ES"},
    {"property": "og:title", "content": title},
    {"property": "og:description", "content": description},
    {"property": "og:image:alt", "content": f"{DATA.name}, {DATA.skill}"},
    {"name": "twitter:card", "content": "summary_large_image"},
    {"name": "theme-color", "content": "#111113"}
]
if DATA.url:
    meta.append({"property": "og:url", "content": f"{DATA.url}/"})

app.add_page(
    index,
    title=title,
    description=description,
    image=image,
    meta=meta
)
