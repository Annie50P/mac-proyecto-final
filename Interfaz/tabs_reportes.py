# Interfaz/tabs_reportes.py
import os
import tkinter as tk
from tkinter import ttk
import pandas as pd
import numpy as np
import matplotlib
matplotlib.use("TkAgg")
import matplotlib.pyplot as plt
import seaborn as sns
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure


def _subplots(figsize):
    """Figura fuera de pyplot: se dibuja solo dentro del panel, sin abrir ventanas aparte."""
    fig = Figure(figsize=figsize)
    return fig, fig.subplots()

from .state import ruta_csv_actual
from analysis.stats import cargar_y_procesar_csv
from ui import tema
from ui.tema import Boton, Entrada, fuente

# ---- Utilidades de texto/interpretación ----

def etiqueta_corr(r: float) -> tuple[str, str]:
    """Devuelve (nivel, color_hex) según magnitud de correlación."""
    a = abs(r)
    if a > 0.7:  return ("muy fuerte", "#D32F2F")
    if a > 0.5:  return ("fuerte", "#F57C00")
    if a > 0.3:  return ("moderada", "#FBC02D")
    if a > 0.1:  return ("débil", "#7CB342")
    return ("muy débil / nula", "#388E3C")

def linea_explicacion_corr(variable: str, r: float) -> str:
    nivel, _ = etiqueta_corr(r)
    direccion = "positiva" if r >= 0 else "negativa"
    return f"• {variable}: r = {r:.2f} → relación {nivel} {direccion}."

def _fig_to_tk(frame_parent: tk.Frame, fig, titulo: str, comentario: str | None = None):
    """Inserta una figura matplotlib en una tarjeta con título y comentario."""
    marco_t = tk.Frame(frame_parent, bg=tema.SUPERFICIE, highlightthickness=1, highlightbackground=tema.BORDE, highlightcolor=tema.BORDE)
    marco_t.pack(fill="x", padx=36, pady=(0, 18))
    caja = tk.Frame(marco_t, bg=tema.SUPERFICIE); caja.pack(fill="both", expand=True, padx=24, pady=20)
    if titulo:
        tk.Label(caja, text=titulo, font=fuente(15, "bold"), fg=tema.TEXTO, bg=tema.SUPERFICIE).pack(anchor="w", pady=(0, 8))
    fig.patch.set_facecolor(tema.SUPERFICIE)
    lienzo = FigureCanvasTkAgg(fig, master=caja)
    lienzo.draw()
    lienzo.get_tk_widget().configure(highlightthickness=0)
    lienzo.get_tk_widget().pack(fill="both", expand=True)
    if comentario:
        tk.Label(caja, text=comentario, font=fuente(11), bg=tema.SUPERFICIE, fg=tema.TEXTO_SUAVE, wraplength=900, justify="left")\
          .pack(anchor="w", pady=(8, 0))

def _top_corr(matriz: pd.DataFrame, col: str, k: int = 5) -> pd.Series:
    if col not in matriz.columns:
        return pd.Series(dtype=float)
    s = matriz[col].drop(labels=[col], errors="ignore").dropna()
    return s.reindex(s.abs().sort_values(ascending=False).head(k).index)

# ---- Tab principal ----

