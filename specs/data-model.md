# Modelo de datos

Todos los datos de la app viven en la carpeta `data/`. Rutas definidas en `Interfaz/state.py`.

## 1. Usuarios: `data/usuarios.json`
Diccionario `{ "<usuario>": { ... } }`. La clave es el nombre de usuario.

| Campo | Tipo | Validación al registrar |
|---|---|---|
| `contrasena` | string | obligatorio. **Se guarda en texto plano** (KI-02) |
| `nombre`, `apellido` | string | obligatorios |
| `email` | string | debe contener "@" y "." |
| `edad` | int | entero |
| `genero` | string | Femenino, Masculino u Otro |

Si el archivo no existe o está corrupto, se usan `USUARIOS_PREDETERMINADOS` de `Interfaz/app.py` (KI-03).

## 2. Registros del usuario: `data/<usuario>_registros.csv`
Lo escribe `Interfaz/tab_registro.py`. Se crea con encabezado al guardar el primer registro, y cada registro posterior se agrega como una fila nueva. No se impide registrar dos veces el mismo día (KI-09).

| Columna | Tipo | Valores |
|---|---|---|
| `fecha` | fecha `YYYY-MM-DD` | fecha del sistema |
| `clima` | categórica | Soleado, Seco, Ventoso, Nublado, Lluvioso, Húmedo |
| `temperatura_C` | float | número (acepta coma decimal) |
| `actividad_fisica` | int 0/1 | 1 si se eligió "Sí" |
| `sueño` | categórica ordinal | Horrible, Malo, Ok, Bueno, Excelente |
| `dieta_tipo` | categórica ordinal | Inflamatoria, Balanceada, Antiinflamatoria |
| `rigidez_score`, `dolor_score`, `inflamacion_score`, `fatiga_score` | int | 0 – 5 |
| `estado_animo` | categórica | Feliz, Optimista, Tranquilo, Neutral, Estresado, Ansioso, Irritable, Frustrado, Triste |

El usuario de demostración `andres` trae 90 días generados con `data/simulate.py`, para que los análisis tengan datos suficientes.

## 3. Dataset simulado (`data/simulate.py`)
`generar_dataset_simulado(dias=180, semilla=42)` devuelve un DataFrame con las mismas columnas del CSV de usuario. Es reproducible con la misma semilla. El clima sigue las estaciones de Panamá (seca y lluviosa). La pantalla de simulación acepta de 30 a 3650 días (KI-14).

## 4. Variables derivadas (`analysis/stats.py`, `procesar_dataframe`)
| Variable | Regla | Rango |
|---|---|---|
| `clima_adverso` | 1 si `clima` ∈ {Lluvioso, Húmedo}, si no 0 | 0/1 |
| `sueno_score` | Horrible 1, Malo 2, Ok 3, Bueno 4, Excelente 5 | 1–5 |
| `dieta_score` | Inflamatoria 0, Balanceada 1, Antiinflamatoria 2 | 0–2 |
| `estado_animo_score` | Triste/Frustrado 1, Irritable/Ansioso 2, Estresado/Neutral 3, Tranquilo 4, Optimista/Feliz 5 (**mayor = mejor**). Si falta, 3 | 1–5 |
| `ISA` (Índice de Síntomas Agregados) | media de dolor, inflamación, fatiga y rigidez | 0.0–5.0 |

Se descartan las filas sin valores numéricos válidos en síntomas, actividad o temperatura.

## 5. Resultados del análisis
`procesar_dataframe(df)` devuelve `(df, df_num, matriz, info_t, corr_sueno_fatiga)`, o `None` si no hay datos válidos.

| Resultado | Contenido |
|---|---|
| `df_num` | Columnas numéricas: temperatura_C, actividad_fisica, sueno_score, dieta_score, clima_adverso, los 4 síntomas, estado_animo_score, ISA |
| `matriz` | Correlación de Pearson entre las columnas de `df_num` |
| `info_t` | `{"t_stat", "p_val"}` de la prueba t de Welch: dolor con clima adverso vs clima normal. Con menos de 2 datos por grupo: t = 0, p = 1 |
| `corr_sueno_fatiga` | Correlación entre el sueño del día anterior y la fatiga del día |

## 6. Diagrama
```mermaid
erDiagram
    USUARIO ||--o{ REGISTRO_DIARIO : "escribe en <usuario>_registros.csv"
    USUARIO {
        string usuario PK "clave del JSON"
        string contrasena "texto plano (deuda)"
        string nombre
        string apellido
        string email
        int edad
        string genero
    }
    REGISTRO_DIARIO {
        date fecha
        string clima
        float temperatura_C
        int actividad_fisica
        string sueno
        string dieta_tipo
        int rigidez_score
        int dolor_score
        int inflamacion_score
        int fatiga_score
        string estado_animo
    }
    REGISTRO_DIARIO ||--|| DIA_PROCESADO : "procesar_dataframe"
    DATASET_SIMULADO ||--|| DIA_PROCESADO : "procesar_dataframe"
    DIA_PROCESADO {
        int clima_adverso
        int sueno_score
        int dieta_score
        int estado_animo_score
        float ISA
    }
    DIA_PROCESADO }o--|| RESULTADO : "agrega"
    RESULTADO {
        matrix pearson
        float t_stat
        float p_val
        float corr_sueno_fatiga
    }
```
