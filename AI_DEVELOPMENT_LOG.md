# AI Development Log — MAC

Registro de cómo se usó IA generativa con multiagentes en el desarrollo del proyecto.
Directora del proyecto: **Ana Aparicio** (humana). Los agentes proponen y ejecutan; la directora decide, revisa y aprueba.

## Herramientas y modelos

| Elemento | Detalle |
|---|---|
| Orquestador | Claude Code (CLI), modelo Claude Opus 5.5, en la nube |
| Subagentes | Subagentes de Claude Code lanzados en paralelo, cada uno con un rol y archivos propios |
| GitHub | `gh` CLI para issues, etiquetas y PR (no es MCP) |
| MCP | La app no consume IA, así que no integra un servidor MCP propio. Claude Code sí se conecta a herramientas externas por MCP durante el desarrollo |
| Repositorio | GitHub, rama `feat/proyecto-final` → PR a `main` |
| Markdown de roles | [`AGENTS.md`](AGENTS.md) define el rol, el alcance y las reglas de cada agente |

## Roles

| Agente | Rol | Entregables |
|---|---|---|
| Directora (humana) | Define el tema, prioriza, revisa y aprueba el PR | Decisiones, revisión final |
| Orquestador | Planifica, reparte el trabajo, integra, crea issues y PR | Issues #1–#7, PR, este log |
| Agente QA/Testing | Pruebas unitarias y de integración, CI, fixes de dependencias | `tests/`, `.github/workflows/ci.yml`, `requirements*.txt` |
| Agente Documentador/Arquitecto | Specs, modelo de datos, diagramas, README, changelog | `specs/`, `README.md`, `CHANGELOG.md` |
| Agente Revisor | Code review del PR antes de la aprobación humana | Comentario de revisión en el PR |

## Bitácora (2026-12-16)

