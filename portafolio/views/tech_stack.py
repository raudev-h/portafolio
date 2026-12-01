import reflex as rx
from portafolio.components.heading import heading
from portafolio.data import Technology
from portafolio.styles.styles import REVEAL, EmSize, Size


def tech_stack(title: str, technologies: list[Technology]) -> rx.Component:
    return rx.el.section(
        rx.vstack(
            heading(title),
            rx.flex(
                *[
                    rx.badge(
                        rx.box(
                            class_name=technology.icon,
                            font_size="24px",
                            custom_attrs={"aria-hidden": "true"}
                        ),
                        rx.text(technology.name),
                        size="2"
                    )
                    for technology in technologies
                ],
                wrap="wrap",
                spacing=Size.SMALL.value
            ),
            spacing=Size.DEFAULT.value
        ),
        width="100%",
        class_name=REVEAL
    )
