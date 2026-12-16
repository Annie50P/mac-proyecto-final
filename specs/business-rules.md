# Reglas de negocio

## Transformación y análisis (`analisis_datos/correlaciones.py`)
- **BR-01 Clima adverso**: `clima_adverso = 1` si el clima es "Lluvioso" o "Húmedo". Cualquier otro valor da 0.
- **BR-02 Sueño**: Horrible→1, Malo→2, Ok→3, Bueno→4, Excelente→5.
- **BR-03 Dieta**: Inflamatoria→0, Balanceada→1, Antiinflamatoria→2 (mayor = más antiinflamatoria).
- **BR-04 Estado de ánimo**: Feliz 1 … Triste 9 (mayor = peor ánimo). Sobrescribe el `estado_animo_score` que venga en el CSV.
- **BR-05 Categoría desconocida**: un valor fuera de los mapeos queda como `NaN` y no rompe el cálculo.
- **BR-06 ISA**: media aritmética de `dolor_score`, `inflamacion_score`, `fatiga_score` y `rigidez_score`. Si falta alguna de las cuatro columnas, se lanza `KeyError`.
- **BR-07 Correlación**: matriz de Pearson (`DataFrame.corr`) sobre las columnas numéricas que existan.
- **BR-08 Datos insuficientes**: si la matriz es toda `NaN`, la GUI muestra "No hay suficientes datos numéricos para generar correlaciones" en lugar de la gráfica.

## Retroalimentación (`generar_mensaje_retroalimentacion` en `main.py`)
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
- **BR-17** La fecha del registro es la fecha del sistema. Se guarda con append en `usuarios/datos/<usuario>_registros.csv` y el encabezado solo se escribe si el archivo no existía.

## Usuarios y sesión
- **BR-18 Login**: se entra si el usuario existe en `usuarios.json` y la contraseña coincide exactamente (comparación de texto plano). Si no, aparece "Usuario o contraseña incorrectos".
- **BR-19 Registro**: todos los campos son obligatorios, el usuario debe ser único, el email debe contener "@" y ".", la edad debe ser un entero y el género debe estar seleccionado. Al terminar se precargan usuario y contraseña en el login.
- **BR-20 Perfil**: se editan nombre, apellido, email, edad y género con las mismas validaciones. No se puede cambiar el usuario ni la contraseña.
- **BR-21 Cierre de sesión**: limpia `usuario_actual` y vuelve al login.
- **BR-22 Usuarios por defecto**: si `usuarios.json` no existe o es inválido, se cargan los 2 usuarios predeterminados definidos en `main.py`.
