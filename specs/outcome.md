# Outcome — MAC (Motor de Análisis de Correlación para Artritis Reumatoide)

## Problema
Los pacientes con Artritis Reumatoide (AR) viven brotes de dolor, rigidez y fatiga que dependen de factores cotidianos (clima, dieta, sueño, estrés, actividad física). Sin un registro estructurado, ni el paciente ni el reumatólogo pueden distinguir qué factores acompañan a los días malos. La consulta se basa en recuerdos imprecisos.

## Usuarios
| Usuario | Necesidad | Cómo la atiende MAC hoy |
|---|---|---|
| **Paciente con AR** | Registrar síntomas en menos de un minuto y recibir orientación inmediata | Login, formulario "Registro Diario" con listas cerradas y mensaje de retroalimentación al guardar |
| **Reumatólogo** | Ver tendencias y correlaciones para ajustar el tratamiento | Paneles "Análisis Estadístico" y "Visualizaciones" con mapa de correlaciones, dispersión y boxplots |

## Resultado esperado
Una aplicación de escritorio (Python + Tkinter) que:
1. Simula un dataset clínico realista de 180 días (RF01, notebook `01_Simulacion_Dataset.ipynb`).
2. Permite el registro diario por usuario con feedback inmediato (RF02, `main.py`).
3. Calcula variables derivadas y la matriz de correlación de Pearson (RF03, `analisis_datos/correlaciones.py`).
4. Muestra gráficas clínicas dentro de la ventana (RF04, `ui/analisis`, `ui/visualizacion`).

## Métricas de éxito
| Métrica | Meta | Estado actual |
|---|---|---|
| Dataset simulado | 90–180 días, sin nulos | 180 filas (2025-01-01 a 2025-06-29) |
| Tiempo de registro diario | < 60 s, 10 campos | 10 listas cerradas + 1 campo numérico |
| Feedback | 100 % de los registros válidos reciben mensaje | Sí, en `generar_mensaje_retroalimentacion` |
| Correlaciones clínicas coherentes | Signo esperado en sueño (−) y clima adverso (+) frente al dolor | Sueño −0.38, clima adverso +0.21. Dieta +0.21, con el signo invertido (ver `known-issues.md`) |
| Pruebas automatizadas de la capa de análisis | Pasan en CI con Python 3.10 y 3.12 | `tests/test_correlaciones.py` (13 pruebas) + `tests/test_plots.py` (8) + `.github/workflows/ci.yml` |
| Gráficas que se renderizan sin error | 8/8 | 4 de 8 fallan hoy (ver `known-issues.md` KI-01) |

## Fuera de alcance (pendiente)
- La prueba t de Student (RF03) solo existe en el notebook 03; la app no la ejecuta.
- El menú "Simulación Dataset" de la GUI es un panel vacío.
- Los análisis de la GUI usan el dataset simulado, no los registros del usuario conectado.
