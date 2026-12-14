# QA gates del framework

Un **QA gate** es el criterio que debe cumplirse para declarar terminada una etapa o una verificación. Este archivo reúne todos los gates del framework.

**Fuentes:**

- `fuente\README-material.md`: criterio de salida por etapa, checklist del paso 4, `check_skill.py` (salida 0/1) y rúbrica.
- `fuente\instruccion-crear-un-framework.txt` y `fuente\arquitectura-ciclo-qa.PNG`: etapas y nodo Gate humano.
- `C:\Users\PC 2026\Skill-Quality-Assurance-Framework-SQAF\orchestrator.md`: gates de SQAF.

Donde el material no define el criterio, figura `No declarado`.

## 1. Gate por etapa (criterio de salida)

El README del material define que cada ficha de etapa tiene un criterio de salida: «Su criterio de salida es lo que tu skill debe cumplir».

| # | Etapa | Criterio de salida (QA gate) | Fuente | Estado |
|---|---|---|---|---|
| 00 | Discovery (QA-Discover) | No declarado | Solo captura | Pendiente |
| 01 | Análisis | Informe de Gaps y Riesgos generado y verificado con la lista de verificación de la skill (sección 5 de `ejemplos\qa-analisis-requerimientos\SKILL.md`) | Instrucción + skill de ejemplo | Definido |
| 02 | Planificación | Plan de pruebas generado y casos de prueba generados | Instrucción | Definido |
| 03 | Refinamiento | No declarado | Solo captura | Pendiente |
| 04 | Diseño | Escenarios a automatizar definidos con human in the loop | Instrucción | Definido |
| 04 | Gate humano | Validación humana completada. Quién aprueba, cómo se registra y qué formato tiene: No declarado | Captura + instrucción | Parcial |
| 05 | Implementación | Escenarios aprobados implementados con trazabilidad (`ESC-nnn` → `CP-xxx` → archivo → identificador); todo escenario aprobado tiene prueba o `no implementado` con motivo; conteo N = M + X; ninguna prueba deshabilitada, saltada o sin aserción. | Instrucción + Taller de automatización (Planner/Generator) | Definido |
| 06 | Ejecución | Registro `.md` y `.json` con resultado y evidencia por escenario; lo que cambió revisado antes de interpretar el resultado; toda prueba omitida o deshabilitada de la suite registrada en Incidencias con su causa raíz. | Instrucción + Taller de automatización (Healer) | Definido |
| 07 | Reporte | No declarado | Instrucción (solo nombra la etapa) | Pendiente |
| 08 | Retro | No declarado | Instrucción (solo nombra la etapa) | Pendiente |
| 09 | Mantenimiento | No declarado | Instrucción (solo nombra la etapa) | Pendiente |

## 2. Gate humano

- Nodo de la captura, entre Refinamiento y Diseño.
- Instrucción: «la etapa de Diseño donde se tiene que cumplir el human in the loop para definir los escenarios que se van a automatizar».
- Estado: la existencia del gate está definida; su procedimiento (quién aprueba, formato, registro): **No declarado**.

## 3. Gates de verificación de la skill (antes de certificar)

Checklist del paso 4 del README del material:

- [ ] La carpeta contiene `SKILL.md`.
- [ ] El campo `name` del frontmatter es igual al nombre de la carpeta.
- [ ] La `description` dice qué hace, cuándo usarla y qué entrada requiere.
- [ ] Cada regla importante tiene su motivo.
- [ ] La salida tiene plantilla en `assets/`, y esquema JSON si aplica.
- [ ] No hay datos inventados ni datos reales.

**Gate mecánico (paso 5 del README):**

```
python <ruta-del-framework>\herramientas\check_skill.py <ruta-absoluta-de-la-skill>
```

- Código de salida **0:** todas las comprobaciones pasaron.
- Código de salida **1:** hay al menos un FAIL; corregir y volver a ejecutar.

Estado: la herramienta descrita en el README **no está en el material** → pendiente de incorporar (`No declarado` en cuanto a su implementación).

**Gate de rúbrica (paso 6 del README):** `rubrica-autoevaluacion.md`. Estado: archivo **no disponible** en el material → pendiente.

## 4. Gates de SQAF (certificación)

De `orchestrator.md`:

| Gate | Qué comprueba | Acción si falla |
|---|---|---|
| Hook fase 1 — SKILL.md | Ruta absoluta única, termina en `/SKILL.md`, existe en disco, ≤ 500 KB | Bloquea: `execute_workflow: false` |
| Hook fase 2 — eval.json | Ruta absoluta, existe, JSON válido, ≤ 5 MB (solo si se referencia) | Bloquea |
| Hook fase 3 — seguridad / tamaño | Prompt ≤ 50 KB, sin patrones de inyección, sin extensiones bloqueadas | Bloquea |
| Hook fase 4 — idioma | Detecta el idioma del usuario y lo inyecta en el contexto | No bloquea |
| Re-Assessment Guard | Si `framework-assessment/<SKILL-NAME>-assessment/` ya existe | Detiene: `CONFIRM OVERWRITE`, `ARCHIVE AND REASSESS` o `ABORT` (por defecto, ABORT) |
| Validación de artefactos | Cada salida de revisor existe, es JSON válido y cumple su esquema | Fixing Loop, máximo 2 intentos; si persiste → assessment fallido |
| Workflow health | Estados permitidos: PASS, INCOMPLETE, FAIL | Se informa en el reporte final |
| Meta del curso | 90 % o más en los tres revisores de diseño, sin ERROR ni CRITICAL | README del material |

## 5. Regla de avance

- El material define el criterio de salida de cada etapa y los gates de SQAF.
- Qué hacer cuando un gate **del ciclo** falla (reabrir la etapa, escalar, detener el pipeline): **No declarado**. Para SQAF sí está definido (Fixing Loop, máximo 2 intentos).
