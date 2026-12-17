# analysis/reporte_pdf.py
"""Genera un PDF de 2 páginas para llevar a la consulta, solo con matplotlib."""
import textwrap

import matplotlib
from matplotlib.backends.backend_pdf import PdfPages
from matplotlib.figure import Figure
import matplotlib.dates as mdates

PRIMARIO, TEXTO, SUAVE, ROJO, VERDE = "#7A2E62", "#1F1A24", "#6B6572", "#C2414B", "#2E8B7A"
NOMBRES = {"rigidez_score": "Rigidez", "inflamacion_score": "Inflamación", "fatiga_score": "Fatiga",
           "clima_adverso": "Clima adverso", "sueno_score": "Sueño", "dieta_score": "Dieta antiinflam.",
           "actividad_fisica": "Actividad física", "temperatura_C": "Temperatura",
           "estado_animo_score": "Buen ánimo"}


def generar_pdf(ruta, paciente, df, matriz, hallazgos, p_clima, corr_sf):
    """Escribe el PDF en ``ruta``. ``paciente`` es el nombre a mostrar."""
    with PdfPages(ruta) as pdf:
        # Página 1: resumen
        fig = Figure(figsize=(8.27, 11.69))
        fig.text(0.08, 0.95, "MAC · Reporte para la consulta", fontsize=20, weight="bold", color=PRIMARIO)
        fig.text(0.08, 0.925, f"Paciente: {paciente}   ·   Período: {df['fecha'].min():%d/%m/%Y} a "
                              f"{df['fecha'].max():%d/%m/%Y}   ·   {len(df)} registros", fontsize=10, color=SUAVE)
        y = 0.88
        fig.text(0.08, y, "Promedios (escala 0 a 5)", fontsize=13, weight="bold", color=TEXTO)
        for i, (c, n) in enumerate((("dolor_score", "Dolor"), ("rigidez_score", "Rigidez"),
                                    ("inflamacion_score", "Inflamación"), ("fatiga_score", "Fatiga"))):
            fig.text(0.08 + i * 0.21, y - 0.045, f"{df[c].mean():.1f}", fontsize=22, weight="bold", color=PRIMARIO)
            fig.text(0.08 + i * 0.21, y - 0.065, n, fontsize=10, color=SUAVE)
        y -= 0.12
        fig.text(0.08, y, "Hallazgos principales", fontsize=13, weight="bold", color=TEXTO)
        y -= 0.035
        for h in hallazgos:
            color = VERDE if h["tono"] == "positivo" else ROJO
            fig.text(0.08, y, f"{h['titulo']}  {h['cifra']}", fontsize=12, weight="bold", color=color)
            for linea in textwrap.wrap(h["texto"], 95):
                y -= 0.02
                fig.text(0.08, y, linea, fontsize=9.5, color=TEXTO)
            y -= 0.035
        fig.text(0.08, y, "Indicadores estadísticos", fontsize=13, weight="bold", color=TEXTO)
        y -= 0.03
        fig.text(0.08, y, f"Prueba t de Welch, dolor con clima adverso vs normal: p = {p_clima:.3f}", fontsize=10, color=TEXTO)
        y -= 0.022
        fig.text(0.08, y, f"Correlación sueño (día anterior) vs fatiga: r = {corr_sf:.2f}", fontsize=10, color=TEXTO)
        fig.text(0.08, 0.05, "MAC no diagnostica ni receta: muestra asociaciones en los datos registrados por el paciente.\n"
                             "Correlación no implica causalidad. Interpretar junto con la evaluación clínica.",
                 fontsize=8.5, color=SUAVE)
        pdf.savefig(fig)

        # Página 2: gráficas
        fig = Figure(figsize=(8.27, 11.69))
        ax1 = fig.add_axes([0.24, 0.56, 0.68, 0.36])
        corr = matriz["dolor_score"].drop(["dolor_score", "ISA"], errors="ignore").dropna()
        corr = corr.reindex(corr.abs().sort_values().index)
        ax1.barh([NOMBRES.get(i, i) for i in corr.index], corr.values,
                 color=[ROJO if v > 0 else VERDE for v in corr.values])
        ax1.axvline(0, color=SUAVE, lw=0.8)
        ax1.set_xlim(-1, 1)
        ax1.set_title("Correlación de cada factor con el dolor (Pearson)", loc="left", fontsize=12, color=TEXTO)
        ax2 = fig.add_axes([0.1, 0.1, 0.82, 0.34])
        ult = df.sort_values("fecha").tail(60)
        ax2.plot(ult["fecha"], ult["dolor_score"], color=ROJO, lw=1.8, label="Dolor")
        ax2.plot(ult["fecha"], ult["fatiga_score"], color="#6A4C93", lw=1.8, label="Fatiga")
        ax2.set_ylim(0, 5.3)
        ax2.xaxis.set_major_formatter(mdates.DateFormatter("%d/%m"))
        ax2.legend(frameon=False)
        ax2.set_title("Evolución de los últimos 60 días", loc="left", fontsize=12, color=TEXTO)
        for ax in (ax1, ax2):
            for lado in ("top", "right"):
                ax.spines[lado].set_visible(False)
        pdf.savefig(fig)
    return ruta
