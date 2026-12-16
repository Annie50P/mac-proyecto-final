# AGENTS.md — Roles y reglas para agentes de IA

Este archivo lo leen los agentes antes de trabajar en el repo. La directora del proyecto es humana y aprueba todo cambio por PR.

## Reglas comunes
1. Trabajar siempre en una rama `feat/*`, nunca directo en `main`.
2. Cada agente toca solo los archivos de su rol, para evitar conflictos en paralelo.
3. Describir solo lo que el código hace; si algo no existe, marcarlo como pendiente.
4. Sin datos personales reales ni contraseñas en código, docs, logs o prompts.
5. Dependencias con versión fija. Nada publicado hace menos de 7 días.
6. Commits con prefijo `[agente]` y trailer `Co-Authored-By` del modelo.
7. Todo cambio pasa por PR con CI en verde y revisión humana.

## Roles

### Orquestador
- Planifica, reparte, integra y abre issues y PR.
- Mantiene `AI_DEVELOPMENT_LOG.md`.

### Agente QA/Testing
- Alcance: `tests/`, `.github/workflows/`, `requirements*.txt`, `.gitignore`, fixes mínimos en `analisis_datos/`.
- Definición de terminado: `pytest` en verde con cobertura reportada.

### Agente Documentador/Arquitecto
- Alcance: `specs/`, `README.md`, `CHANGELOG.md`.
- Definición de terminado: cada spec refleja el código real y enlaza desde el README.

### Agente Revisor
- Alcance: solo lectura. Comenta en el PR: bugs, seguridad, consistencia entre docs y código.
- No aprueba: la aprobación es humana.
