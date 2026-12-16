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
- **Login, registro y perfil** de usuario (persistencia en `usuarios/usuarios.json`).
- **Registro diario** de síntomas (rigidez, dolor, inflamación y fatiga de 0 a 5; ánimo, sueño, dieta, clima, temperatura y actividad física) con **mensaje de retroalimentación** inmediato. Cada registro se guarda en `usuarios/datos/<usuario>_registros.csv`.
- **Análisis estadístico**: variables derivadas (clima adverso, scores de sueño, dieta y ánimo, ISA) y matriz de correlación de Pearson.
- **Visualizaciones** dentro de la ventana: heatmap de correlaciones, dispersión y boxplots.

Las limitaciones conocidas (por ejemplo, las contraseñas en texto plano y la prueba t sin implementar) están en [specs/known-issues.md](specs/known-issues.md).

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
Ejecútalo desde la raíz del repositorio, porque las rutas a `usuarios/` y `notebooks/` son relativas. Si no tienes un usuario, créalo con "¿No tienes cuenta? Regístrate aquí".

## Pruebas
```bash
pip install -r requirements-dev.txt
pytest                # o: pytest --cov=analisis_datos
```
Las 21 pruebas (`tests/`) cubren la capa de análisis (`analisis_datos/correlaciones.py`, 13 pruebas) y las 8 gráficas registradas (`tests/test_plots.py`). GitHub Actions (`.github/workflows/ci.yml`) las ejecuta en cada push y PR con Python 3.10 y 3.12.

## Estructura del repositorio
```
main.py                     # Punto de entrada: GUI Tkinter (login, registro diario, perfil, gráficas)
analisis_datos/
  correlaciones.py          # cargar_y_procesar(): variables derivadas + matriz de correlación
ui/
  plotframe.py              # PlotFrame: matplotlib incrustado en Tkinter
  analisis/                 # PLOTS_ANALISIS (dolor en el tiempo, heatmap)
  visualizacion/            # PLOTS_VISUALIZACION (ISA, sueño, estrés, dieta, clima, ejercicio)
notebooks/
  01_Simulacion_Dataset.ipynb   # RF01: genera dataset_clinico_180dias.csv
  03_Analisis_Correlaciones.ipynb
  dataset_clinico_180dias.csv
usuarios/
  usuarios.json             # perfiles de usuario
  datos/<usuario>_registros.csv
tests/                      # pytest
specs/                      # especificaciones del proyecto
Interfaz/Int.py, plotframe.py   # prototipos anteriores (no los usa main.py)
```

## Especificaciones (`specs/`)
| Documento | Contenido |
|---|---|
| [outcome.md](specs/outcome.md) | Problema, usuarios, resultado esperado y métricas |
| [architecture.md](specs/architecture.md) | Arquitectura original y final, flujo de desarrollo y decisiones |
| [data-model.md](specs/data-model.md) | Esquema del dataset, variables derivadas, JSON de usuarios y CSV por usuario |
| [business-rules.md](specs/business-rules.md) | Reglas BR-01…BR-22 (mapeos, ISA, feedback, validaciones, login) |
| [api.md](specs/api.md) | API interna de los módulos y contrato de las gráficas |
| [acceptance-criteria.md](specs/acceptance-criteria.md) | Criterios Given/When/Then por RF01–RF04 y cobertura |
| [known-issues.md](specs/known-issues.md) | Riesgos, deuda técnica y propuestas |

## Desarrollo asistido por IA
En el Proyecto Final se usaron agentes de IA (Claude Code) en paralelo para las pruebas, el CI y la documentación. Todo cambio pasó por revisión humana. El registro de prompts, decisiones y verificaciones está en [AI_DEVELOPMENT_LOG.md](AI_DEVELOPMENT_LOG.md). Los cambios por versión están en [CHANGELOG.md](CHANGELOG.md).

## Equipo
| Integrante (GitHub) | Aportes principales (según `git log`) |
|---|---|
| **Ana Aparicio** ([Annie50P](https://github.com/Annie50P)) | Simulación del dataset, transformación a valores numéricos y correlaciones; campos de registro, perfil, mensajes de retroalimentación, persistencia de usuarios y CSV por usuario; Proyecto Final |
| **ArlandBarrera** | Gráficas en ventanas (Tkinter + matplotlib), `PlotFrame`, lógica para mostrar gráficas, requirements |
| **gomezxm** | Interfaz base, registro en el login, cierre de sesión, campos del registro diario |
