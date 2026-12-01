import reflex as rx
from portafolio.components.heading import heading
from portafolio.components.media import media
from portafolio.data import Data
from portafolio.styles.styles import Size


def header(data: Data) -> rx.Component:
    return rx.el.header(
        rx.flex(
            rx.image(
                src=data.avatar,
                alt=f"Foto de {data.name}",
                width="80px",
                height="80px",
                min_width="80px",
                border_radius="50%",
                object_fit="cover"
            ),
            rx.vstack(
                heading(data.name, True),
                heading(data.skill),
                rx.text(
                    rx.icon("map-pin", custom_attrs={"aria-hidden": "true"}),
                    data.location,
                    display="inherit"
                ),
                media(data.media),
                spacing=Size.SMALL.value,
            ),
            flex_direction=["column", "row"],
            spacing=Size.DEFAULT.value,
        ),
        width="100%"
    )
