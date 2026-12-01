import reflex as rx
from portafolio.components.icon_button import icon_button
from portafolio.data import Media
from portafolio.styles.styles import Size


def media(data: Media) -> rx.Component:
    links = [
        ("file-text", data.cv, "Descargar CV (PDF)"),
        ("github", data.github, "Perfil de GitHub"),
        ("linkedin", data.linkedin, "Perfil de LinkedIn")
    ]
    return rx.flex(
        icon_button(
            "mail",
            f"mailto:{data.email}",
            data.email,
            True,
            label=f"Enviar un email a {data.email}"
        ),
        rx.hstack(
            *[
                icon_button(icon, url, label=label)
                for icon, url, label in links
                if url
            ],
            spacing=Size.SMALL.value
        ),
        spacing=Size.SMALL.value,
        flex_direction=["column", "column", "row"]
    )
