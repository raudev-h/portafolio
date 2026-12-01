import reflex as rx

from portafolio.components.heading import heading
from portafolio.components.info_detail import info_detail
from portafolio.data import Info
from portafolio.styles.styles import REVEAL, Size


def info(title: str, info: list[Info]) -> rx.Component:
    # En las secciones largas aparecen por separado el título y cada entrada.
    return rx.el.section(
        rx.vstack(
            heading(title, class_name=REVEAL),
            rx.vstack(
                *[
                    info_detail(item)
                    for item in info
                ],
                spacing=Size.DEFAULT.value,
                width="100%"
            ),
            spacing=Size.DEFAULT.value,
            width="100%"
        ),
        width="100%"
    )
