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
ALTO_FILA = "#FBE9EC"        # fila con dolor alto
BAJO_FILA = "#E8F4F1"        # fila de día bueno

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
    estilo.configure(
        "Treeview", background=SUPERFICIE, fieldbackground=SUPERFICIE, foreground=TEXTO,
        rowheight=30, bordercolor=BORDE, lightcolor=BORDE, darkcolor=BORDE, font=fuente(11),
    )
    estilo.configure(
        "Treeview.Heading", background=FONDO, foreground=TEXTO_SUAVE, relief="flat",
        font=fuente(11, "bold"), padding=(8, 8), bordercolor=BORDE,
    )
    estilo.map("Treeview", background=[("selected", SELECCION)], foreground=[("selected", PRIMARIO)])
    estilo.map("Treeview.Heading", background=[("active", SELECCION)])
    raiz.configure(bg=FONDO)


# --- Diseño de páginas ----------------------------------------------------
COLOR_SINTOMA = {
    "dolor_score": "#C2414B", "rigidez_score": "#E08A3C",
    "inflamacion_score": "#D9A928", "fatiga_score": "#6A4C93",
}


def pagina(panel, titulo, subtitulo="", scroll=True):
    """Limpia el panel y crea una página con encabezado y fondo suave.
    Devuelve el contenedor donde se agregan las tarjetas."""
    for w in panel.winfo_children():
        w.destroy()
    panel.configure(bg=FONDO)
    if scroll:
        lienzo = tk.Canvas(panel, bg=FONDO, highlightthickness=0, bd=0)
        barra = ttk.Scrollbar(panel, orient="vertical", command=lienzo.yview)
        cuerpo = tk.Frame(lienzo, bg=FONDO)
        barra.pack(side="right", fill="y")
        lienzo.pack(side="left", fill="both", expand=True)
        ventana = lienzo.create_window((0, 0), window=cuerpo, anchor="nw")
        lienzo.configure(yscrollcommand=barra.set)
        cuerpo.bind("<Configure>", lambda e: lienzo.configure(scrollregion=lienzo.bbox("all")))
        lienzo.bind("<Configure>", lambda e: lienzo.itemconfigure(ventana, width=e.width))

        def _rueda(e):
            if lienzo.winfo_exists():
                lienzo.yview_scroll(int(-e.delta) if abs(e.delta) < 10 else int(-e.delta / 120), "units")
        lienzo.bind("<Enter>", lambda e: lienzo.bind_all("<MouseWheel>", _rueda))
        lienzo.bind("<Leave>", lambda e: lienzo.unbind_all("<MouseWheel>"))
    else:
        cuerpo = tk.Frame(panel, bg=FONDO)
        cuerpo.pack(fill="both", expand=True)
    cab = tk.Frame(cuerpo, bg=FONDO)
    cab.pack(fill="x", padx=36, pady=(28, 18))
    tk.Label(cab, text=titulo, font=fuente(24, "bold"), bg=FONDO, fg=TEXTO).pack(anchor="w")
    if subtitulo:
        tk.Label(cab, text=subtitulo, font=fuente(13), bg=FONDO, fg=TEXTO_SUAVE).pack(anchor="w", pady=(4, 0))
    return cuerpo


def tarjeta(parent, titulo=None, subtitulo=None, padx=36, pady=(0, 18), expand=False, side=None):
    """Tarjeta blanca con borde fino. Devuelve el interior."""
    marco = tk.Frame(parent, bg=SUPERFICIE, highlightthickness=1, highlightbackground=BORDE, highlightcolor=BORDE)
    if side:
        marco.pack(side=side, fill="both", expand=True, padx=padx, pady=pady)
    else:
        marco.pack(fill="both" if expand else "x", expand=expand, padx=padx, pady=pady)
    interior = tk.Frame(marco, bg=SUPERFICIE)
    interior.pack(fill="both", expand=True, padx=24, pady=20)
    if titulo:
        tk.Label(interior, text=titulo, font=fuente(15, "bold"), bg=SUPERFICIE, fg=TEXTO).pack(anchor="w")
    if subtitulo:
        tk.Label(interior, text=subtitulo, font=fuente(11), bg=SUPERFICIE, fg=TEXTO_SUAVE,
                 justify="left", wraplength=900).pack(anchor="w", pady=(2, 0))
    if titulo or subtitulo:
        tk.Frame(interior, bg=SUPERFICIE, height=12).pack()
    return interior


