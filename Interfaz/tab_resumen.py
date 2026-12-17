# Interfaz/tab_resumen.py
"""Mi resumen: hallazgos en lenguaje simple y exportación del reporte para el médico."""
import os
import platform
import subprocess
import tkinter as tk
from datetime import date
from tkinter import messagebox

from .state import get_usuario_actual, ruta_csv_actual, ruta_usuarios_json
from analysis.insights import generar_hallazgos, tendencia_mensual
from analysis.reporte_pdf import generar_pdf
from analysis.stats import cargar_y_procesar_csv
from ui import tema
from ui.tema import Boton, fuente


def _nombre_paciente():
    import json
    usuario = get_usuario_actual()
    try:
        with open(ruta_usuarios_json(), encoding="utf-8") as f:
            d = json.load(f).get(usuario, {})
        return f"{d.get('nombre', '')} {d.get('apellido', '')}".strip() or usuario
    except (OSError, ValueError):
        return usuario


def mostrar_resumen(panel_contenedor: tk.Frame):
    nombre = _nombre_paciente()
    cuerpo = tema.pagina(panel_contenedor, f"Hola, {nombre.split()[0] if nombre else ''}",
                         "Esto es lo que tus registros dicen de ti, en palabras simples.")
    ruta = ruta_csv_actual()
    res = cargar_y_procesar_csv(ruta) if os.path.exists(ruta) else None
    if res is None:
        tema.vacio(cuerpo, "Aún no hay suficientes registros.\nEmpieza en Registro Diario y vuelve en unos días.")
        return
    df, _, matriz, t_clima, corr_sf = res
    p_clima = t_clima.get("p_val", 1.0)
    hallazgos = generar_hallazgos(df, p_clima)
    tendencia = tendencia_mensual(df)

    # Bloque destacado
    hero = tk.Frame(cuerpo, bg=tema.PRIMARIO_OSCURO)
    hero.pack(fill="x", padx=36, pady=(0, 18))
    dentro = tk.Frame(hero, bg=tema.PRIMARIO_OSCURO)
    dentro.pack(fill="x", padx=28, pady=24)
    izq = tk.Frame(dentro, bg=tema.PRIMARIO_OSCURO)
    izq.pack(side="left", fill="x", expand=True)
    if tendencia is not None:
        mejora = tendencia < 0
        titular = (f"Tus síntomas {'bajaron' if mejora else 'subieron'} {abs(tendencia):.0f}% este mes")
        detalle = "comparado con los 30 días anteriores. " + ("¡Vas por buen camino!" if mejora else "Revisa abajo qué factores pesan más.")
    else:
        titular, detalle = f"{len(df)} días registrados", "Sigue registrando para ver tu tendencia mensual."
    tk.Label(izq, text="TU MES EN UNA FRASE", font=fuente(10, "bold"), bg=tema.PRIMARIO_OSCURO, fg="#D9C8D6").pack(anchor="w")
    tk.Label(izq, text=titular, font=fuente(24, "bold"), bg=tema.PRIMARIO_OSCURO, fg="white").pack(anchor="w", pady=(6, 2))
    tk.Label(izq, text=detalle, font=fuente(12), bg=tema.PRIMARIO_OSCURO, fg="#E9DDE7").pack(anchor="w")

    def exportar():
        destino_dir = os.path.join(os.path.expanduser("~"), "Downloads")
        if not os.path.isdir(destino_dir):
            destino_dir = os.path.expanduser("~")
        destino = os.path.join(destino_dir, f"MAC-reporte-{get_usuario_actual()}-{date.today():%Y%m%d}.pdf")
        try:
            generar_pdf(destino, nombre, df, matriz, hallazgos, p_clima, corr_sf)
        except Exception as e:  # noqa: BLE001
            messagebox.showerror("Error", f"No se pudo generar el PDF: {e}", parent=panel_contenedor)
            return
        if platform.system() == "Darwin":
            subprocess.Popen(["open", destino])
        elif platform.system() == "Windows":
            os.startfile(destino)  # type: ignore[attr-defined]
        else:
            messagebox.showinfo("Reporte listo", f"Se guardó en:\n{destino}", parent=panel_contenedor)

    der = tk.Frame(dentro, bg=tema.PRIMARIO_OSCURO)
    der.pack(side="right")
    Boton(der, text="⬇  Reporte PDF para mi médico", variante="primario", font=fuente(13, "bold"),
          command=exportar).pack()
    tk.Label(der, text="2 páginas · listo para la consulta", font=fuente(10), bg=tema.PRIMARIO_OSCURO,
             fg="#B9A5B6").pack(pady=(6, 0))

    # Hallazgos
    tk.Label(cuerpo, text="Lo que más influye en cómo te sientes", font=fuente(16, "bold"),
             bg=tema.FONDO, fg=tema.TEXTO).pack(anchor="w", padx=36, pady=(4, 10))
    rejilla = tk.Frame(cuerpo, bg=tema.FONDO)
    rejilla.pack(fill="x", padx=36, pady=(0, 18))
    for i, h in enumerate(hallazgos):
        rejilla.columnconfigure(i % 2, weight=1, uniform="h")
        color = tema.EXITO if h["tono"] == "positivo" else tema.PELIGRO
        caja = tk.Frame(rejilla, bg=tema.SUPERFICIE, highlightthickness=1, highlightbackground=tema.BORDE,
                        highlightcolor=tema.BORDE)
        caja.grid(row=i // 2, column=i % 2, sticky="nsew", padx=(0 if i % 2 == 0 else 9, 9 if i % 2 == 0 else 0), pady=(0, 18))
        d = tk.Frame(caja, bg=tema.SUPERFICIE)
        d.pack(fill="both", expand=True, padx=24, pady=20)
        arriba = tk.Frame(d, bg=tema.SUPERFICIE); arriba.pack(fill="x")
        tk.Label(arriba, text=h["titulo"].upper(), font=fuente(10, "bold"), bg=tema.SUPERFICIE, fg=tema.TEXTO_SUAVE).pack(side="left")
        tk.Label(arriba, text="mejora" if h["tono"] == "positivo" else "empeora", font=fuente(10, "bold"),
                 bg=tema.BAJO_FILA if h["tono"] == "positivo" else tema.ALTO_FILA, fg=color, padx=8, pady=2).pack(side="right")
        tk.Label(d, text=h["cifra"], font=fuente(34, "bold"), bg=tema.SUPERFICIE, fg=color).pack(anchor="w", pady=(6, 2))
        tk.Label(d, text=h["texto"], font=fuente(12), bg=tema.SUPERFICIE, fg=tema.TEXTO,
                 wraplength=430, justify="left").pack(anchor="w")

    tema.tarjeta(cuerpo, None, "Estos hallazgos muestran asociaciones en tus propios datos, no causas. "
                               "Llévalos a tu reumatólogo para decidir juntos qué cambiar.")
