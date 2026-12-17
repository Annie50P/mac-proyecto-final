# Interfaz/menu.py
import tkinter as tk
from .tab_registro import mostrar_registro_diario
from .tabs_visualizaciones import mostrar_visualizaciones
from .tabs_analisis import mostrar_analisis_estadistico
from .tabs_simulacion import mostrar_simulacion_dataset
from .tab_perfil import mostrar_perfil
from .tabs_reportes import mostrar_reportes
from .tab_historial import mostrar_historial
from .tab_resumen import mostrar_resumen
from ui import tema
from ui.tema import fuente


def construir_menu(panel_derecho: tk.Frame, menu_lateral: tk.Frame):
    """Menú lateral con la opción activa resaltada."""
    opciones = [
        ("★", "Mi resumen", mostrar_resumen),
        ("✎", "Registro Diario", mostrar_registro_diario),
        ("☰", "Mis registros", mostrar_historial),
        ("◎", "Análisis Estadístico", mostrar_analisis_estadistico),
        ("▤", "Visualizaciones", mostrar_visualizaciones),
        ("⚗", "Simulación Dataset", mostrar_simulacion_dataset),
        ("❏", "Reporte Visual", mostrar_reportes),
        ("☺", "Mi Perfil", mostrar_perfil),
    ]

    tk.Label(menu_lateral, text="MENÚ", font=fuente(10, "bold"), bg=tema.SUPERFICIE,
             fg=tema.TEXTO_SUAVE, anchor="w").pack(fill="x", padx=20, pady=(24, 8))

    items = {}

    def pintar(activo):
        for nombre, lbl in items.items():
            es = nombre == activo
            lbl.config(bg=tema.SELECCION if es else tema.SUPERFICIE,
                       fg=tema.PRIMARIO if es else tema.TEXTO,
                       font=fuente(12, "bold" if es else "normal"))

    def seleccionar(nombre, fn):
        pintar(nombre)
        fn(panel_derecho)

    for icono, texto, fn in opciones:
        lbl = tk.Label(menu_lateral, text=f"  {icono}   {texto}", bg=tema.SUPERFICIE,
                       fg=tema.TEXTO, font=fuente(12), anchor="w", padx=14, pady=10,
                       cursor="hand2")
        lbl.pack(fill="x", padx=10, pady=1)
        items[texto] = lbl
        lbl.bind("<Enter>", lambda e: e.widget.config(bg=tema.SELECCION))
        lbl.bind("<Leave>", lambda e: e.widget.config(
            bg=tema.SELECCION if e.widget.cget("fg") == tema.PRIMARIO else tema.SUPERFICIE))
        lbl.bind("<Button-1>", lambda e, n=texto, f=fn: seleccionar(n, f))

    pintar("Mi resumen")
