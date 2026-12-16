# Modelo de datos

## 1. Dataset simulado: `notebooks/dataset_clinico_180dias.csv`
180 filas, una por día (2025-01-01 a 2025-06-29), generado con `np.random.seed(42)` en `01_Simulacion_Dataset.ipynb`.

| Columna | Tipo | Rango / valores observados |
|---|---|---|
| `fecha` | fecha `YYYY-MM-DD` | 2025-01-01 … 2025-06-29 |
| `clima` | categórica | Soleado, Seco, Ventoso, Nublado, Lluvioso, Húmedo |
| `temperatura_C` | float | 26.0 – 31.9 |
| `actividad_fisica` | int 0/1 | 0 = no, 1 = sí |
| `sueño` | categórica ordinal | Horrible, Malo, Ok, Bueno, Excelente |
| `dieta_tipo` | categórica ordinal | Inflamatoria, Balanceada, Antiinflamatoria |
| `rigidez_score` | int | 0 – 5 |
| `dolor_score` | int | 0 – 5 |
| `inflamacion_score` | int | 0 – 5 |
| `fatiga_score` | int | 0 – 5 |
| `estado_animo` | categórica | Feliz, Tranquilo, Optimista, Estresado, Ansioso, Irritable, Frustrado, Triste (en el dataset no aparece "Neutral") |
| `estado_animo_score` | int | 1 – 5 (escala del simulador; `cargar_y_procesar` la **sobrescribe**, ver BR-04) |

## 2. Variables derivadas (`analisis_datos/correlaciones.py`)
| Variable | Regla | Rango |
|---|---|---|
| `clima_adverso` | 1 si `clima` ∈ {Lluvioso, Húmedo}, si no 0 | 0/1 |
| `sueno_score` | Horrible 1, Malo 2, Ok 3, Bueno 4, Excelente 5 | 1–5 |
| `dieta_score` | Inflamatoria 0, Balanceada 1, Antiinflamatoria 2 | 0–2 |
| `estado_animo_score` | Feliz 1, Tranquilo 2, Optimista 3, Neutral 4, Estresado 5, Ansioso 6, Irritable 7, Frustrado 8, Triste 9 (mayor = peor) | 1–9 |
| `ISA` (Índice de Síntomas Agregados) | media de dolor, inflamación, fatiga y rigidez | 0.0–5.0 |

Una categoría desconocida queda como `NaN` (se usa `Series.map` + `pd.to_numeric(errors="coerce")`).
`df_numerico` contiene solo estas columnas, si existen: temperatura_C, actividad_fisica, sueno_score, dieta_score, clima_adverso, rigidez_score, dolor_score, inflamacion_score, fatiga_score, estado_animo_score, ISA.

## 3. Usuarios: `usuarios/usuarios.json`
Diccionario `{ "<usuario>": { ... } }`. La clave es el nombre de usuario.

| Campo | Tipo | Validación al registrar |
|---|---|---|
| `contrasena` | string | obligatorio. **Se guarda en texto plano** (KI-02) |
| `nombre`, `apellido` | string | obligatorios |
| `email` | string | debe contener "@" y "." |
| `edad` | int | entero |
| `genero` | string | Femenino, Masculino u Otro (en "Mi Perfil" es texto libre) |

Si el archivo no existe o está corrupto, se usan `USUARIOS_PREDETERMINADOS` de `main.py`.

## 4. Registros del usuario: `usuarios/datos/<usuario>_registros.csv`
Se crea al guardar el primer registro (con encabezado). Cada registro posterior se agrega como una fila nueva. Tiene las mismas 11 primeras columnas que el dataset, **sin `estado_animo_score`**. `fecha` = fecha del sistema y `actividad_fisica` = 1 si se eligió "Sí". Los scores se guardan como texto "0"–"5". No se impide registrar dos veces el mismo día.

## 5. Diagrama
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
    DIA_SIMULADO {
        date fecha PK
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
        int estado_animo_score
    }
    DIA_SIMULADO ||--|| DIA_PROCESADO : "cargar_y_procesar"
    DIA_PROCESADO {
        int clima_adverso
        int sueno_score
        int dieta_score
        int estado_animo_score
        float ISA
    }
```