def mostrar_reportes(panel_contenedor: tk.Frame):
    marco = tema.pagina(panel_contenedor, "Reporte visual",
                        "Tus 8 gráficas clave con su interpretación, listas para conversar con tu reumatólogo.")
    nombre_archivo = ruta_csv_actual()
    if not os.path.exists(nombre_archivo):
        tema.vacio(marco, "No hay datos del usuario.\nRegistra tus síntomas o usa la pestaña de simulación.")
        return
    res = cargar_y_procesar_csv(nombre_archivo)
    if res is None:
        tema.vacio(marco, "No se pudieron procesar los datos. Verifica tus registros.")
        return
    df, df_num, matriz, t_clima, corr_sf = res
    pval = t_clima.get("p_val", 1.0)
    tema.fila_kpis(marco, [
        (str(len(df)), "Registros analizados", f"{df['fecha'].min():%d/%m/%Y} – {df['fecha'].max():%d/%m/%Y}", tema.PRIMARIO),
        (f"{pval:.3f}", "p-valor clima", "significativo" if pval < 0.05 else "no significativo",
         tema.EXITO if pval < 0.05 else tema.TEXTO_SUAVE),
        (f"{corr_sf:.2f}", "Sueño ayer → fatiga hoy", "correlación", "#6A4C93"),
    ])

    # 1) Heatmap correlaciones
    fig1, ax1 = _subplots(figsize=(10, 8))
    sns.heatmap(matriz, annot=True, fmt=".2f", cmap="coolwarm", ax=ax1)
    ax1.set_title("Matriz de correlación entre variables clínicas")
    _fig_to_tk(marco, fig1, "Matriz de correlación",
               "Colores rojos = relación positiva; azules = negativa; más intenso = mayor fuerza. "
               "Recuerda: correlación no implica causalidad.")

    # 2) Dolor según clima adverso (boxplot)
    if "clima_adverso" in df.columns and "dolor_score" in df.columns:
        fig2, ax2 = _subplots(figsize=(6.4, 5))
        sns.boxplot(x='clima_adverso', y='dolor_score', data=df, ax=ax2)
        ax2.set_title(f"Dolor según el clima adverso (p-valor t-test = {t_clima.get('p_val', 1.0):.4f})")
        ax2.set_xlabel("Clima adverso (1 = Sí, 0 = No)")
        ax2.set_ylabel("Dolor")
        comentario = "Si la separación entre cajas es clara y el p-valor es < 0.05, hay evidencia de diferencia en el dolor entre días con y sin clima adverso."
        _fig_to_tk(marco, fig2, "Dolor vs Clima Adverso", comentario)

    # 3) Sueño (día anterior) vs Fatiga (dispersión)
    if "sueno_score" in df.columns and "fatiga_score" in df.columns:
        x = df['sueno_score'].shift(1)
        y = df['fatiga_score']
        mask = ~x.isna() & ~y.isna()
        fig3, ax3 = _subplots(figsize=(6.4, 5))
        ax3.scatter(x[mask], y[mask], alpha=0.7)
        ax3.set_title(f"Sueño (día anterior) vs Fatiga (hoy) · r = {corr_sf:.2f}")
        ax3.set_xlabel("Sueño (día anterior)")
        ax3.set_ylabel("Fatiga (hoy)")
        nivel, color = etiqueta_corr(corr_sf)
        comentario = f"Correlación {nivel}. Valores negativos sugieren que un mejor sueño ayer se asocia con menor fatiga hoy."
        _fig_to_tk(marco, fig3, "Sueño ↔ Fatiga (desfase 1 día)", comentario)

    # 4) Evolución temporal dolor y fatiga
    if "fecha" in df.columns and "dolor_score" in df.columns and "fatiga_score" in df.columns:
        fig4, ax4 = _subplots(figsize=(10, 5))
        ax4.plot(df['fecha'], df['dolor_score'], label="Dolor", linewidth=2)
        ax4.plot(df['fecha'], df['fatiga_score'], label="Fatiga", linewidth=2)
        ax4.set_title("Evolución temporal del dolor y la fatiga")
        ax4.set_xlabel("Fecha"); ax4.set_ylabel("Nivel")
        ax4.legend()
        _fig_to_tk(marco, fig4, "Series temporales (Dolor y Fatiga)",
                   "Útil para detectar brotes (picos), tendencias o mejoras sostenidas.")

    # 5) Distribución del estado de ánimo
    if "estado_animo_score" in df.columns:
        fig5, ax5 = _subplots(figsize=(6.4, 4.2))
        sns.histplot(df['estado_animo_score'], bins=10, kde=True, ax=ax5)
        ax5.set_title("Distribución del estado de ánimo")
        ax5.set_xlabel("Puntaje de ánimo"); ax5.set_ylabel("Frecuencia")
        _fig_to_tk(marco, fig5, "Estado de Ánimo",
                   "Curva KDE (línea) muestra la forma de la distribución. Sesgos hacia valores bajos pueden indicar periodos difíciles.")

    # 6) Dolor promedio por tipo de dieta
    if "dieta_tipo" in df.columns and "dolor_score" in df.columns:
        fig6, ax6 = _subplots(figsize=(6.4, 4.2))
        sns.barplot(x='dieta_tipo', y='dolor_score', data=df, estimator=np.mean, ci=None, ax=ax6)
        ax6.set_title("Dolor promedio según tipo de dieta")
        ax6.set_xlabel("Tipo de dieta"); ax6.set_ylabel("Promedio de dolor")
        _fig_to_tk(marco, fig6, "Dieta ↔ Dolor",
                   "Barras más bajas en ‘Antiinflamatoria’ apoyan el beneficio potencial de ese patrón alimentario.")

    # 7) Actividad física vs dolor
    if "actividad_fisica" in df.columns and "dolor_score" in df.columns:
        fig7, ax7 = _subplots(figsize=(6.4, 5))
        sns.scatterplot(x='actividad_fisica', y='dolor_score', data=df, ax=ax7)
        ax7.set_title("Actividad física vs nivel de dolor")
        ax7.set_xlabel("Actividad física (0 = No, 1 = Sí)"); ax7.set_ylabel("Dolor")
        _fig_to_tk(marco, fig7, "Actividad Física ↔ Dolor",
                   "Si los puntos con ‘1’ tienden a estar más bajos, sugiere que moverse se asocia a menos dolor (no prueba causalidad).")

    # 8) Top 5 correlaciones con el dolor (barras)
    if "dolor_score" in matriz.columns:
        top_corr = _top_corr(matriz, "dolor_score", k=5)
        fig8, ax8 = _subplots(figsize=(7.2, 4))
        pal = sns.color_palette("mako", n_colors=len(top_corr))
        sns.barplot(x=top_corr.values, y=top_corr.index, palette=pal, ax=ax8)
        ax8.set_title("Top 5 variables más correlacionadas con el dolor")
        ax8.set_xlabel("Coeficiente de correlación")
        _fig_to_tk(marco, fig8, "Variables más relacionadas con el dolor",
                   "Estas son las señales lineales más fuertes en tus datos. Úsalas como punto de partida para hipótesis.")

    # 9) Bloque de explicaciones breve (dolor, fatiga, ánimo, ISA)
    tema.tarjeta(marco, "Cómo leer las correlaciones",
                 "r va de −1 a 1. Positivo: cuando sube A, tiende a subir B. Negativo: cuando sube A, tiende a bajar B.\n"
                 "Magnitud: |r| ≤ 0.10 muy débil; ≤ 0.30 débil; ≤ 0.50 moderada; ≤ 0.70 fuerte; > 0.70 muy fuerte.\n"
                 "Correlación ≠ causalidad: úsalo para generar hipótesis y conversarlas con tu médico.")
