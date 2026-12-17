# Criterios de aceptación

Leyenda: **[AUTO]** cubierto por pytest en `tests/` (corre en CI) · **[MANUAL]** se verifica a mano en la GUI · **[PENDIENTE]** no implementado.

## RF01 – Simulación
- **AC-01.1 [AUTO]** *Given* `notebooks/dataset_clinico_180dias.csv`, *when* se procesa con `cargar_y_procesar`, *then* tiene 180 filas, ISA y todos los scores derivados sin nulos, y dolor correlaciona > 0.8 con rigidez y con ISA (`test_integracion_dataset_real`).
- **AC-01.2 [MANUAL]** *Given* el notebook 01, *when* se ejecuta completo, *then* regenera el mismo CSV (semilla 42).
- **AC-01.3 [AUTO + MANUAL]** *Given* la opción "Simulación Dataset", *when* se ingresan entre 30 y 3650 días y se pulsa "Generar y Analizar Dataset", *then* se generan ese número de días y se muestran 8 gráficas dentro del panel (`test_simulacion_genera_los_dias_pedidos`, `test_minimo_permitido_por_la_pantalla_funciona`).

## RF02 – Registro y feedback
- **AC-02.1 [MANUAL]** *Given* un usuario conectado, *when* llena los 10 campos y pulsa "Guardar y Analizar Registro", *then* se agrega una fila a `data/<usuario>_registros.csv` y aparece el mensaje de feedback.
- **AC-02.2 [MANUAL]** *Given* algún campo en "-- Seleccionar --" o la temperatura vacía, *when* guarda, *then* aparece "Por favor, complete todos los campos." y no se escribe nada (BR-15).
- **AC-02.3 [MANUAL]** *Given* la temperatura "abc", *when* guarda, *then* aparece "La temperatura debe ser un número válido." (BR-16).
- **AC-02.4 [MANUAL]** *Given* dolor = 4, *when* guarda, *then* el feedback incluye el mensaje de síntomas elevados (BR-09). Equivalente para BR-10…BR-13.
- **AC-02.5 [MANUAL]** *Given* credenciales inválidas, *when* pulsa "Ingresar", *then* aparece "Usuario o contraseña incorrectos" (BR-18).
- **AC-02.6 [MANUAL]** *Given* un usuario ya existente, *when* intenta registrarse con ese nombre, *then* aparece "El nombre de usuario ya existe." (BR-19).
- **AC-02.7 [PENDIENTE de automatizar]** `generar_mensaje_retroalimentacion` es una función pura, pero no se puede probar con pytest porque está dentro de `Interfaz/tab_registro.py`, que importa Tkinter (KI-10).

## RF03 – Análisis estadístico
- **AC-03.1 [AUTO]** *Given* un CSV válido, *when* se procesa, *then* `fecha` es datetime y se devuelven 3 objetos (`test_devuelve_tres_objetos`, `test_fecha_convertida_a_datetime`).
- **AC-03.2 [AUTO]** Mapeos de sueño, dieta y ánimo según BR-02…BR-04 (`test_mapeo_sueno`, `test_mapeo_dieta`, `test_mapeo_estado_animo`).
- **AC-03.3 [AUTO]** Una categoría desconocida queda NaN (`test_categoria_desconocida_queda_nan`).
- **AC-03.4 [AUTO]** `clima_adverso` según BR-01 (`test_clima_adverso`).
- **AC-03.5 [AUTO]** ISA = media de los 4 síntomas, y `KeyError` si falta uno (`test_isa_es_media_de_cuatro_sintomas`, `test_sintoma_faltante_lanza_keyerror`).
- **AC-03.6 [AUTO]** Las columnas opcionales faltantes se toleran y `df_numerico` es solo numérico (`test_columnas_opcionales_faltantes_se_toleran`, `test_df_numerico_solo_columnas_numericas`).
- **AC-03.7 [AUTO]** La matriz es simétrica con diagonal 1 (`test_matriz_simetrica_con_diagonal_uno`).
- **AC-03.8 [AUTO]** *Given* registros con clima adverso y normal, *when* se procesan, *then* se calcula la prueba t de Welch del dolor y se muestra el p-valor en Análisis y Reporte (`test_ttest_clima_adverso_es_significativo_en_simulacion`).
- **AC-03.9 [AUTO]** La dieta antiinflamatoria se asocia con menos dolor en el dataset simulado (`test_dieta_antiinflamatoria_se_asocia_con_menos_dolor`).
- **AC-03.10 [AUTO]** El ISA es el promedio de los 4 síntomas (`test_isa_es_promedio_de_los_cuatro_sintomas`).

## RF04 – Visualización
- **AC-04.1 [MANUAL]** *Given* el panel "Análisis Estadístico", *when* se elige "Mapa de Correlaciones", *then* se ve el heatmap anotado.
- **AC-04.2 [MANUAL]** *Given* "Visualizaciones", *when* se elige Estrés vs Dolor, Clima vs Rigidez o Ejercicio vs ISA, *then* se ve la gráfica.
- **AC-04.3 [AUTO]** Distribución del Dolor, Tendencia ISA, Sueño vs Fatiga y Dieta vs Fatiga se dibujan sin error (KI-01 resuelto).
- **AC-04.4 [AUTO]** `tests/test_plots.py` dibuja las 8 gráficas registradas con el backend `Agg`.

## Módulos de la v1.2.0
- **AC-06.1 [MANUAL]** *Given* el login, *when* se pulsa "¿No tienes cuenta? Regístrate aquí", *then* el formulario aparece en la misma ventana y "Crear cuenta" vuelve al login con el usuario ya escrito.
- **AC-06.2 [MANUAL]** *Given* "Reporte Visual" con al menos 30 registros, *when* se abre, *then* muestra 8 gráficas con explicaciones y ninguna ventana aparte.
- **AC-06.3 [MANUAL]** *Given* el login, *then* se ve el aviso "No diagnostica ni receta… Correlación ≠ causalidad".

## Módulos de la v1.3.0
- **AC-07.1 [AUTO]** Los hallazgos son como máximo 4, ordenados por efecto; con menos de 5 días por grupo no se genera ninguno (`test_insights.py`).
- **AC-07.2 [AUTO]** El clima adverso aparece como hallazgo que empeora y cita la prueba t cuando p < 0.05; la dieta antiinflamatoria aparece como mejora.
- **AC-07.3 [AUTO]** El PDF para el médico se genera y es un PDF válido (`test_pdf_se_genera`).
- **AC-07.4 [MANUAL]** *Given* un usuario con registros, *when* inicia sesión, *then* aterriza en Mi resumen; *when* pulsa "Reporte PDF para mi médico", *then* el PDF se abre.
- **AC-07.5 [MANUAL]** *Given* Mis registros, *then* se ven todos los días del más reciente al más antiguo, con dolor alto en rosado y días buenos en verde.
