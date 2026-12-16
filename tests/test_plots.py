"""Regresión KI-01: todas las gráficas registradas deben dibujarse con el df completo."""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import pytest  # noqa: E402

from analisis_datos.correlaciones import cargar_y_procesar  # noqa: E402
from ui.analisis import PLOTS_ANALISIS  # noqa: E402
from ui.visualizacion import PLOTS_VISUALIZACION  # noqa: E402

TODAS = {**PLOTS_ANALISIS, **PLOTS_VISUALIZACION}


@pytest.fixture(scope="module")
def df():
    df, _, _ = cargar_y_procesar(Path(__file__).resolve().parent.parent / "notebooks" / "dataset_clinico_180dias.csv")
    return df


@pytest.mark.parametrize("nombre", sorted(TODAS))
def test_grafica_se_dibuja_sin_error(df, nombre):
    fig, ax = plt.subplots()
    try:
        TODAS[nombre](ax, df)
    finally:
        plt.close(fig)
