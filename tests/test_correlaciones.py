"""Pruebas de analisis_datos.correlaciones.cargar_y_procesar."""
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

from analisis_datos.correlaciones import cargar_y_procesar

RAIZ = Path(__file__).resolve().parent.parent
DATASET_REAL = RAIZ / "notebooks" / "dataset_clinico_180dias.csv"

FILAS_BASE = [
    # fecha, clima, temp, act, sueño, dieta, rig, dolor, infl, fat, animo
    ("2025-01-01", "Soleado", 28.0, 1, "Horrible", "Inflamatoria", 1, 2, 3, 4, "Feliz"),
    ("2025-01-02", "Lluvioso", 27.0, 0, "Malo", "Balanceada", 2, 2, 2, 2, "Neutral"),
    ("2025-01-03", "Húmedo", 26.5, 1, "Ok", "Antiinflamatoria", 4, 4, 4, 4, "Triste"),
    ("2025-01-04", "Nublado", 29.0, 0, "Bueno", "Balanceada", 0, 1, 0, 3, "Estresado"),
    ("2025-01-05", "Seco", 30.0, 1, "Excelente", "Inflamatoria", 5, 5, 5, 5, "Irritable"),
]
COLUMNAS = [
    "fecha", "clima", "temperatura_C", "actividad_fisica", "sueño", "dieta_tipo",
    "rigidez_score", "dolor_score", "inflamacion_score", "fatiga_score", "estado_animo",
]


@pytest.fixture
def csv_pequeno(tmp_path):
    ruta = tmp_path / "registros.csv"
    pd.DataFrame(FILAS_BASE, columns=COLUMNAS).to_csv(ruta, index=False)
    return ruta


def _escribir(tmp_path, df, nombre="datos.csv"):
    ruta = tmp_path / nombre
    df.to_csv(ruta, index=False)
    return ruta


def test_devuelve_tres_objetos(csv_pequeno):
    df, df_num, matriz = cargar_y_procesar(csv_pequeno)
    assert isinstance(df, pd.DataFrame)
    assert isinstance(df_num, pd.DataFrame)
    assert isinstance(matriz, pd.DataFrame)
    assert len(df) == len(FILAS_BASE)


def test_fecha_convertida_a_datetime(csv_pequeno):
    df, _, _ = cargar_y_procesar(csv_pequeno)
    assert pd.api.types.is_datetime64_any_dtype(df["fecha"])


def test_mapeo_sueno(csv_pequeno):
    df, _, _ = cargar_y_procesar(csv_pequeno)
    assert df["sueno_score"].tolist() == [1, 2, 3, 4, 5]


def test_mapeo_dieta(csv_pequeno):
    df, _, _ = cargar_y_procesar(csv_pequeno)
    assert df["dieta_score"].tolist() == [0, 1, 2, 1, 0]


def test_mapeo_estado_animo(csv_pequeno):
    df, _, _ = cargar_y_procesar(csv_pequeno)
    assert df["estado_animo_score"].tolist() == [1, 4, 9, 5, 7]


def test_categoria_desconocida_queda_nan(tmp_path):
    df_in = pd.DataFrame(FILAS_BASE, columns=COLUMNAS)
    df_in.loc[0, "sueño"] = "Regular"
    df_in.loc[1, "dieta_tipo"] = "Vegana"
    df, _, _ = cargar_y_procesar(_escribir(tmp_path, df_in))
    assert np.isnan(df.loc[0, "sueno_score"])
    assert np.isnan(df.loc[1, "dieta_score"])
    assert df["sueno_score"].dtype.kind == "f"


def test_clima_adverso(csv_pequeno):
    df, _, _ = cargar_y_procesar(csv_pequeno)
    # Solo Lluvioso y Húmedo cuentan como clima adverso
    assert df["clima_adverso"].tolist() == [0, 1, 1, 0, 0]


def test_isa_es_media_de_cuatro_sintomas(csv_pequeno):
    df, _, _ = cargar_y_procesar(csv_pequeno)
    esperado = [(1 + 2 + 3 + 4) / 4, 2.0, 4.0, (0 + 1 + 0 + 3) / 4, 5.0]
    assert df["ISA"].tolist() == pytest.approx(esperado)


def test_columnas_opcionales_faltantes_se_toleran(tmp_path):
    df_in = pd.DataFrame(FILAS_BASE, columns=COLUMNAS).drop(
        columns=["temperatura_C", "actividad_fisica"]
    )
    _, df_num, matriz = cargar_y_procesar(_escribir(tmp_path, df_in))
    assert "temperatura_C" not in df_num.columns
    assert "actividad_fisica" not in df_num.columns
    assert "ISA" in df_num.columns
    assert list(matriz.columns) == list(df_num.columns)


def test_sintoma_faltante_lanza_keyerror(tmp_path):
    # Documenta el comportamiento actual: los síntomas son obligatorios
    df_in = pd.DataFrame(FILAS_BASE, columns=COLUMNAS).drop(columns=["fatiga_score"])
    with pytest.raises(KeyError):
        cargar_y_procesar(_escribir(tmp_path, df_in))


def test_df_numerico_solo_columnas_numericas(csv_pequeno):
    _, df_num, _ = cargar_y_procesar(csv_pequeno)
    assert all(pd.api.types.is_numeric_dtype(t) for t in df_num.dtypes)
    assert len(df_num.columns) == 11


def test_matriz_simetrica_con_diagonal_uno(csv_pequeno):
    _, _, matriz = cargar_y_procesar(csv_pequeno)
    assert matriz.shape[0] == matriz.shape[1]
    np.testing.assert_allclose(matriz.values, matriz.values.T, atol=1e-12)
    np.testing.assert_allclose(np.diag(matriz.values), 1.0)


@pytest.mark.skipif(not DATASET_REAL.exists(), reason="dataset no disponible")
def test_integracion_dataset_real():
    df, df_num, matriz = cargar_y_procesar(DATASET_REAL)
    assert len(df) == 180
    assert df["ISA"].notna().all()
    assert df["sueno_score"].notna().all()
    assert df["dieta_score"].notna().all()
    assert df["estado_animo_score"].notna().all()
    assert matriz.loc["dolor_score", "rigidez_score"] > 0.8
    assert matriz.loc["dolor_score", "ISA"] > 0.8
