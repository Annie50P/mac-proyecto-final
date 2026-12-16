"""Tema visual de MAC: paleta, tipografía y widgets con estilo moderno.

Tkinter en macOS ignora el color de fondo de ``tk.Button``; por eso los botones
de la app son etiquetas con eventos (``Boton``), que sí respetan colores en
todas las plataformas.
"""
import tkinter as tk
from tkinter import font as tkfont
from tkinter import ttk

# --- Paleta -------------------------------------------------------------
PRIMARIO = "#7A2E62"         # ciruela (marca)
PRIMARIO_OSCURO = "#3B1F3A"  # ciruela profundo (encabezados, panel de login)
PRIMARIO_HOVER = "#64244F"
ACENTO = "#E0607E"           # rosa (alertas suaves, destacados)
EXITO = "#2E8B7A"            # verde azulado
EXITO_HOVER = "#246F61"
PELIGRO = "#C2414B"
PELIGRO_HOVER = "#A3343D"
FONDO = "#F6F3F6"            # fondo general
SUPERFICIE = "#FFFFFF"       # tarjetas
BORDE = "#E4DCE3"
TEXTO = "#1F1A24"
TEXTO_SUAVE = "#6B6572"
SELECCION = "#F1E6EE"        # fila seleccionada del menú

_FAMILIA = None


def familia():
    """Primera fuente disponible de una lista moderna."""
    global _FAMILIA
    if _FAMILIA is None:
        try:
            disponibles = set(tkfont.families())
        except tk.TclError:
            disponibles = set()
        for f in ("SF Pro Text", "Helvetica Neue", "Segoe UI", "Inter", "Helvetica"):
            if f in disponibles:
                _FAMILIA = f
                break
        else:
            _FAMILIA = "TkDefaultFont"
    return _FAMILIA


def fuente(tamano=12, peso="normal"):
    return (familia(), tamano, peso)


# --- Botón ----------------------------------------------------------------
_VARIANTES = {
    "primario": (PRIMARIO, PRIMARIO_HOVER, "white"),
    "exito": (EXITO, EXITO_HOVER, "white"),
    "peligro": (PELIGRO, PELIGRO_HOVER, "white"),
    "enlace": (SUPERFICIE, SUPERFICIE, PRIMARIO),
    "fantasma": (PRIMARIO_OSCURO, PRIMARIO, "white"),
}


class Boton(tk.Label):
    """Botón plano con hover. Acepta los mismos argumentos útiles que tk.Button."""

    def __init__(self, master, text="", command=None, variante="primario",
                 width=None, font=None, **_ignorados):
        fondo, hover, texto = _VARIANTES.get(variante, _VARIANTES["primario"])
        super().__init__(
            master, text=text, bg=fondo, fg=texto, cursor="hand2",
            font=font or fuente(12, "bold"), padx=18, pady=9,
            **({"width": width} if width else {}),
        )
        self._fondo, self._hover, self._command = fondo, hover, command
        if variante == "enlace":
            self.bind("<Enter>", lambda e: self.config(font=fuente(11, "underline")))
            self.bind("<Leave>", lambda e: self.config(font=fuente(11)))
            self.config(font=font or fuente(11), padx=4, pady=4)
        else:
            self.bind("<Enter>", lambda e: self.config(bg=self._hover))
            self.bind("<Leave>", lambda e: self.config(bg=self._fondo))
        self.bind("<Button-1>", self._click)

    def _click(self, _event):
        if self._command:
            self._command()


# --- Campo de texto -------------------------------------------------------
def Entrada(master, **kwargs):
    """tk.Entry plano con borde suave y foco en color de marca."""
    opciones = dict(
        relief="flat", bd=0, bg=SUPERFICIE, fg=TEXTO, insertbackground=TEXTO,
        highlightthickness=1, highlightbackground=BORDE, highlightcolor=PRIMARIO,
        font=fuente(12),
    )
    opciones.update(kwargs)
    entrada = tk.Entry(master, **opciones)
    return entrada


def Etiqueta(master, text, **kwargs):
    opciones = dict(bg=master.cget("bg"), fg=TEXTO_SUAVE, font=fuente(11))
    opciones.update(kwargs)
    return tk.Label(master, text=text, **opciones)


# --- ttk ------------------------------------------------------------------
def configurar_estilos(raiz):
    """Estilo de Combobox y Scrollbar coherente con la paleta."""
    estilo = ttk.Style(raiz)
    try:
        estilo.theme_use("clam")
    except tk.TclError:
        pass
    estilo.configure(
        "TCombobox", fieldbackground=SUPERFICIE, background=SUPERFICIE,
        foreground=TEXTO, bordercolor=BORDE, lightcolor=BORDE, darkcolor=BORDE,
        arrowcolor=PRIMARIO, padding=6, relief="flat",
    )
    estilo.map(
        "TCombobox",
        fieldbackground=[("readonly", SUPERFICIE)],
        selectbackground=[("readonly", SUPERFICIE)],
        selectforeground=[("readonly", TEXTO)],
        bordercolor=[("focus", PRIMARIO)],
    )
    estilo.configure(
        "Vertical.TScrollbar", background=BORDE, troughcolor=FONDO,
        bordercolor=FONDO, arrowcolor=TEXTO_SUAVE, relief="flat",
    )
    raiz.option_add("*TCombobox*Listbox.font", fuente(11))
    raiz.option_add("*TCombobox*Listbox.selectBackground", PRIMARIO)
    raiz.option_add("*TCombobox*Listbox.selectForeground", "white")
    raiz.configure(bg=FONDO)
