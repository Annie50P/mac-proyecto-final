# Reglas de negocio

## Transformación y análisis (`analysis/stats.py`; en la versión anterior, `analisis_datos/correlaciones.py`)
- **BR-01 Clima adverso**: `clima_adverso = 1` si el clima es "Lluvioso" o "Húmedo". Cualquier otro valor da 0.
- **BR-02 Sueño**: Horrible→1, Malo→2, Ok→3, Bueno→4, Excelente→5.
- **BR-03 Dieta**: Inflamatoria→0, Balanceada→1, Antiinflamatoria→2 (mayor = más antiinflamatoria).
- **BR-04 Estado de ánimo**: Feliz 1 … Triste 9 (mayor = peor ánimo). Sobrescribe el `estado_animo_score` que venga en el CSV.
- **BR-05 Categoría desconocida**: un valor fuera de los mapeos queda como `NaN` y no rompe el cálculo.
- **BR-06 ISA**: media aritmética de `dolor_score`, `inflamacion_score`, `fatiga_score` y `rigidez_score`. Si falta alguna de las cuatro columnas, se lanza `KeyError`.
- **BR-07 Correlación**: matriz de Pearson (`DataFrame.corr`) sobre las columnas numéricas que existan.
- **BR-08 Datos insuficientes**: si la matriz es toda `NaN`, la GUI muestra "No hay suficientes datos numéricos para generar correlaciones" en lugar de la gráfica.

## Retroalimentación (`generar_mensaje_retroalimentacion` en `Interfaz/tab_registro.py`)
Siempre empieza con "¡Tu registro ha sido guardado con éxito!". Se agregan los mensajes que apliquen:
- **BR-09** Si dolor ≥ 4 **o** fatiga ≥ 4: mensaje de síntomas elevados y descanso.
- **BR-10** Si el clima es Lluvioso o Húmedo: aviso de rigidez, abrigo y estiramientos.
- **BR-11** Si la dieta es Inflamatoria: sugerencia de vegetales/pescado. Si es Antiinflamatoria: felicitación. Si es Balanceada: sin mensaje.
- **BR-12** Si el sueño es Malo u Horrible: aviso sobre la fatiga. Si es Excelente o Bueno: refuerzo positivo. Si es Ok: sin mensaje.
- **BR-13** Si hubo actividad física: felicitación. Si no la hubo y dolor < 3 y fatiga < 3: sugerir una caminata suave. En cualquier otro caso: "escuchar a tu cuerpo y descansar".
- **BR-14** Si dolor o fatiga no son enteros, ambos se tratan como 0.

## Registro diario
- **BR-15** Los 9 campos de selección (rigidez, dolor, inflamación, fatiga 0–5, estado de ánimo, actividad Sí/No, sueño, dieta, clima) y la temperatura son obligatorios. Si alguno sigue en "-- Seleccionar --", aparece el error "Por favor, complete todos los campos."
- **BR-16** La temperatura debe ser numérica. Se acepta coma decimal, que se convierte a punto. No se valida un rango.
- **BR-17** La fecha del registro es la fecha del sistema. Se guarda con append en `data/<usuario>_registros.csv` y el encabezado solo se escribe si el archivo no existía.

## Usuarios y sesión
- **BR-18 Login**: se entra si el usuario existe en `usuarios.json` y la contraseña coincide exactamente (comparación de texto plano). Si no, aparece "Usuario o contraseña incorrectos".
- **BR-19 Registro**: todos los campos son obligatorios, el usuario debe ser único, el email debe contener "@" y ".", la edad debe ser un entero y el género debe estar seleccionado. Al terminar se precargan usuario y contraseña en el login.
- **BR-20 Perfil**: se editan nombre, apellido, email, edad y género con las mismas validaciones. No se puede cambiar el usuario ni la contraseña.
- **BR-21 Cierre de sesión**: limpia `usuario_actual` y vuelve al login.
- **BR-22 Usuarios por defecto**: si `usuarios.json` no existe o es inválido, se cargan los 2 usuarios predeterminados definidos en `Interfaz/app.py`.

## Reglas agregadas en la v1.2.0
- **BR-23 Escala de ánimo**: 1–5, mayor = mejor (Triste/Frustrado 1 … Optimista/Feliz 5). Si falta, se usa 3. Reemplaza la escala 1–9 de la versión anterior.
- **BR-24 Prueba t**: prueba t de Welch (varianzas distintas) del dolor entre días con clima adverso y días normales. Con menos de 2 días en algún grupo se informa t = 0 y p = 1.
- **BR-25 Sueño y fatiga**: se correlaciona el sueño del día anterior con la fatiga del día.
- **BR-26 Simulación**: de 30 a 3650 días; fuera de ese rango la pantalla muestra un error y no genera nada.
- **BR-27 Fuente de los análisis**: Análisis, Visualizaciones y Reporte usan los registros del usuario conectado. Simulación usa un dataset generado en el momento y no lo guarda.
- **BR-28 Aviso**: MAC no diagnostica ni receta; el login muestra "Correlación ≠ causalidad".
- **BR-29 Hallazgos**: se compara el promedio de un síntoma entre dos grupos de días (clima adverso vs normal; sueño ≥ 4 vs ≤ 2 el día anterior para la fatiga; dieta antiinflamatoria vs inflamatoria; ánimo ≥ 4 vs ≤ 2). Solo se muestra si cada grupo tiene al menos 5 días. Se muestran hasta 4, ordenados por tamaño del efecto, y el texto habla de asociación.
- **BR-30 Tendencia mensual**: cambio porcentual del ISA de los últimos 30 días frente a los 30 anteriores; requiere al menos 5 días en cada periodo.
- **BR-31 Reporte para el médico**: PDF de 2 páginas en la carpeta Descargas del usuario, con promedios, hallazgos, prueba t, correlaciones y evolución de 60 días, y el aviso de que no diagnostica.