| Hora | Quién | Qué pasó |
|---|---|---|
| 16:30 | Orquestador | Clona el repo, revisa que el código no haga llamadas de red ni ejecute comandos, arma un entorno aislado (venv) y corre la app |
| 16:40 | Orquestador | Corre el análisis por consola. Encuentra que la dieta antiinflamatoria sale con correlación **+0.21** con el dolor, lo contrario de lo esperado |
| 16:50 | Directora | Lee la guía del proyecto final y elige MAC como proyecto y la prioridad: primero el repo, luego las láminas |
| 16:52 | Orquestador | Crea la rama `feat/proyecto-final` y lanza en paralelo al Agente QA y al Agente Documentador, sin archivos compartidos para evitar conflictos |
| 16:55 | Orquestador | Crea etiquetas (`agente-ia`, `humano`, …) y el backlog en issues #1–#7 |
| 16:55 | Orquestador | Escribe `AGENTS.md` y este log |
| 16:58 | Agente QA | Entrega 13 pruebas (100% de cobertura en `correlaciones.py`), CI y dependencias fijas. Encuentra la causa de la correlación de la dieta: en el notebook 01, `dolor += (dieta_numerico-1)*0.3` **suma** dolor con la dieta antiinflamatoria aunque el comentario dice lo contrario |
| 16:58 | Agente QA | Encuentra que `estado_animo_score` del CSV (1–5, alto = mejor) se sobrescribe con otra escala (1–9, alto = peor): la correlación con el dolor pasa de −0.73 a +0.59 |
| 17:00 | Orquestador | Verifica las pruebas en verde y hace el commit del Agente QA |
| 17:04 | Agente Documentador | Entrega 7 specs, README y changelog. Encuentra que **4 de 8 gráficas fallaban** en la app (se les pasaba `df_numerico` sin `fecha` ni `dieta_tipo`) y que la prueba t, los notebooks 02, 04 y 05 y el panel de simulación no están implementados |
| 17:06 | Orquestador | Corrige las gráficas (`df` en vez de `df_numerico`), agrega una prueba de regresión para las 8 gráficas (21 pruebas en verde) |
| 17:15 | Agente Revisor | Revisa el PR: "Aprobar con comentarios", 8 hallazgos (ruta relativa en tests, docs desactualizadas, cobertura de `ui/`, variables sin usar, archivos de usuarios versionados). Se publica como comentario en el PR #8 |
| 17:18 | Orquestador | Corrige los hallazgos 1–7; el 8 (contraseñas versionadas) queda en el issue #6 |
| 17:10 | Directora | Por regla del curso, mueve el proyecto a un repo propio (`mac-proyecto-final`) con historial a su nombre: el código base entra como un solo commit (los créditos del equipo de 2025 siguen en el README), los commits de los agentes se copian tal cual y se recrean los issues y el PR (por eso cambian los números: #1–#7 y PR #8) |
| — | Directora | Revisa y aprueba el PR |
| 17:42 | Directora | Detecta que faltaban módulos prometidos (prueba t, reportes, simulación) y recuerda que había otra versión más completa del proyecto |
| 17:45 | Orquestador | Integra la versión completa, le aplica el tema visual, agrega Visualizaciones al menú, quita un usuario de prueba con un correo que podría ser real y agrega 7 pruebas. Una prueba encontró que el simulador falla con menos de 20 días; la pantalla ya lo impide (mínimo 30) |
| 18:58 | Directora | Pide mejorar la UI ("se ve simple") y una pantalla para ver sus registros |
| 19:03 | Orquestador | Crea componentes de tarjetas e indicadores en `ui/tema.py`, rediseña Análisis y Visualizaciones y agrega Mis registros. Detecta que los datos de demo no tenían días de lluvia (prueba t vacía) y los regenera con 180 días |
| 19:08 | Directora | Pide algo que muestre el valor de la app |
| 19:10 | Orquestador | Propone e implementa Mi resumen (hallazgos en lenguaje simple) y el PDF para el médico, con 5 pruebas nuevas. La lógica va en módulos sin Tkinter para poder probarla |
| 19:12 | Directora | Pide reemplazar el cuadro de mensaje del sistema |
| 19:13 | Orquestador | Crea un diálogo propio para la retroalimentación del registro y lo verifica con captura |
| 17:30 | Directora | Pide modernizar la UI para la demo |
| 17:31 | Orquestador | Encuentra que su propio cambio de limpieza (hallazgo 7 del Agente Revisor) rompió los paneles de gráficas (`matriz_correlacion` sí se usaba) y que `-zoomed` no existe en macOS. Lo corrige junto con el tema nuevo (`ui/tema.py`) y verifica las pantallas con capturas |

## Prompts principales (resumidos)

- **Agente QA:** "Pruebas pytest de `cargar_y_procesar` con CSVs pequeños y con el dataset real; quitar FutureWarning sin cambiar resultados; requirements con versiones fijas; CI con permisos mínimos; no tocar docs."
- **Agente Documentador:** "Documentar SOLO lo que el código hace; nada inventado; no copiar contraseñas; arquitectura original y final en Mermaid; known issues reales."

## Qué hizo la IA bien
- Paralelizar documentación y pruebas redujo el tiempo de horas a minutos.
- Detectó problemas reales que el equipo no había visto: el paquete `tk` equivocado en `requirements.txt`, los FutureWarning de pandas, las contraseñas en texto plano y la correlación sospechosa de la dieta.

## Qué se corrigió o controló a mano
- Cada agente tuvo archivos exclusivos para no pisarse.
- La revisión y la aprobación del PR quedan en manos de la directora.
- La correlación de la dieta **no** se "arregló" con IA: el agente encontró la causa (un signo invertido en el simulador), pero el cambio exige regenerar el dataset y revisarlo con criterio clínico. Queda en el issue #7.

## Cómo identificar el trabajo de agentes
- Commits hechos con agentes llevan el trailer `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>` y el prefijo `[agente]`.
- El commit base (`Base del proyecto MAC`) es humano.
- Issues con la etiqueta `agente-ia` o `humano` según quién los ejecuta.

## Lección aprendida
- Una revisión de IA puede equivocarse: el Agente Revisor marcó como "sin usar" una variable que sí se usaba, y las pruebas no cubrían la GUI. Por eso la GUI se verificó con capturas antes de la demo.

## Limitaciones
- No hay pruebas automatizadas de la GUI Tkinter; se verifica manualmente.
- Los datos son simulados; las correlaciones no son evidencia clínica.
