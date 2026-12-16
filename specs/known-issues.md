# Problemas conocidos y deuda técnica

Estado a la v1.2.0.

| ID | Severidad | Problema (evidencia) | Propuesta |
|---|---|---|---|
| KI-01 | ✅ Resuelto (1.0.0) | 4 de 8 gráficas fallaban porque recibían `df_numerico` sin `fecha` ni `dieta_tipo` | Cubierto por `tests/test_plots.py` |
| KI-02 | Alta (SEC) | **Contraseñas en texto plano** en `data/usuarios.json`, que está versionado, y comparación directa en el login (`Interfaz/app.py`) | Hashear con Argon2id (`argon2-cffi`) y guardar solo el hash. Sacar `usuarios.json` del repo y regenerarlo con usuarios de demo. Issue #6 |
| KI-03 | Alta (SEC) | **Credenciales de demostración** en `USUARIOS_PREDETERMINADOS` (`Interfaz/app.py`) y precargadas en el login | Quitarlas antes de un uso real; crear el primer usuario desde la pantalla de registro |
| KI-04 | ✅ Resuelto (1.2.0) | El dataset de los notebooks tenía el signo de la dieta invertido (+0.21). `data/simulate.py` lo genera con el signo correcto (dieta antiinflamatoria → menos dolor) | Cubierto por `test_dieta_antiinflamatoria_se_asocia_con_menos_dolor`. El notebook viejo conserva el error. Issue #7 |
| KI-05 | ✅ Resuelto (1.2.0) | `main.py` abría la GUI al importarse | Ahora solo arranca dentro de `if __name__ == "__main__"` |
| KI-06 | ✅ Resuelto (1.2.0) | Los análisis usaban siempre el dataset simulado | Cada pestaña analiza `data/<usuario>_registros.csv` del usuario conectado |
| KI-07 | ✅ Resuelto (1.2.0) | Doble escala de ánimo (1–5 y 1–9) | Una sola escala 1–5, mayor = mejor (`analysis/stats.py`) |
| KI-08 | ✅ Resuelto (1.2.0) | Faltaba la prueba t en la app | `procesar_dataframe` hace la prueba t de Welch y la muestran Análisis y Reporte |
| KI-09 | Baja | Validaciones débiles: email solo con "@" y "."; sin rango de temperatura; se puede registrar dos veces el mismo día | Regex básica de email, rango plausible de temperatura y aviso si ya hay un registro hoy |
| KI-10 | Baja | Sin pruebas de la GUI ni de `generar_mensaje_retroalimentacion` (`Interfaz/tab_registro.py`) | Mover la lógica del feedback a un módulo sin Tkinter y probarla |
| KI-11 | Baja | `procesar_dataframe` captura cualquier excepción y devuelve `None`: la GUI muestra "Error al procesar datos" sin decir por qué | Capturar solo errores esperados y registrar el detalle (sin datos personales) |
| KI-12 | Baja | `seaborn.barplot(ci=None)` y `boxplot(palette=...)` sin `hue` emiten avisos de obsolescencia en seaborn 0.13 | Usar `errorbar=None` y `hue=x, legend=False` |
| KI-13 | Info | `data/usuarios.json` y `data/*_registros.csv` están versionados | Solo contienen datos sintéticos de demostración; excluirlos si se usan datos reales |
| KI-14 | Baja | `generar_dataset_simulado` falla con menos de 20 días (`randint` con rango vacío). La pantalla exige un mínimo de 30, así que desde la app no ocurre | Validar el mínimo dentro de la función |
| KI-15 | Baja | Código de la versión anterior (`analisis_datos/`, `ui/analisis`, `ui/visualizacion`, `plotframe.py`, `notebooks/`, `usuarios/`) sigue en el repo y con pruebas, pero la app ya no lo usa | Moverlo a `legacy/` o eliminarlo |
