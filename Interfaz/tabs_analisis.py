# Interfaz/tabs_analisis.py
import os
import tkinter as tk

import pandas as pd

from .state import ruta_csv_actual
from analysis.stats import cargar_y_procesar_csv
from ui import tema
from ui.tema import fuente

NOMBRES = {
    "rigidez_score": "Rigidez", "inflamacion_score": "Inflamación", "fatiga_score": "Fatiga",
    "clima_adverso": "Clima adverso (lluvia/humedad)", "sueno_score": "Calidad del sueño",
    "dieta_score": "Dieta antiinflamatoria", "actividad_fisica": "Actividad física",
    "temperatura_C": "Temperatura", "estado_animo_score": "Buen estado de ánimo",
}


def _fuerza(r):
    a = abs(r)
    return "muy fuerte" if a > 0.7 else "fuerte" if a > 0.5 else "moderada" if a > 0.3 else "débil" if a > 0.1 else "nula"


def mostrar_analisis_estadistico(panel_contenedor: tk.Frame):
    cuerpo = tema.pagina(panel_contenedor, "Análisis estadístico",
                         "Qué factores se mueven junto con tu dolor, calculado con todos tus registros.")

    nombre_archivo = ruta_csv_actual()
    if not os.path.exists(nombre_archivo):
        tema.vacio(cuerpo, "No hay datos registrados aún.\nComienza en Registro Diario.")
        return
    res = cargar_y_procesar_csv(nombre_archivo)
    if res is None:
        tema.vacio(cuerpo, "No se pudieron procesar los datos.\nVerifica que el archivo tenga registros válidos.")
        return
    df, _, matriz, t_clima, corr_sf = res
    pval = t_clima.get("p_val", 1.0)

    tema.fila_kpis(cuerpo, [
        (str(len(df)), "Registros", f"{df['fecha'].min():%d/%m/%Y} – {df['fecha'].max():%d/%m/%Y}", tema.PRIMARIO),
        (f"{df['ISA'].mean():.2f}", "Índice de síntomas", "promedio de los 4 síntomas", tema.ACENTO),
        (f"{pval:.3f}", "p-valor clima", "significativo" if pval < 0.05 else "no significativo",
         tema.EXITO if pval < 0.05 else tema.TEXTO_SUAVE),
        (f"{corr_sf:.2f}", "Sueño ayer → fatiga hoy", f"correlación {_fuerza(corr_sf)}", "#6A4C93"),
    ])

    fila = tk.Frame(cuerpo, bg=tema.FONDO)
    fila.pack(fill="x", padx=36, pady=(0, 18))
    izq = tk.Frame(fila, bg=tema.SUPERFICIE, highlightthickness=1, highlightbackground=tema.BORDE, highlightcolor=tema.BORDE)
    izq.pack(side="left", fill="both", expand=True, padx=(0, 9))
    der = tk.Frame(fila, bg=tema.SUPERFICIE, highlightthickness=1, highlightbackground=tema.BORDE, highlightcolor=tema.BORDE)
    der.pack(side="left", fill="both", padx=(9, 0))

    a = tk.Frame(izq, bg=tema.SUPERFICIE); a.pack(fill="both", expand=True, padx=24, pady=20)
    tk.Label(a, text="Correlación con el dolor", font=fuente(15, "bold"), bg=tema.SUPERFICIE, fg=tema.TEXTO).pack(anchor="w")
    tk.Label(a, text="Pearson, de −1 a +1. Rojo: sube con el dolor · Verde: va con menos dolor",
             font=fuente(11), bg=tema.SUPERFICIE, fg=tema.TEXTO_SUAVE).pack(anchor="w", pady=(2, 12))
    if "dolor_score" in matriz.columns:
        corr = matriz["dolor_score"].drop(["dolor_score", "ISA"], errors="ignore").dropna()
        corr = corr.reindex(corr.abs().sort_values(ascending=False).index)
        for var, r in corr.items():
            tema.barra_horizontal(a, NOMBRES.get(var, var), r, 1,
                                  tema.PELIGRO if r > 0 else tema.EXITO, f"{r:+.2f}", ancho_etiqueta=26)

    b = tk.Frame(der, bg=tema.SUPERFICIE); b.pack(fill="both", expand=True, padx=24, pady=20)
    tk.Label(b, text="Promedios", font=fuente(15, "bold"), bg=tema.SUPERFICIE, fg=tema.TEXTO).pack(anchor="w")
    tk.Label(b, text="Escala de 0 a 5", font=fuente(11), bg=tema.SUPERFICIE, fg=tema.TEXTO_SUAVE).pack(anchor="w", pady=(2, 12))
    for c, n in (("dolor_score", "Dolor"), ("rigidez_score", "Rigidez"),
                 ("inflamacion_score", "Inflamación"), ("fatiga_score", "Fatiga")):
        tema.barra_horizontal(b, n, df[c].mean(), 5, tema.COLOR_SINTOMA[c], f"{df[c].mean():.2f}", ancho_etiqueta=10)

    con = df[df["clima_adverso"] == 1]["dolor_score"]
    sin = df[df["clima_adverso"] == 0]["dolor_score"]
    if len(con) > 1 and len(sin) > 1:
        detalle = (f"Con lluvia o humedad el dolor promedio es {con.mean():.2f}; sin ellas, {sin.mean():.2f}. "
                   f"La prueba t de Welch da p = {pval:.3f}: "
                   + ("la diferencia es estadísticamente significativa (p < 0.05)." if pval < 0.05
                      else "la diferencia podría deberse al azar (p ≥ 0.05)."))
    else:
        detalle = "Todavía no hay suficientes días con y sin clima adverso para comparar."
    tema.tarjeta(cuerpo, "¿El clima cambia tu dolor?", detalle)
    tema.tarjeta(cuerpo, "Sueño y fatiga",
                 f"Comparando el sueño de un día con la fatiga del día siguiente, r = {corr_sf:.2f} ({_fuerza(corr_sf)}). "
                 + ("Dormir mejor se asocia con menos fatiga al día siguiente." if corr_sf < -0.1 else
                    "No se ve una relación clara entre el sueño y la fatiga del día siguiente."))
    tema.tarjeta(cuerpo, None, "MAC muestra asociaciones, no causas: correlación ≠ causalidad. "
                               "Comenta estos resultados con tu reumatólogo.")
