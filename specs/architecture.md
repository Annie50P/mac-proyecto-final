# Arquitectura

## Versión original (octubre 2025): notebooks + script
```mermaid
flowchart LR
    NB1[01_Simulacion_Dataset.ipynb<br/>numpy/pandas] -->|escribe| CSV[(dataset_clinico_180dias.csv)]
    CSV --> NB3[03_Analisis_Correlaciones.ipynb<br/>pandas + scipy.ttest_ind]
    NB2[02 / 04 / 05 .ipynb<br/>archivos vacíos]:::pend
    INT[Interfaz/Int.py<br/>prototipo Tkinter] --> UJ[(usuarios.json)]
    classDef pend stroke-dasharray: 5 5
```
Cada paso vivía en un notebook o en un script separado. No había integración, pruebas ni versiones fijas de dependencias.

## Versión final (v1.2.0): aplicación modular por capas
![Arquitectura final](../docs/arquitectura.png)

Fuente editable: [`docs/arquitectura.drawio`](../docs/arquitectura.drawio) (se abre en app.diagrams.net).

```mermaid
flowchart TB
    subgraph GUI["Presentación: Tkinter (Interfaz/)"]
        L[app.py<br/>Login + registro en la misma ventana] --> P[Ventana principal<br/>menu.py: menú lateral]
        P --> RD[tab_registro.py<br/>Registro Diario + feedback]
        P --> AE[tabs_analisis.py<br/>Promedios · correlaciones · prueba t]
        P --> VZ[tabs_visualizaciones.py<br/>Promedios en barras]
        P --> SM[tabs_simulacion.py<br/>Genera y analiza un dataset]
        P --> RP[tabs_reportes.py<br/>Reporte Visual con explicaciones]
        P --> PF[tab_perfil.py<br/>Mi Perfil]
        P --> MR[tab_resumen.py<br/>Mi resumen + PDF]
        P --> HI[tab_historial.py<br/>Mis registros]
        T[ui/tema.py<br/>colores, fuentes, botones] -.estilo.-> GUI
    end
    subgraph AN["Análisis: pandas / scipy"]
        ST[analysis/stats.py<br/>procesar_dataframe<br/>cargar_y_procesar_csv]
    end
    subgraph DAT["Datos"]
        SIM[data/simulate.py<br/>generar_dataset_simulado]
        UJ[(data/usuarios.json)]
        UC[(data/&lt;usuario&gt;_registros.csv)]
    end
    L <--> UJ
    PF --> UJ
    RD -->|append| UC
    AE & RP & MR --> ST
    MR --> INS[analysis/insights.py<br/>analysis/reporte_pdf.py]
    HI -->|lee| UC
    ST --> UC
    VZ -->|lee| UC
    SM --> SIM --> ST
```
El usuario que inicia sesión se guarda en `Interfaz/state.py`, y cada pestaña analiza **sus propios registros**. Las gráficas se crean con `matplotlib.figure.Figure` y se incrustan con `FigureCanvasTkAgg`, así que se dibujan dentro del panel y no abren ventanas aparte.

## Flujo de desarrollo
```mermaid
flowchart LR
    DEV[Equipo + agentes de IA<br/>Claude Code] -->|rama feat/*| GH[GitHub<br/>Annie50P/mac-proyecto-final]
    GH -->|push / PR| CI[GitHub Actions ci.yml<br/>pytest en Python 3.10 y 3.12]
    CI -->|verde| REV[Revisión humana del PR]
    REV --> MAIN[main]
```
Los agentes de IA trabajaron en paralelo con roles separados (pruebas/CI y documentación/arquitectura). Todo cambio pasa por revisión humana antes de llegar a `main`. Detalle en `AI_DEVELOPMENT_LOG.md`.

## Componentes
| Componente | Responsabilidad |
|---|---|
| `main.py` | Punto de entrada: solo llama a `Interfaz.app.abrir_ventana_login()` |
| `Interfaz/app.py` | Login, registro de cuenta (en la misma ventana), ventana principal con encabezado y menú. Carga y guarda `data/usuarios.json` |
| `Interfaz/menu.py` | Menú lateral con 6 opciones y la opción activa resaltada |
| `Interfaz/state.py` | Usuario actual y rutas a `data/` |
| `Interfaz/tab_*.py`, `Interfaz/tabs_*.py` | Una pestaña por módulo: registro diario, análisis, visualizaciones, simulación, reporte y perfil |
| `analysis/stats.py` | Función pura y testeable: variables derivadas, ISA, matriz de Pearson, prueba t de Welch (dolor en clima adverso vs normal) y correlación sueño (T-1) vs fatiga (T) |
| `analysis/insights.py` | Convierte las comparaciones entre grupos de días en hallazgos en lenguaje simple (solo con ≥ 5 días por grupo) y calcula la tendencia mensual del ISA |
| `analysis/reporte_pdf.py` | Genera el PDF de 2 páginas para la consulta, solo con matplotlib |
| `Interfaz/tab_resumen.py`, `Interfaz/tab_historial.py` | Pantallas Mi resumen (inicio) y Mis registros |
| `data/simulate.py` | Genera un dataset clínico sintético reproducible (semilla), con clima estacional de Panamá |
| `ui/tema.py` | Paleta, fuentes y componentes visuales (`Boton`, `Entrada`, `Etiqueta`) |
| `analisis_datos/`, `ui/analisis`, `ui/visualizacion`, `notebooks/`, `usuarios/` | Versión anterior. La app ya no los usa; se conservan con sus pruebas como referencia (KI-15) |

## Decisiones
- **Tkinter**: viene con Python, no requiere servidor y se distribuye fácil en un curso.
- **Archivos JSON/CSV en lugar de una base de datos**: el alcance es de un solo usuario local. El CSV del usuario tiene el mismo esquema que el dataset simulado, así que el mismo `procesar_dataframe` analiza ambos.
- **Una pestaña por archivo**: cada módulo prometido vive en su propio archivo de `Interfaz/`, lo que permite trabajar y revisar cada uno por separado.
- **Análisis separado de la GUI**: `analysis/stats.py` y `data/simulate.py` no importan Tkinter, por eso se prueban con pytest sin pantalla.
- **Figuras fuera de `pyplot`**: con `plt.subplots()` macOS abría una ventana por gráfica; con `Figure` solo se dibujan en el panel.
