import reflex as rx
from portafolio.components.media import media
from portafolio.data import Media
from portafolio.styles.styles import REVEAL, Size


def footer(name: str, data: Media) -> rx.Component:
    return rx.el.footer(
        rx.vstack(
            rx.text(name),
            media(data),
            spacing=Size.SMALL.value
        ),
        width="100%",
        class_name=REVEAL
    )
