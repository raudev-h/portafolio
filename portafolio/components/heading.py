import reflex as rx
from portafolio.styles.styles import Size


def heading(text: str, h1=False, class_name="") -> rx.Component:
    return rx.heading(
        text,
        as_="h1" if h1 else "h2",
        size=Size.BIG.value if h1 else Size.MEDIUM.value,
        class_name=class_name
    )
