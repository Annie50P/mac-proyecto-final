# Interfaz/tab_historial.py
"""Mis registros: tabla con todos los días registrados por el usuario."""
import os
import tkinter as tk
from tkinter import ttk

import pandas as pd

from .state import ruta_csv_actual
from ui import tema
from ui.tema import fuente

COLUMNAS = [
    ("fecha", "Fecha", 100), ("dolor_score", "Dolor", 70), ("rigidez_score", "Rigidez", 75),
    ("inflamacion_score", "Inflamación", 95), ("fatiga_score", "Fatiga", 70),
    ("estado_animo", "Ánimo", 105), ("sueño", "Sueño", 95), ("dieta_tipo", "Dieta", 130),
    ("clima", "Clima", 95), ("temperatura_C", "Temp. °C", 80), ("actividad_fisica", "Ejercicio", 85),
]


def mostrar_historial(panel_contenedor: tk.Frame):
    cuerpo = tema.pagina(panel_contenedor, "Mis registros",
                         "Todos los días que has registrado, del más reciente al más antiguo.", scroll=False)
    ruta = ruta_csv_actual()
    if not os.path.exists(ruta):
        tema.vacio(cuerpo, "Aún no hay registros.\nEmpieza en Registro Diario.")
        return
    df = pd.read_csv(ruta)
    if df.empty:
        tema.vacio(cuerpo, "Aún no hay registros.")
        return
    df["fecha"] = pd.to_datetime(df["fecha"], errors="coerce")
    df = df.sort_values("fecha", ascending=False)
    dolor = pd.to_numeric(df["dolor_score"], errors="coerce")

    tema.fila_kpis(cuerpo, [
        (str(len(df)), "Días registrados", f"{df['fecha'].min():%d/%m/%Y} – {df['fecha'].max():%d/%m/%Y}", tema.PRIMARIO),
        (f"{dolor.mean():.1f}", "Dolor promedio", "escala 0 a 5", tema.PELIGRO),
        (str(int((dolor <= 1).sum())), "Días buenos", "dolor 0 o 1", tema.EXITO),
    ])

    marco = tk.Frame(cuerpo, bg=tema.SUPERFICIE, highlightthickness=1, highlightbackground=tema.BORDE, highlightcolor=tema.BORDE)
    marco.pack(fill="both", expand=True, padx=36, pady=(0, 24))
    leyenda = tk.Frame(marco, bg=tema.SUPERFICIE)
    leyenda.pack(fill="x", padx=16, pady=(12, 6))
    for color, texto in ((tema.ALTO_FILA, "Dolor alto (4–5)"), (tema.BAJO_FILA, "Día bueno (0–1)")):
        tk.Label(leyenda, text="  ", bg=color).pack(side="left")
        tk.Label(leyenda, text=texto, font=fuente(11), bg=tema.SUPERFICIE, fg=tema.TEXTO_SUAVE).pack(side="left", padx=(6, 18))

    tabla = ttk.Treeview(marco, columns=[c for c, _, _ in COLUMNAS], show="headings")
    for c, t, w in COLUMNAS:
        tabla.heading(c, text=t)
        tabla.column(c, width=w, anchor="center" if c not in ("estado_animo", "dieta_tipo", "clima", "sueño") else "w")
    tabla.tag_configure("alto", background=tema.ALTO_FILA)
    tabla.tag_configure("bajo", background=tema.BAJO_FILA)
    for _, fila in df.iterrows():
        valores = []
        for c, _, _ in COLUMNAS:
            v = fila.get(c, "")
            if c == "fecha":
                v = f"{v:%d/%m/%Y}" if pd.notna(v) else ""
            elif c == "actividad_fisica":
                v = "Sí" if str(v) in ("1", "1.0") else "No"
            valores.append(v)
        d = pd.to_numeric(fila.get("dolor_score"), errors="coerce")
        tag = ("alto",) if pd.notna(d) and d >= 4 else ("bajo",) if pd.notna(d) and d <= 1 else ()
        tabla.insert("", "end", values=valores, tags=tag)
    barra = ttk.Scrollbar(marco, orient="vertical", command=tabla.yview)
    tabla.configure(yscrollcommand=barra.set)
    barra.pack(side="right", fill="y", pady=(0, 12), padx=(0, 8))
    tabla.pack(fill="both", expand=True, padx=(16, 0), pady=(0, 12))
