"""Pruebas de los hallazgos en lenguaje simple y del PDF para el médico."""
import pandas as pd
import pytest

from analysis.insights import generar_hallazgos, tendencia_mensual
from analysis.reporte_pdf import generar_pdf
from analysis.stats import procesar_dataframe
from data.simulate import generar_dataset_simulado


@pytest.fixture(scope="module")
def datos():
    return procesar_dataframe(generar_dataset_simulado(180, semilla=42))


def test_hallazgos_maximo_cuatro_ordenados_por_efecto(datos):
    df, _, _, t, _ = datos
    h = generar_hallazgos(df, t["p_val"])
    assert 1 <= len(h) <= 4
    efectos = [x["efecto"] for x in h]
    assert efectos == sorted(efectos, reverse=True)


def test_clima_adverso_empeora_y_cita_la_prueba_t(datos):
    df, _, _, t, _ = datos
    clima = next(x for x in generar_hallazgos(df, t["p_val"]) if x["clave"] == "clima")
    assert clima["tono"] == "alerta" and clima["cifra"].startswith("+")
    assert "significativa" in clima["texto"]


def test_dieta_antiinflamatoria_mejora(datos):
    df, _, _, t, _ = datos
    dieta = next(x for x in generar_hallazgos(df, t["p_val"]) if x["clave"] == "dieta")
    assert dieta["tono"] == "positivo"


def test_sin_datos_suficientes_no_inventa_hallazgos():
    df = pd.DataFrame({"fecha": pd.date_range("2026-01-01", periods=3), "clima_adverso": [1, 0, 0],
                       "dolor_score": [3, 2, 2]})
    assert generar_hallazgos(df) == []
    assert tendencia_mensual(df.assign(ISA=[1, 2, 3])) is None


def test_pdf_se_genera(tmp_path, datos):
    df, _, matriz, t, c = datos
    ruta = tmp_path / "reporte.pdf"
    generar_pdf(ruta, "Paciente Demo", df, matriz, generar_hallazgos(df, t["p_val"]), t["p_val"], c)
    assert ruta.read_bytes()[:4] == b"%PDF"
