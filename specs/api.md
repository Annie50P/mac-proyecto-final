# API interna

## API actual (v1.2.0)

### `analysis.stats`
```python
procesar_dataframe(df: pd.DataFrame) -> tuple[df, df_num, matriz, info_t, corr_sueno_fatiga] | None
cargar_y_procesar_csv(ruta_csv: str) -> mismo resultado | None
```
- `info_t = {"t_stat": float, "p_val": float}`: prueba t de Welch del dolor, clima adverso vs normal (BR-24).
- `corr_sueno_fatiga: float`: sueño (T-1) vs fatiga (T) (BR-25).
- Devuelve `None` si no quedan filas válidas o si ocurre un error (KI-11). **Modifica el `df` recibido**; pasar `df.copy()` si se quiere conservar.

### `analysis.insights`
```python
generar_hallazgos(df, p_clima=1.0) -> list[dict]   # claves: clave, titulo, cifra, texto, tono, efecto
tendencia_mensual(df) -> float | None             # % de cambio del ISA, 30 días vs 30 anteriores
```

### `analysis.reporte_pdf`
```python
generar_pdf(ruta, paciente, df, matriz, hallazgos, p_clima, corr_sf) -> ruta
```

### `data.simulate`
```python
generar_dataset_simulado(dias=180, semilla=42, guardar_csv=False, ruta_csv=None) -> pd.DataFrame
```
Mismas columnas que `data/<usuario>_registros.csv`. Requiere `dias >= 20` (KI-14).

### `Interfaz`
| Función | Qué hace |
|---|---|
| `app.abrir_ventana_login()` | Abre el login (punto de entrada que llama `main.py`) |
| `app.mostrar_formulario_registro(contenedor, al_volver)` | Dibuja el registro de cuenta dentro del panel del login |
| `app.abrir_ventana_principal()` | Encabezado, menú lateral y panel de contenido |
| `menu.construir_menu(panel, menu_lateral)` | Crea las 6 opciones del menú |
| `mostrar_*(panel_contenedor)` | Cada pestaña limpia el panel y dibuja su contenido: `mostrar_registro_diario`, `mostrar_analisis_estadistico`, `mostrar_visualizaciones`, `mostrar_simulacion_dataset`, `mostrar_reportes`, `mostrar_perfil` |
| `state.set_usuario_actual(nombre)`, `get_usuario_actual()`, `ruta_csv_actual()`, `ruta_usuarios_json()` | Usuario conectado y rutas de `data/` |

---

## API de la versión anterior (la app ya no la usa, KI-15)

MAC **no expone una API HTTP**: es una aplicación de escritorio. Este documento describe la API entre módulos de Python.

## `analisis_datos.correlaciones`
```python
cargar_y_procesar(ruta_csv: str) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]
```
| | Descripción |
|---|---|
| Entrada | Ruta a un CSV con el esquema de `data-model.md` §1 o §4. Columnas obligatorias: `fecha`, `clima`, `sueño`, `dieta_tipo`, `estado_animo` y los 4 scores de síntomas |
| Salida 1 `df` | DataFrame completo, con `fecha` como datetime y las variables derivadas (BR-01…BR-06) |
| Salida 2 `df_numerico` | Copia con solo las columnas numéricas de análisis que existan |
| Salida 3 `matriz_correlacion` | Matriz de Pearson cuadrada y simétrica, con diagonal 1 |
| Errores | `FileNotFoundError` si no existe el archivo. `KeyError` si falta una columna obligatoria |

## `ui.plotframe.PlotFrame(tk.Frame)`
```python
PlotFrame(master, plot_func=None, plot_args=None, plot_kwargs=None, **frame_opts)
.set_plot(plot_func, *args, **kwargs)  # cambia la función y redibuja
.draw_plot()                           # ax.clear() + plot_func(ax, *args, **kwargs); si falla, escribe el error en el eje
.clear_plot()
```

## Contrato de las gráficas
Toda función de graficado cumple:
```python
def plot_x(ax: matplotlib.axes.Axes, df: pd.DataFrame) -> None
```
Dibuja sobre `ax`, no crea figuras y no devuelve nada. Se registra en un diccionario `{"Nombre visible": funcion}`. El menú (`crear_menu_graficas` en `main.py`) se arma con las claves del diccionario.

**Importante:** `main.py` le pasa a las gráficas `df_numerico`, no `df`. Las gráficas que necesitan `fecha` o `dieta_tipo` fallan (KI-01).

### `ui.analisis.PLOTS_ANALISIS`
| Clave | Función | Tipo | Columnas que usa | ¿Funciona con `df_numerico`? |
|---|---|---|---|---|
| Distribucion del Dolor | `plot_dolor_tiempo` | barras por fecha | fecha, dolor_score | No (falta `fecha`) |
| Mapa de Correlaciones | `plot_heatmap_correlaciones` | heatmap seaborn | 9 columnas numéricas | Sí |

### `ui.visualizacion.PLOTS_VISUALIZACION`
| Clave | Función | Tipo | Columnas que usa | ¿Funciona con `df_numerico`? |
|---|---|---|---|---|
| Tendencia Mensual (ISA) | `plot_tendencia_isa` | barras, media mensual | fecha, ISA | No |
| Sueno vs Fatiga | `plot_sueno_vs_fatiga` | dispersión, sueño T−1 vs fatiga T | fecha, sueno_score, fatiga_score | No |
| Estres vs Dolor | `plot_estres_vs_dolor` | dispersión | estado_animo_score, dolor_score | Sí |
| Dieta vs Fatiga | `plot_dieta_vs_fatiga` | boxplot | dieta_tipo, fatiga_score | No (falta `dieta_tipo`) |
| Clima vs Rigidez | `plot_clima_vs_rigidez` | dispersión | temperatura_C, rigidez_score | Sí |
| Ejercicio vs ISA | `plot_ejercicio_vs_isa` | boxplot | actividad_fisica, ISA | Sí |

`ui/visualizacion/plot_fatiga.py` está vacío y no se registra.

## Funciones públicas de `main.py`
| Función | Entrada → salida / efecto |
|---|---|
| `cargar_usuarios() -> dict` | Lee `usuarios.json` o devuelve una copia de los usuarios predeterminados |
| `guardar_usuarios() -> None` | Escribe `USUARIOS_REGISTRADOS` en JSON (UTF-8, indent 4) |
| `generar_mensaje_retroalimentacion(datos: dict) -> str` | `datos` con las claves dolor, fatiga, clima, dieta, sueno, actividad. Devuelve los mensajes unidos con `"\n\n- "` (BR-09…BR-14) |
| `obtener_fecha_actual_espanol() -> str` | Ej. "Miércoles 16 de Diciembre, 2026" |
| `mostrar_registro_diario / mostrar_analisis_estadistico / mostrar_visualizacion(panel)` | Redibujan el panel derecho |
| `crear_menu_graficas(panel, plots_dict, titulo, ruta_datos)` | Combobox + `PlotFrame` sobre `cargar_y_procesar(ruta_datos)` |
| `abrir_ventana_login() / abrir_ventana_principal() / abrir_ventana_registro(...) / cerrar_sesion(ventana)` | Navegación entre ventanas |

Nota: `main.py` ejecuta `abrir_ventana_login()` al importarse (no tiene `if __name__ == "__main__"`), así que no se puede importar en pruebas sin abrir la GUI.
