import reflex as rx


def icon_button(icon: str, url: str, text="", solid=False, label="") -> rx.Component:
    # El enlace es el elemento enfocable; el botón interno es solo visual.
    # "label" da nombre accesible a los botones que solo muestran un icono.
    return rx.link(
        rx.button(
            rx.icon(icon, custom_attrs={"aria-hidden": "true"}),
            text,
            variant="solid" if solid else "surface",
            # Texto oscuro sobre el azul eléctrico: 5,8:1 frente a 3,3:1 del blanco (WCAG AA).
            color="var(--gray-1)" if solid else None,
            tab_index=-1
        ),
        href=url,
        is_external=True,
        custom_attrs={"aria-label": label or text}
    )
