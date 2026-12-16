# Changelog

Todos los cambios relevantes de este proyecto se documentan aquí.
El formato sigue [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/) y el proyecto usa [Versionado Semántico](https://semver.org/lang/es/).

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
- Notebook de simulación clínica de 180 días y `dataset_clinico_180dias.csv` (Annie50P).
- Transformación a valores numéricos y análisis de correlaciones, después extraído a `analisis_datos/correlaciones.py` (Annie50P).
- Gráficas en ventanas Tkinter con matplotlib y `requirements.txt` inicial (ArlandBarrera, PR #1).
- Interfaz base, registro de usuarios desde el login, botón de cerrar sesión y campos del registro diario (gomezxm).
- Actualización de perfil, mensajes de retroalimentación, persistencia de usuarios en JSON y CSV de registros por usuario (Annie50P).
- Menús de gráficas con los registros `PLOTS_ANALISIS` y `PLOTS_VISUALIZACION` (ArlandBarrera, PR #2).

### Known issues
- Algunas gráficas no funcionan (reconocido en el commit `a562b17`). Ver `specs/known-issues.md`.