def fila_kpis(parent, kpis):
    """kpis: lista de (valor, etiqueta, detalle, color)."""
    fila = tk.Frame(parent, bg=FONDO)
    fila.pack(fill="x", padx=36, pady=(0, 18))
    for i, (valor, etiqueta, detalle, color) in enumerate(kpis):
        fila.columnconfigure(i, weight=1, uniform="k")
        caja = tk.Frame(fila, bg=SUPERFICIE, highlightthickness=1, highlightbackground=BORDE, highlightcolor=BORDE)
        caja.grid(row=0, column=i, sticky="nsew", padx=(0 if i == 0 else 8, 0 if i == len(kpis) - 1 else 8))
        tk.Frame(caja, bg=color, height=4).pack(fill="x")
        dentro = tk.Frame(caja, bg=SUPERFICIE)
        dentro.pack(fill="both", expand=True, padx=20, pady=(14, 16))
        tk.Label(dentro, text=etiqueta.upper(), font=fuente(10, "bold"), bg=SUPERFICIE, fg=TEXTO_SUAVE).pack(anchor="w")
        tk.Label(dentro, text=valor, font=fuente(26, "bold"), bg=SUPERFICIE, fg=color).pack(anchor="w", pady=(4, 0))
        if detalle:
            tk.Label(dentro, text=detalle, font=fuente(11), bg=SUPERFICIE, fg=TEXTO_SUAVE).pack(anchor="w")
    return fila


def barra_horizontal(parent, etiqueta, valor, maximo, color, texto_valor=None, ancho_etiqueta=22):
    """Fila: etiqueta · barra proporcional · valor."""
    fila = tk.Frame(parent, bg=SUPERFICIE)
    fila.pack(fill="x", pady=6)
    tk.Label(fila, text=etiqueta, font=fuente(12), bg=SUPERFICIE, fg=TEXTO, width=ancho_etiqueta, anchor="w").pack(side="left")
    tk.Label(fila, text=texto_valor if texto_valor is not None else f"{valor:.2f}", font=fuente(12, "bold"),
             bg=SUPERFICIE, fg=color, width=7, anchor="e").pack(side="right")
    pista = tk.Frame(fila, bg=FONDO, height=14, width=150)
    pista.pack(side="left", fill="x", expand=True, padx=(8, 12))
    pista.pack_propagate(False)
    proporcion = max(0.0, min(1.0, abs(valor) / maximo)) if maximo else 0
    relleno = tk.Frame(pista, bg=color)
    relleno.place(relx=0, rely=0, relheight=1, relwidth=proporcion)
    return fila


def vacio(parent, texto):
    caja = tarjeta(parent)
    tk.Label(caja, text=texto, font=fuente(14), bg=SUPERFICIE, fg=TEXTO_SUAVE, justify="center").pack(pady=30)


def selector_escala(parent, var, color=PRIMARIO, maximo=5):
    """Fila de botones 0..maximo; el elegido se rellena con el color."""
    fila = tk.Frame(parent, bg=parent.cget("bg"))
    botones = []

    def pintar(*_):
        for i, b in enumerate(botones):
            sel = str(i) == var.get()
            b.config(bg=color if sel else SUPERFICIE, fg="white" if sel else TEXTO,
                     highlightbackground=color if sel else BORDE)

    for i in range(maximo + 1):
        b = tk.Label(fila, text=str(i), width=3, font=fuente(12, "bold"), cursor="hand2", pady=6,
                     highlightthickness=1, bg=SUPERFICIE)
        b.pack(side="left", padx=(0, 6))
        b.bind("<Button-1>", lambda e, v=i: var.set(str(v)))
        botones.append(b)
    var.trace_add("write", pintar)
    pintar()
    return fila


