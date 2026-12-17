# analysis/insights.py
"""Traduce los resultados estadísticos a hallazgos en lenguaje simple.

Cada hallazgo compara el promedio de un síntoma entre dos grupos de días. Solo
se informa si los dos grupos tienen al menos ``MIN_DIAS`` días, y el texto habla
de asociación, nunca de causa.
"""
import pandas as pd

MIN_DIAS = 5


def _comparar(df, mascara_a, mascara_b, columna):
    a, b = df.loc[mascara_a, columna].dropna(), df.loc[mascara_b, columna].dropna()
    if len(a) < MIN_DIAS or len(b) < MIN_DIAS or b.mean() == 0:
        return None
    return a.mean(), b.mean(), (a.mean() - b.mean()) / b.mean() * 100, len(a), len(b)


def generar_hallazgos(df: pd.DataFrame, p_clima: float = 1.0) -> list[dict]:
    """Devuelve hasta 4 hallazgos ordenados por tamaño del efecto.

    Cada uno: {"clave", "titulo", "cifra", "texto", "tono"} con tono
    "alerta" (empeora) o "positivo" (mejora).
    """
    hallazgos = []

    if "clima_adverso" in df.columns:
        r = _comparar(df, df["clima_adverso"] == 1, df["clima_adverso"] == 0, "dolor_score")
        if r:
            a, b, pct, na, nb = r
            extra = (" La diferencia es estadísticamente significativa (prueba t, p = %.3f)." % p_clima
                     if p_clima < 0.05 else " Todavía no es estadísticamente significativa.")
            hallazgos.append(dict(
                clave="clima", titulo="Clima", tono="alerta" if pct > 0 else "positivo",
                cifra=f"{pct:+.0f}%",
                texto=f"En días de lluvia o humedad tu dolor promedio es {a:.1f}, frente a {b:.1f} en días normales "
                      f"({na} y {nb} días).{extra}", efecto=abs(pct)))

    if "sueno_score" in df.columns and "fatiga_score" in df.columns:
        d = df.sort_values("fecha").copy()
        d["sueno_ayer"] = d["sueno_score"].shift(1)
        r = _comparar(d, d["sueno_ayer"] >= 4, d["sueno_ayer"] <= 2, "fatiga_score")
        if r:
            a, b, pct, na, nb = r
            hallazgos.append(dict(
                clave="sueno", titulo="Sueño", tono="positivo" if pct < 0 else "alerta",
                cifra=f"{pct:+.0f}%",
                texto=f"Después de dormir bien, tu fatiga del día siguiente es {a:.1f}; después de dormir mal, {b:.1f}. "
                      f"Mejorar el sueño puede ser una de tus mejores palancas.", efecto=abs(pct)))

    if "dieta_tipo" in df.columns:
        r = _comparar(df, df["dieta_tipo"] == "Antiinflamatoria", df["dieta_tipo"] == "Inflamatoria", "dolor_score")
        if r:
            a, b, pct, na, nb = r
            hallazgos.append(dict(
                clave="dieta", titulo="Dieta", tono="positivo" if pct < 0 else "alerta",
                cifra=f"{pct:+.0f}%",
                texto=f"Los días con dieta antiinflamatoria tu dolor promedio es {a:.1f}, frente a {b:.1f} con dieta "
                      f"inflamatoria.", efecto=abs(pct)))

    if "estado_animo_score" in df.columns:
        r = _comparar(df, df["estado_animo_score"] >= 4, df["estado_animo_score"] <= 2, "dolor_score")
        if r:
            a, b, pct, na, nb = r
            hallazgos.append(dict(
                clave="animo", titulo="Ánimo", tono="positivo" if pct < 0 else "alerta",
                cifra=f"{pct:+.0f}%",
                texto=f"Cuando tu ánimo es bueno, tu dolor promedio es {a:.1f}; en días de ánimo bajo, {b:.1f}. "
                      f"El componente emocional también cuenta.", efecto=abs(pct)))

    hallazgos.sort(key=lambda h: h["efecto"], reverse=True)
    return hallazgos[:4]


def tendencia_mensual(df: pd.DataFrame):
    """Cambio porcentual del ISA en los últimos 30 días frente a los 30 anteriores, o None."""
    if "ISA" not in df.columns or df.empty:
        return None
    fin = df["fecha"].max()
    actual = df[df["fecha"] > fin - pd.Timedelta(days=30)]["ISA"]
    previo = df[(df["fecha"] <= fin - pd.Timedelta(days=30)) & (df["fecha"] > fin - pd.Timedelta(days=60))]["ISA"]
    if len(actual) < MIN_DIAS or len(previo) < MIN_DIAS or previo.mean() == 0:
        return None
    return (actual.mean() - previo.mean()) / previo.mean() * 100
