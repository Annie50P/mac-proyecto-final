# Criterios de aceptación

Leyenda: **[AUTO]** cubierto por `tests/test_correlaciones.py` (pytest, corre en CI) · **[MANUAL]** se verifica a mano en la GUI · **[PENDIENTE]** no implementado.

## RF01 – Simulación
- **AC-01.1 [AUTO]** *Given* `notebooks/dataset_clinico_180dias.csv`, *when* se procesa con `cargar_y_procesar`, *then* tiene 180 filas, ISA y todos los scores derivados sin nulos, y dolor correlaciona > 0.8 con rigidez y con ISA (`test_integracion_dataset_real`).
- **AC-01.2 [MANUAL]** *Given* el notebook 01, *when* se ejecuta completo, *then* regenera el mismo CSV (semilla 42).
- **AC-01.3 [PENDIENTE]** *Given* la opción "Simulación Dataset" del menú, *when* se hace clic, *then* debería generar el dataset. Hoy muestra un panel vacío.

## RF02 – Registro y feedback
- **AC-02.1 [MANUAL]** *Given* un usuario conectado, *when* llena los 10 campos y pulsa "Guardar y Analizar Registro", *then* se agrega una fila a `usuarios/datos/<usuario>_registros.csv` y aparece el mensaje de feedback.
- **AC-02.2 [MANUAL]** *Given* algún campo en "-- Seleccionar --" o la temperatura vacía, *when* guarda, *then* aparece "Por favor, complete todos los campos." y no se escribe nada (BR-15).
- **AC-02.3 [MANUAL]** *Given* la temperatura "abc", *when* guarda, *then* aparece "La temperatura debe ser un número válido." (BR-16).
- **AC-02.4 [MANUAL]** *Given* dolor = 4, *when* guarda, *then* el feedback incluye el mensaje de síntomas elevados (BR-09). Equivalente para BR-10…BR-13.
- **AC-02.5 [MANUAL]** *Given* credenciales inválidas, *when* pulsa "Ingresar", *then* aparece "Usuario o contraseña incorrectos" (BR-18).
- **AC-02.6 [MANUAL]** *Given* un usuario ya existente, *when* intenta registrarse con ese nombre, *then* aparece "El nombre de usuario ya existe." (BR-19).
- **AC-02.7 [PENDIENTE de automatizar]** `generar_mensaje_retroalimentacion` es una función pura, pero no se puede probar con pytest porque `main.py` abre la GUI al importarse (KI-05).

## RF03 – Análisis estadístico
- **AC-03.1 [AUTO]** *Given* un CSV válido, *when* se procesa, *then* `fecha` es datetime y se devuelven 3 objetos (`test_devuelve_tres_objetos`, `test_fecha_convertida_a_datetime`).
- **AC-03.2 [AUTO]** Mapeos de sueño, dieta y ánimo según BR-02…BR-04 (`test_mapeo_sueno`, `test_mapeo_dieta`, `test_mapeo_estado_animo`).
- **AC-03.3 [AUTO]** Una categoría desconocida queda NaN (`test_categoria_desconocida_queda_nan`).
- **AC-03.4 [AUTO]** `clima_adverso` según BR-01 (`test_clima_adverso`).
- **AC-03.5 [AUTO]** ISA = media de los 4 síntomas, y `KeyError` si falta uno (`test_isa_es_media_de_cuatro_sintomas`, `test_sintoma_faltante_lanza_keyerror`).
- **AC-03.6 [AUTO]** Las columnas opcionales faltantes se toleran y `df_numerico` es solo numérico (`test_columnas_opcionales_faltantes_se_toleran`, `test_df_numerico_solo_columnas_numericas`).
- **AC-03.7 [AUTO]** La matriz es simétrica con diagonal 1 (`test_matriz_simetrica_con_diagonal_uno`).
- **AC-03.8 [PENDIENTE]** Prueba t de Student en la app. Hoy solo está en el notebook 03; `ttest_ind` se importa en `correlaciones.py` pero no se usa.

## RF04 – Visualización
- **AC-04.1 [MANUAL]** *Given* el panel "Análisis Estadístico", *when* se elige "Mapa de Correlaciones", *then* se ve el heatmap anotado.
- **AC-04.2 [MANUAL]** *Given* "Visualizaciones", *when* se elige Estrés vs Dolor, Clima vs Rigidez o Ejercicio vs ISA, *then* se ve la gráfica.
- **AC-04.3 [MANUAL, hoy falla]** Distribución del Dolor, Tendencia ISA, Sueño vs Fatiga y Dieta vs Fatiga muestran el texto "Error al generar la gráfica" (KI-01).
- **AC-04.4 [PENDIENTE]** No hay pruebas automatizadas de las funciones de graficado (podrían probarse con el backend `Agg`).