def dialogo_registro(parent, mensajes, sintomas):
    """Ventana propia (no la del sistema) para la retroalimentación del registro diario.

    mensajes: lista de textos; los que empiezan con "¡" se muestran como logro.
    sintomas: lista de (nombre, valor, color) para el resumen del día.
    """
    raiz = parent.winfo_toplevel()
    win = tk.Toplevel(raiz)
    win.title("Registro guardado")
    win.configure(bg=SUPERFICIE)
    win.resizable(False, False)
    win.transient(raiz)

    cab = tk.Frame(win, bg=EXITO)
    cab.pack(fill="x")
    dentro = tk.Frame(cab, bg=EXITO)
    dentro.pack(fill="x", padx=28, pady=20)
    tk.Label(dentro, text="✓", font=fuente(22, "bold"), bg="white", fg=EXITO, width=2).pack(side="left")
    txt = tk.Frame(dentro, bg=EXITO)
    txt.pack(side="left", padx=14)
    tk.Label(txt, text="¡Registro guardado!", font=fuente(18, "bold"), bg=EXITO, fg="white").pack(anchor="w")
    tk.Label(txt, text="Esto es lo que te recomendamos hoy", font=fuente(12), bg=EXITO, fg="#DDF1EC").pack(anchor="w")

    cuerpo = tk.Frame(win, bg=SUPERFICIE)
    cuerpo.pack(fill="both", expand=True, padx=28, pady=(20, 8))
    fila = tk.Frame(cuerpo, bg=SUPERFICIE)
    fila.pack(fill="x", pady=(0, 16))
    for nombre, valor, color in sintomas:
        chip = tk.Frame(fila, bg=FONDO)
        chip.pack(side="left", padx=(0, 8))
        tk.Label(chip, text=nombre.upper(), font=fuente(9, "bold"), bg=FONDO, fg=TEXTO_SUAVE).pack(anchor="w", padx=12, pady=(8, 0))
        tk.Label(chip, text=f"{valor}/5", font=fuente(16, "bold"), bg=FONDO, fg=color).pack(anchor="w", padx=12, pady=(0, 8))

    for m in mensajes:
        logro = m.startswith("¡")
        item = tk.Frame(cuerpo, bg=BAJO_FILA if logro else FONDO)
        item.pack(fill="x", pady=4)
        tk.Label(item, text="★" if logro else "→", font=fuente(13, "bold"), bg=item.cget("bg"),
                 fg=EXITO if logro else PRIMARIO, width=2).pack(side="left", padx=(12, 4), pady=10, anchor="n")
        tk.Label(item, text=m, font=fuente(12), bg=item.cget("bg"), fg=TEXTO, wraplength=420,
                 justify="left").pack(side="left", padx=(0, 14), pady=10, anchor="w")

    pie = tk.Frame(win, bg=SUPERFICIE)
    pie.pack(fill="x", padx=28, pady=(8, 22))
    tk.Label(pie, text="Consejos generales, no reemplazan a tu médico.", font=fuente(10),
             bg=SUPERFICIE, fg=TEXTO_SUAVE).pack(side="left")
    Boton(pie, text="Entendido", command=win.destroy).pack(side="right")
    win.bind("<Return>", lambda e: win.destroy())
    win.bind("<Escape>", lambda e: win.destroy())

    win.update_idletasks()
    x = raiz.winfo_rootx() + (raiz.winfo_width() - win.winfo_reqwidth()) // 2
    y = raiz.winfo_rooty() + (raiz.winfo_height() - win.winfo_reqheight()) // 3
    win.geometry(f"+{max(x, 0)}+{max(y, 0)}")
    win.lift()
    win.grab_set()
    win.focus_force()
    return win
