"""Pruebas del módulo completo: simulación (data/simulate.py) y estadística (analysis/stats.py)."""
import pandas as pd
import pytest

from analysis.stats import procesar_dataframe
from data.simulate import generar_dataset_simulado


@pytest.fixture(scope="module")
def resultado():
    df = generar_dataset_simulado(180, semilla=42)
    return df, procesar_dataframe(df.copy())


def test_simulacion_genera_los_dias_pedidos():
    assert len(generar_dataset_simulado(90, semilla=1)) == 90


def test_simulacion_es_reproducible_con_semilla():
    a = generar_dataset_simulado(30, semilla=3)
    b = generar_dataset_simulado(30, semilla=3)
    pd.testing.assert_frame_equal(a, b)


def test_procesar_devuelve_df_matriz_ttest_y_sueno_fatiga(resultado):
    _, r = resultado
    assert r is not None
    df, df_num, matriz, info_t, corr_sf = r
    assert set(info_t) == {"t_stat", "p_val"}
    assert -1 <= corr_sf <= 1
    assert "ISA" in matriz.columns


def test_isa_es_promedio_de_los_cuatro_sintomas(resultado):
    _, (df, *_r) = resultado
    esperado = df[["dolor_score", "inflamacion_score", "fatiga_score", "rigidez_score"]].mean(axis=1)
    pd.testing.assert_series_equal(df["ISA"], esperado, check_names=False)


def test_ttest_clima_adverso_es_significativo_en_simulacion(resultado):
    _, (_df, _n, _m, info_t, _c) = resultado
    assert info_t["p_val"] < 0.05 and info_t["t_stat"] > 0


def test_dieta_antiinflamatoria_se_asocia_con_menos_dolor(resultado):
    _, (_df, _n, matriz, _t, _c) = resultado
    assert matriz.loc["dieta_score", "dolor_score"] < 0


def test_minimo_permitido_por_la_pantalla_funciona():
    """La pantalla de simulación acepta de 30 a 3650 días; con menos de 20 el
    generador falla (randint con rango vacío), por eso la validación es necesaria."""
    df = generar_dataset_simulado(30, semilla=2)
    r = procesar_dataframe(df.copy())
    assert r is not None and set(r[3]) == {"t_stat", "p_val"}
