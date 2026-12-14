import flet as ft

Padding = getattr(ft, "Padding", None) or ft.padding
Border = getattr(ft, "Border", None) or ft.border
Alignment = getattr(ft, "Alignment", None)
CENTER_ALIGN = Alignment.CENTER if Alignment else ft.alignment.center
Icons = getattr(ft, "Icons", None) or getattr(ft, "icons", None)
CALC_ICON = getattr(Icons, "CALCULATE_OUTLINED", getattr(Icons, "CALCULATE", None)) if Icons else None

APP_VERSION = "v0.0.0"
AUTHOR_NAME = "ERICK YESID CARREÑO SÁNCHEZ"


def formatear_moneda(valor: float) -> str:
    return f"$ {round(valor):,}"


def main(page: ft.Page):
    page.title = f"Calculadora de impresión 3D ({APP_VERSION}) - By: {AUTHOR_NAME}"
    page.bgcolor = "#000000"
    page.theme_mode = ft.ThemeMode.DARK
    page.padding = Padding.symmetric(horizontal=18, vertical=24)
    page.scroll = ft.ScrollMode.AUTO

    try:
        page.window.width = 430
        page.window.height = 800
    except Exception:
        page.window_width = 430
        page.window_height = 800

    def crear_campo(
        valor: str = "0",
        prefijo: str | None = None,
        sufijo: str | None = None,
        expandir: bool = False,
    ) -> ft.TextField:
        return ft.TextField(
            value=valor,
            prefix=ft.Text(prefijo, color="#FFFFFF", size=14) if prefijo else None,
            suffix=ft.Text(sufijo, color="#AAAAAA", size=13) if sufijo else None,
            text_style=ft.TextStyle(color="#FFFFFF", size=14),
            keyboard_type=ft.KeyboardType.NUMBER,
            bgcolor="#0A0A0A",
            border_color="#FFFFFF",
            focused_border_color="#FFFFFF",
            border_radius=8,
            height=44,
            content_padding=Padding.symmetric(horizontal=12, vertical=8),
            expand=expandir,
        )

    # --- Campos: Datos de la Pieza ---
    txt_peso = crear_campo(valor="0", sufijo="g", expandir=True)
    txt_tiempo = crear_campo(valor="0", sufijo="h", expandir=True)

    # --- Campos: Parámetros de Costo ---
    txt_rollo = crear_campo(valor="0", prefijo="$ ")
    txt_watts = crear_campo(valor="0", sufijo="W", expandir=True)
    txt_kwh = crear_campo(valor="0", prefijo="$ ", expandir=True)

    # --- Textos de Resultado ---
    val_filamento = ft.Text("$ 0", color="#FFFFFF", size=14, weight=ft.FontWeight.BOLD)
    val_energia = ft.Text("$ 0", color="#FFFFFF", size=14, weight=ft.FontWeight.BOLD)
    val_total = ft.Text("$ 0", color="#FFFFFF", size=24, weight=ft.FontWeight.BOLD)

    def leer_numero(campo: ft.TextField, defecto: float = 0.0) -> float:
        try:
            limpio = (campo.value or "").replace(",", ".").strip()
            return max(0.0, float(limpio)) if limpio else defecto
        except ValueError:
            return defecto

    def calcular_cotizacion(e=None):
        peso_g = leer_numero(txt_peso, 0.0)
        tiempo_h = leer_numero(txt_tiempo, 0.0)
        precio_kg = leer_numero(txt_rollo, 0.0)
        watts = leer_numero(txt_watts, 0.0)
        costo_kwh = leer_numero(txt_kwh, 0.0)

        costo_filamento = (peso_g / 1000.0) * precio_kg
        costo_energia = (watts / 1000.0) * tiempo_h * costo_kwh
        costo_total = costo_filamento + costo_energia

        val_filamento.value = formatear_moneda(costo_filamento)
        val_energia.value = formatear_moneda(costo_energia)
        val_total.value = formatear_moneda(costo_total)
        page.update()

    def etiqueta(texto: str) -> ft.Text:
        return ft.Text(texto, color="#DDDDDD", size=12)

    def tarjeta(contenido: list) -> ft.Container:
        return ft.Container(
            content=ft.Column(contenido, spacing=8),
            padding=16,
            bgcolor="#000000",
            border=Border.all(1.3, "#FFFFFF"),
            border_radius=12,
        )

    # --- Construcción de la UI ---
    header = ft.Container(
        content=ft.Text(
            "Calculadora de impresión 3D",
            color="#FFFFFF",
            size=18,
            weight=ft.FontWeight.W_500,
            text_align=ft.TextAlign.CENTER,
        ),
        alignment=CENTER_ALIGN,
        padding=Padding.only(bottom=6),
    )

    card_pieza = tarjeta([
        ft.Text("DATOS DE LA PIEZA", color="#FFFFFF", size=14, weight=ft.FontWeight.BOLD),
        ft.Row(
            controls=[
                ft.Column([etiqueta("Peso estimado (gramos)"), txt_peso], spacing=4, expand=True),
                ft.Column([etiqueta("Tiempo estimado (horas)"), txt_tiempo], spacing=4, expand=True),
            ],
            spacing=12,
        ),
    ])

    card_parametros = tarjeta([
        ft.Text("PARÁMETROS DE COSTO", color="#FFFFFF", size=14, weight=ft.FontWeight.BOLD),
        etiqueta("Precio por rollo 1 kg ($)"),
        txt_rollo,
        ft.Row(
            controls=[
                ft.Column([etiqueta("Consumo impresora (W)"), txt_watts], spacing=4, expand=True),
                ft.Column([etiqueta("Costo energía kWh ($)"), txt_kwh], spacing=4, expand=True),
            ],
            spacing=12,
        ),
    ])

    fila_boton = [
        ft.Text("CALCULAR COTIZACIÓN", color="#000000", size=15, weight=ft.FontWeight.BOLD),
    ]
    if CALC_ICON is not None:
        fila_boton.append(ft.Icon(CALC_ICON, color="#000000", size=20))

    btn_calcular = ft.Container(
        content=ft.Row(
            fila_boton,
            alignment=ft.MainAxisAlignment.CENTER,
            spacing=8,
        ),
        bgcolor="#FFFFFF",
        border_radius=10,
        padding=Padding.symmetric(vertical=15),
        on_click=calcular_cotizacion,
        ink=True,
    )

    linea_punteada = ft.Row(
        [ft.Container(width=6, height=1, bgcolor="#777777") for _ in range(36)],
        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
    )

    card_resultado = tarjeta([
        ft.Text("RESULTADO DE COTIZACIÓN", color="#FFFFFF", size=14, weight=ft.FontWeight.BOLD),
        ft.Row([ft.Text("Costo de filamento:", color="#EEEEEE", size=13), val_filamento], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
        ft.Row([ft.Text("Costo de energía:", color="#EEEEEE", size=13), val_energia], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
        ft.Container(content=linea_punteada, padding=Padding.symmetric(vertical=4)),
        ft.Row(
            [
                ft.Text("COSTO TOTAL:", color="#FFFFFF", size=15, weight=ft.FontWeight.BOLD),
                val_total,
            ],
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
        ),
    ])

    footer_autor = ft.Container(
        content=ft.Column(
            controls=[
                ft.Text(
                    f"Versión: {APP_VERSION}",
                    color="#FFFFFF",
                    size=12,
                    weight=ft.FontWeight.W_500,
                    text_align=ft.TextAlign.CENTER,
                ),
                ft.Text(
                    f"By: {AUTHOR_NAME}",
                    color="#FF3B30",
                    size=13,
                    weight=ft.FontWeight.BOLD,
                    text_align=ft.TextAlign.CENTER,
                ),
                ft.Text(
                    "© 2026 Erick Yesid Carreño Sánchez · Licencia MIT",
                    color="#888888",
                    size=10,
                    text_align=ft.TextAlign.CENTER,
                ),
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=2,
        ),
        alignment=CENTER_ALIGN,
        padding=Padding.only(top=8),
    )

    page.add(
        ft.Column(
            controls=[
                header,
                card_pieza,
                card_parametros,
                btn_calcular,
                card_resultado,
                footer_autor,
            ],
            spacing=14,
        )
    )
    calcular_cotizacion()


if __name__ == "__main__":
    if hasattr(ft, "run"):
        ft.run(main)
    else:
        ft.app(target=main)
