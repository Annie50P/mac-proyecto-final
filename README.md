#  MAC – Motor de Análisis de Correlación para Artritis Reumatoide

##  Descripción General

El **Motor de Análisis de Correlación (MAC)** es un sistema desarrollado en **Python y Jupyter Notebook** diseñado para **simular, registrar y analizar datos clínicos** de pacientes con **Artritis Reumatoide (AR)**.  

Su objetivo principal es **identificar correlaciones** entre los síntomas del paciente (dolor, rigidez, fatiga, humor, sueño) y diversos factores **ambientales y de estilo de vida** (clima, dieta, estrés, actividad física, medicación).

El proyecto utiliza un enfoque cuantitativo y visual, brindando **retroalimentación personalizada** y generando **gráficas clínicas interpretables** tanto para el paciente como para el reumatólogo.

---

##  Objetivos

###  Objetivo General
Desarrollar un sistema funcional en Python que:
- Simule datos clínicos realistas de 90 a 180 días.
- Permita el **registro diario de síntomas** con feedback inmediato.
- Analice correlaciones estadísticas entre factores y dolor.
- Visualice resultados clínicamente relevantes mediante gráficos.

###  Objetivos Específicos
1. **RF01 – Simulación:** Generar un dataset de 90–180 días con patrones realistas (dieta, clima, síntomas).
2. **RF02 – Registro y Feedback:** Permitir agregar registros diarios con retroalimentación inmediata.
3. **RF03 – Análisis Estadístico:** Calcular correlaciones y realizar pruebas t de Student.
4. **RF04 – Visualización:** Generar gráficos clínicos interpretativos (histogramas, dispersión, boxplots, heatmaps).

---

## Funcionalidades actuales
- **Mi resumen** (pantalla de inicio): tendencia del mes y hasta 4 hallazgos en lenguaje simple (por ejemplo, "después de dormir bien tu fatiga baja 62 %"), con un botón que genera un **PDF de 2 páginas para el médico**.
- **Usuarios**: login y registro de cuenta en la misma ventana (`data/usuarios.json`).
- **Mi Perfil**: ver y actualizar los datos personales.
- **Registro diario** de síntomas (rigidez, dolor, inflamación y fatiga de 0 a 5; ánimo, sueño, dieta, clima, temperatura y actividad física) con **retroalimentación** inmediata en un diálogo con consejos. Cada registro se guarda en `data/<usuario>_registros.csv`.
- **Análisis estadístico**: promedios de síntomas, correlaciones de Pearson con el dolor, **prueba t** (dolor con clima adverso vs normal), sueño del día anterior vs fatiga e ISA.
- **Mis registros**: tabla con todos los días registrados; resalta los días de dolor alto y los días buenos.
- **Visualizaciones**: indicadores con la tendencia contra los 30 días previos, promedios por síntoma y evolución de los últimos 30 días.
- **Reporte Visual**: 8 gráficas con explicaciones en lenguaje simple para llevar a la consulta.
- **Simulación**: genera y analiza un dataset clínico de 30 a 3650 días desde la app.

> MAC **no diagnostica ni receta**: muestra asociaciones entre factores y síntomas. Correlación ≠ causalidad.

Las limitaciones conocidas (por ejemplo, las contraseñas en texto plano) están en [specs/known-issues.md](specs/known-issues.md).

---

## Instalación
Requiere **Python 3.9 o superior**.

```bash
git clone https://github.com/Annie50P/mac-proyecto-final.git
cd mac-proyecto-final
python3 -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt    # para desarrollo: pip install -r requirements-dev.txt
```

> **Tkinter** viene incluido con Python (no se instala con pip). En macOS con Python de Homebrew hay que instalarlo aparte: `brew install python-tk`. En Debian/Ubuntu: `sudo apt install python3-tk`.

## Cómo ejecutar
```bash
python main.py
```
Para la demo, el login trae precargado el usuario `andres` / `1234`, que tiene 90 días de registros simulados. También puedes crear una cuenta con "¿No tienes cuenta? Regístrate aquí".

## Pruebas
```bash
pip install -r requirements-dev.txt
pytest
```
Las 33 pruebas de `tests/` cubren la simulación y la estadística de la app (`test_stats_simulacion.py`, 7 pruebas), los hallazgos y el PDF (`test_insights.py`, 5 pruebas), además de la capa de análisis y las gráficas de la versión anterior (21 pruebas). GitHub Actions (`.github/workflows/ci.yml`) las ejecuta en cada push y PR con Python 3.10 y 3.12.

## Arquitectura
![Arquitectura final](docs/arquitectura.png)

Detalle en [specs/architecture.md](specs/architecture.md). Fuente editable del diagrama: [docs/arquitectura.drawio](docs/arquitectura.drawio).

## Estructura del repositorio
```
main.py                     # Punto de entrada: abre el login
Interfaz/
  app.py                    # Login, registro de cuenta y ventana principal
  menu.py, state.py         # Menú lateral y usuario conectado
  tab_registro.py           # Registro diario + feedback
  tabs_analisis.py          # Promedios, correlaciones, prueba t
  tabs_visualizaciones.py
  tabs_simulacion.py        # Genera y analiza un dataset
  tabs_reportes.py          # Reporte Visual
  tab_perfil.py
  tab_resumen.py            # Mi resumen + PDF para el médico
  tab_historial.py          # Mis registros
analysis/stats.py           # procesar_dataframe(): variables, ISA, Pearson, prueba t
analysis/insights.py        # hallazgos en lenguaje simple y tendencia mensual
analysis/reporte_pdf.py     # PDF para la consulta (matplotlib)
data/
  simulate.py               # generar_dataset_simulado()
  usuarios.json             # usuarios de demostración
  <usuario>_registros.csv
ui/tema.py                  # colores, fuentes y botones
docs/                       # diagrama de arquitectura (png + drawio)
tests/                      # pytest
specs/                      # especificaciones del proyecto
analisis_datos/, ui/analisis, ui/visualizacion, notebooks/, usuarios/   # versión anterior (KI-15)
```

## Especificaciones (`specs/`)
| Documento | Contenido |
|---|---|
| [outcome.md](specs/outcome.md) | Problema, usuarios, resultado esperado y métricas |
| [architecture.md](specs/architecture.md) | Arquitectura original y final (con diagrama), flujo de desarrollo y decisiones |
| [data-model.md](specs/data-model.md) | Esquema del dataset, variables derivadas, JSON de usuarios y CSV por usuario |
| [business-rules.md](specs/business-rules.md) | Reglas BR-01…BR-28 (mapeos, ISA, feedback, validaciones, login) |
| [api.md](specs/api.md) | API interna de los módulos y contrato de las gráficas |
| [acceptance-criteria.md](specs/acceptance-criteria.md) | Criterios Given/When/Then por RF01–RF04 y cobertura |
| [known-issues.md](specs/known-issues.md) | Riesgos, deuda técnica y propuestas |

## Desarrollo asistido por IA
En el Proyecto Final se usaron agentes de IA (Claude Code) en paralelo para las pruebas, el CI y la documentación. Todo cambio pasó por revisión humana. El registro de prompts, decisiones y verificaciones está en [AI_DEVELOPMENT_LOG.md](AI_DEVELOPMENT_LOG.md). Los cambios por versión están en [CHANGELOG.md](CHANGELOG.md).

## Autora
Ana Aparicio ([Annie50P](https://github.com/Annie50P))
