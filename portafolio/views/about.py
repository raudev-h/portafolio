import reflex as rx
from portafolio.components.heading import heading


def about(description: str) -> rx.Component:
    return rx.el.section(
        rx.vstack(
            heading("Sobre mí"),
            rx.text(description)
        ),
        width="100%"
    )
