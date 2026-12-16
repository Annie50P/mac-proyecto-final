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

## Versión final (Proyecto Final): aplicación por capas
```mermaid
flowchart TB
    subgraph GUI["Presentación: Tkinter (main.py)"]
        L[Login / Registro] --> P[Ventana principal<br/>menú lateral]
        P --> RD[Registro Diario]
        P --> AE[Análisis Estadístico]
        P --> VZ[Visualizaciones]
        P --> PF[Mi Perfil]
    end
    subgraph AN["Análisis: pandas / scipy"]
        CP[analisis_datos/correlaciones.py<br/>cargar_y_procesar]
    end
    subgraph PER["Persistencia: archivos locales"]
        UJ[(usuarios/usuarios.json)]
        UC[(usuarios/datos/&lt;usuario&gt;_registros.csv)]
        DS[(notebooks/dataset_clinico_180dias.csv)]
    end
    subgraph VIS["Visualización: matplotlib / seaborn"]
        PFR[ui/plotframe.py PlotFrame<br/>FigureCanvasTkAgg]
        PA[ui/analisis PLOTS_ANALISIS]
        PV[ui/visualizacion PLOTS_VISUALIZACION]
    end
    L <--> UJ
    PF --> UJ
    RD -->|append| UC
    AE & VZ --> CP
    CP --> DS
    AE --> PA --> PFR
    VZ --> PV --> PFR
```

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
| `main.py` | Punto de entrada. Login, registro de usuarios, perfil, formulario diario, feedback y menú de gráficas. Mantiene el estado global (`usuario_actual`, `USUARIOS_REGISTRADOS`) |
| `analisis_datos/correlaciones.py` | Única función pura y testeable: lee el CSV, deriva variables y devuelve `(df, df_numerico, matriz_correlacion)` |
| `ui/plotframe.py` | Contenedor reutilizable que incrusta una figura matplotlib en un `tk.Frame`. Si la función de graficado falla, muestra el error dentro del eje |
| `ui/analisis`, `ui/visualizacion` | Funciones `plot_x(ax, df)` registradas en diccionarios nombre → función |
| `notebooks/` | Generación del dataset (01) y exploración (03) |
| `Interfaz/Int.py`, `plotframe.py` (raíz) | Prototipos anteriores. `main.py` no los usa |

## Decisiones
- **Tkinter**: viene con Python, no requiere servidor y se distribuye fácil en un curso.
- **Archivos JSON/CSV en lugar de una base de datos**: el alcance es de un solo usuario local. El CSV del usuario tiene el mismo esquema que el dataset para reutilizar `cargar_y_procesar`.
- **Registro de plots en diccionarios**: el menú se construye solo con `plots_dict.keys()`. Para agregar una gráfica basta con registrar la función.
- **Análisis separado de la GUI**: permite probar `correlaciones.py` con pytest sin pantalla. Las pruebas de GUI quedan pendientes.
