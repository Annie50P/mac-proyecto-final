# Interfaz/tabs_visualizaciones.py
import os
import tkinter as tk

import pandas as pd
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure

from .state import ruta_csv_actual
from ui import tema
from ui.tema import fuente

SINTOMAS = [("dolor_score", "Dolor"), ("rigidez_score", "Rigidez"),
            ("inflamacion_score", "Inflamación"), ("fatiga_score", "Fatiga")]


def mostrar_visualizaciones(panel_contenedor: tk.Frame):
    cuerpo = tema.pagina(panel_contenedor, "Visualizaciones",
                         "Cómo vienen tus síntomas: promedios y evolución de los últimos 30 días.")

    nombre_archivo = ruta_csv_actual()
    if not os.path.exists(nombre_archivo):
        tema.vacio(cuerpo, "Aún no hay registros.\nEmpieza en Registro Diario.")
        return
    try:
        df = pd.read_csv(nombre_archivo)
        df["fecha"] = pd.to_datetime(df["fecha"], errors="coerce")
        for c, _ in SINTOMAS:
            df[c] = pd.to_numeric(df[c], errors="coerce")
        df = df.dropna(subset=["fecha"]).sort_values("fecha")
        if df.empty:
            tema.vacio(cuerpo, "Aún no hay registros válidos.")
            return

        df["ISA"] = df[[c for c, _ in SINTOMAS]].mean(axis=1)
        ult30 = df[df["fecha"] >= df["fecha"].max() - pd.Timedelta(days=29)]
        previos = df[(df["fecha"] < ult30["fecha"].min()) & (df["fecha"] >= ult30["fecha"].min() - pd.Timedelta(days=30))]
        isa_ahora = ult30["ISA"].mean()
        tendencia = ""
        if not previos.empty:
            dif = isa_ahora - previos["ISA"].mean()
            tendencia = ("▲ " if dif > 0.05 else "▼ " if dif < -0.05 else "= ") + f"{abs(dif):.2f} vs. 30 días previos"
        dias_altos = int((ult30["dolor_score"] >= 4).sum())

        tema.fila_kpis(cuerpo, [
            (str(len(df)), "Registros", f"desde {df['fecha'].min():%d/%m/%Y}", tema.PRIMARIO),
            (f"{isa_ahora:.2f}", "Índice de síntomas", tendencia or "últimos 30 días", tema.ACENTO),
            (str(dias_altos), "Días de dolor alto", "dolor ≥ 4 en 30 días", tema.PELIGRO),
            (f"{df['fecha'].max():%d/%m}", "Último registro", f"{df['fecha'].max():%Y}", tema.EXITO),
        ])

        fila = tk.Frame(cuerpo, bg=tema.FONDO)
        fila.pack(fill="x", padx=36, pady=(0, 18))
        izq = tk.Frame(fila, bg=tema.SUPERFICIE, highlightthickness=1, highlightbackground=tema.BORDE, highlightcolor=tema.BORDE)
        izq.pack(side="left", fill="both", expand=True, padx=(0, 9))
        der = tk.Frame(fila, bg=tema.SUPERFICIE, highlightthickness=1, highlightbackground=tema.BORDE, highlightcolor=tema.BORDE)
        der.pack(side="left", fill="both", expand=True, padx=(9, 0))

        a = tk.Frame(izq, bg=tema.SUPERFICIE); a.pack(fill="both", expand=True, padx=24, pady=20)
        tk.Label(a, text="Promedio por síntoma", font=fuente(15, "bold"), bg=tema.SUPERFICIE, fg=tema.TEXTO).pack(anchor="w")
        tk.Label(a, text="Escala de 0 a 5, todos tus registros", font=fuente(11), bg=tema.SUPERFICIE, fg=tema.TEXTO_SUAVE).pack(anchor="w", pady=(2, 12))
        for c, n in SINTOMAS:
            tema.barra_horizontal(a, n, df[c].mean(), 5, tema.COLOR_SINTOMA[c], f"{df[c].mean():.2f}", ancho_etiqueta=11)

        b = tk.Frame(der, bg=tema.SUPERFICIE); b.pack(fill="both", expand=True, padx=24, pady=20)
        tk.Label(b, text="Últimos 30 días", font=fuente(15, "bold"), bg=tema.SUPERFICIE, fg=tema.TEXTO).pack(anchor="w")
        tk.Label(b, text="Dolor y fatiga día a día", font=fuente(11), bg=tema.SUPERFICIE, fg=tema.TEXTO_SUAVE).pack(anchor="w", pady=(2, 6))
        fig = Figure(figsize=(5.2, 2.4), dpi=100)
        fig.patch.set_facecolor(tema.SUPERFICIE)
        ax = fig.add_subplot()
        ax.plot(ult30["fecha"], ult30["dolor_score"], color=tema.COLOR_SINTOMA["dolor_score"], lw=2.2, label="Dolor")
        ax.plot(ult30["fecha"], ult30["fatiga_score"], color=tema.COLOR_SINTOMA["fatiga_score"], lw=2.2, label="Fatiga", alpha=.85)
        ax.set_ylim(0, 5.3)
        for lado in ("top", "right"):
            ax.spines[lado].set_visible(False)
        for lado in ("left", "bottom"):
            ax.spines[lado].set_color(tema.BORDE)
        ax.tick_params(colors=tema.TEXTO_SUAVE, labelsize=8)
        ax.grid(axis="y", color=tema.FONDO, lw=1)
        ax.xaxis.set_major_formatter(__import__("matplotlib.dates", fromlist=["DateFormatter"]).DateFormatter("%d/%m"))
        ax.legend(frameon=False, fontsize=8, loc="upper left", ncol=2)
        fig.tight_layout()
        lienzo = FigureCanvasTkAgg(fig, master=b)
        lienzo.draw()
        lienzo.get_tk_widget().configure(highlightthickness=0)
        lienzo.get_tk_widget().pack(fill="both", expand=True)

        c = tema.tarjeta(cuerpo, "Cómo leerlo",
                         "El índice de síntomas (ISA) es el promedio de dolor, rigidez, inflamación y fatiga de cada día. "
                         "Si baja respecto al mes anterior, vas mejorando. Los detalles de qué factores influyen están en "
                         "Análisis Estadístico y en Reporte Visual.")
    except Exception as e:  # noqa: BLE001 - mostrar el problema dentro de la app
        tema.vacio(cuerpo, f"No se pudieron cargar las visualizaciones:\n{e}")
