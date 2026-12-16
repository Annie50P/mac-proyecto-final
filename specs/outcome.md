# Outcome — MAC (Motor de Análisis de Correlación para Artritis Reumatoide)

## Problema
Los pacientes con Artritis Reumatoide (AR) viven brotes de dolor, rigidez y fatiga que dependen de factores cotidianos (clima, dieta, sueño, estrés, actividad física). Sin un registro estructurado, ni el paciente ni el reumatólogo pueden distinguir qué factores acompañan a los días malos. La consulta se basa en recuerdos imprecisos.

## Usuarios
| Usuario | Necesidad | Cómo la atiende MAC |
|---|---|---|
| **Paciente con AR** | Registrar síntomas en menos de un minuto y recibir orientación inmediata | Login, "Registro Diario" con listas cerradas y mensaje de retroalimentación al guardar |
| **Reumatólogo** | Ver tendencias y correlaciones para ajustar el tratamiento | "Análisis Estadístico", "Visualizaciones" y "Reporte Visual" con explicaciones en lenguaje simple |

MAC **no diagnostica ni receta**: muestra asociaciones. Correlación no es causalidad (el aviso aparece en el login).

## Resultado esperado
Una aplicación de escritorio (Python + Tkinter) con 7 módulos:
1. **Usuarios**: login y registro de cuenta en la misma ventana (`Interfaz/app.py`).
2. **Perfil**: ver y actualizar datos (`Interfaz/tab_perfil.py`).
3. **Registro diario** con feedback inmediato (RF02, `Interfaz/tab_registro.py`).
4. **Análisis estadístico**: promedios, Pearson, prueba t, sueño vs fatiga e ISA (RF03, `analysis/stats.py`, `Interfaz/tabs_analisis.py`).
5. **Visualizaciones** (RF04, `Interfaz/tabs_visualizaciones.py`).
6. **Reporte Visual** con 8 gráficas y explicaciones (RF04, `Interfaz/tabs_reportes.py`).
7. **Simulación** de un dataset clínico desde la app (RF01, `data/simulate.py`, `Interfaz/tabs_simulacion.py`).

## Métricas de éxito
| Métrica | Meta | Estado (v1.2.0) |
|---|---|---|
| Dataset simulado | 90–180 días, sin nulos | Se generan de 30 a 3650 días desde la app; 180 por defecto |
| Tiempo de registro diario | < 60 s, 10 campos | 10 listas cerradas + 1 campo numérico |
| Feedback | 100 % de los registros válidos reciben mensaje | Sí (`generar_mensaje_retroalimentacion`) |
| Correlaciones clínicas coherentes | Dieta antiinflamatoria (−), buen ánimo (−) y clima adverso (+) frente al dolor | Simulación de 180 días: dieta −0.30, ánimo −0.67, clima adverso +0.18; prueba t p = 0.013 |
| Pruebas automatizadas | Pasan en CI con Python 3.10 y 3.12 | 28 pruebas en `tests/` + `.github/workflows/ci.yml` |
| Gráficas sin error | 8/8 en Reporte y Simulación | 8/8, dentro del panel |

## Fuera de alcance (pendiente)
- Contraseñas con hash (KI-02, issue #6).
- Exportar el reporte a PDF para llevarlo a la consulta.
- Pruebas automatizadas de la GUI (KI-10).
