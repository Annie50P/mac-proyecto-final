# Changelog

Todos los cambios relevantes de este proyecto se documentan aquí.
El formato sigue [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/) y el proyecto usa [Versionado Semántico](https://semver.org/lang/es/).

## [1.3.0] - 2026-12-16
### Added
- **Mi resumen** como pantalla de inicio: tendencia del mes y hallazgos en lenguaje simple (`analysis/insights.py`).
- **Reporte PDF para el médico**, de 2 páginas (`analysis/reporte_pdf.py`).
- **Mis registros**: tabla con todos los días registrados.
- `tests/test_insights.py`: 5 pruebas (33 en total).

### Changed
- Todas las pantallas usan el mismo diseño: encabezado, tarjetas, indicadores y barras (`ui/tema.py`).
- Registro diario con selector 0–5 por síntoma y retroalimentación en un diálogo propio, en lugar del cuadro del sistema.
- Usuario de demo `andres` con 180 días, que incluyen la temporada de lluvias.

## [1.2.0] - 2026-12-16
### Added
- Versión completa de la app (`Interfaz/`, `analysis/stats.py`, `data/simulate.py`): prueba t (dolor en clima adverso vs normal), correlación sueño del día anterior vs fatiga, promedios de síntomas, **Reporte Visual** con explicaciones, **Simulación de dataset** desde la app y aviso "correlación ≠ causalidad".
- "Visualizaciones" agregado al menú (el módulo existía pero no estaba enlazado).
- `tests/test_stats_simulacion.py`: 7 pruebas de simulación y estadística.

### Changed
- `main.py` ahora solo lanza `Interfaz.app`. El tema visual de la v1.1.0 se aplicó a todas las pestañas.
- El análisis usa los registros del usuario que inició sesión. El usuario de prueba `andres` trae 90 días simulados para la demo.

### Fixed
- Simulación y Reporte Visual ya no abren una ventana por cada gráfica (macOS).
- README, specs y modelo de datos actualizados a la estructura nueva; diagrama de arquitectura final en `docs/`.
- En esta versión la dieta antiinflamatoria y el buen ánimo se asocian con menos dolor (signo correcto; cierra el problema del issue #7 en la app).

## [1.1.0] - 2026-12-16
### Changed
- Interfaz moderna: paleta y tipografía nuevas (`ui/tema.py`), login en dos paneles con el registro de cuenta dentro de la misma ventana, encabezado y menú lateral con opción activa resaltada.
- Botones como etiquetas con hover: en macOS `tk.Button` ignora el color de fondo y el texto quedaba invisible.

### Fixed
- Los paneles de Análisis y Visualizaciones fallaban (`NameError: matriz_correlacion`) por un cambio de limpieza de la v1.0.0.
- La ventana principal usaba `attributes("-zoomed")`, que solo existe en Linux; en macOS y Windows ahora se maximiza con `state("zoomed")`.

## [1.0.0] - 2026-12-16
Proyecto Final (Tópicos Especiales II).

### Added
- Pruebas automatizadas con pytest para `analisis_datos/correlaciones.py` (`tests/`).
- CI con GitHub Actions (`.github/workflows/ci.yml`) en Python 3.10 y 3.12, con permisos de solo lectura.
- `requirements-dev.txt` (pytest, pytest-cov).
- `tests/test_plots.py`: prueba de regresión que dibuja las 8 gráficas.

### Fixed
- 4 de 8 gráficas fallaban en la GUI: ahora reciben el `df` completo en vez de `df_numerico` (KI-01).
- Especificaciones en `specs/`: outcome, architecture, data-model, business-rules, api, acceptance-criteria, known-issues.
- README con instalación, ejecución, pruebas, estructura, índice de specs y créditos; este CHANGELOG.
- `.gitignore` (`__pycache__/`, `*.pyc`, `.venv/`, `.pytest_cache/`, `.coverage`).

### Changed
- `requirements.txt` con versiones fijas (matplotlib, pandas, seaborn, scipy, numpy). Se quitó `tk`, que no se instala desde PyPI.
- Los mapeos de sueño, dieta y ánimo usan `Series.map` en lugar de `Series.replace`. Esto elimina el `FutureWarning` de downcasting de pandas, y una categoría desconocida queda como `NaN`.

### Removed
- Archivos `__pycache__/*.pyc` que estaban versionados.

## [0.1.0] - 2025-10-09
Versión inicial (SIC 2025), del 6 al 9 de octubre de 2025.

### Added
- Notebook de simulación clínica de 180 días y `dataset_clinico_180dias.csv`.
- Transformación a valores numéricos y análisis de correlaciones, después extraído a `analisis_datos/correlaciones.py`.
- Gráficas en ventanas Tkinter con matplotlib y `requirements.txt` inicial.
- Interfaz base, registro de usuarios desde el login, botón de cerrar sesión y campos del registro diario.
- Actualización de perfil, mensajes de retroalimentación, persistencia de usuarios en JSON y CSV de registros por usuario.
- Menús de gráficas con los registros `PLOTS_ANALISIS` y `PLOTS_VISUALIZACION`.

### Known issues
- Algunas gráficas no funcionan (reconocido en el commit `a562b17`). Ver `specs/known-issues.md`.
