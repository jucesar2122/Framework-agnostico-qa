# QA gates del framework

Un **QA gate** es el criterio que debe cumplirse para declarar terminada una etapa o una verificación. El contrato operativo del ciclo está en `contratos\ciclo.md`.

Donde un umbral de negocio no está declarado, figura `No declarado`. No se inventa.

## 1. Gate por etapa (criterio de salida)

| # | Etapa | Criterio de salida (QA gate) | Estado |
|---|---|---|---|
| 00 | Discovery | Informe `.md` y `.json` con inventario leído, rutas como evidencia y conteos coincidentes. | Definido |
| 01 | Análisis | Informe de Gaps y Riesgos generado y verificado con la lista de verificación de `skills\qa-analisis-requerimientos\SKILL.md`. Preguntas A)/B) cuando la taxonomía las exige. | Definido |
| 02 | Planificación | Plan y casos `CP-nnn` generados; cada requisito en alcance tiene caso o pendiente con motivo. | Definido |
| 03 | Refinamiento | Casos con estado; cambios con acción, motivo y origen; sin IDs nuevos. | Definido |
| 04 | Diseño | Escenarios `ESC-nnn` definidos. Cada valor esperado cita su regla; si falta, `No declarado` y el escenario sigue `pendiente`. | Definido |
| 04 | Gate humano | Decisión por escenario con decisor y fecha `AAAA-MM-DD`. Procedimiento: `contratos\ciclo.md` §5. | Definido |
| 05 | Implementación | Escenarios aprobados con trazabilidad `ESC-nnn` → `CP-xxx` → archivo → identificador; N = M + X; ninguna prueba deshabilitada, saltada o sin aserción; sin pausa fija, acción forzada ni reintento no declarado. | Definido |
| 06 | Ejecución | Registro `.md` y `.json` con resultado y evidencia por fila (`ESC-nnn` × navegador, si hay navegadores). Clasificación según `contratos\ciclo.md` §10. Timeout aplicado anotado. Un ticket no autoriza `PASS`. | Definido |
| 07 | Reporte | Métricas trazadas al registro vigente; recomendación por precedencia; dictamen de release según `contratos\ciclo.md` §11. | Definido |
| 08 | Retro | Retrospectiva con evidencia, acciones `ACC-nnn` y responsable/fecha o `No declarado`. | Definido |
| 09 | Mantenimiento | Propuesta con evidencia; regla de 3 ejecuciones; timeout de presupuesto sin cambio de localizador; timeout de un solo navegador con el elemento presente sin cambio de localizador ni subida de timeout; la skill no modifica la suite. | Definido |

## 2. Gate humano

- Ocurre dentro de Diseño, después de la propuesta y antes de Implementación.
- Decide una persona. El orquestador no rellena nombre, fecha ni decisión.
- Formato: por escenario, `aprobado` o `rechazado`, `decisor`, `fecha_decision`.
- Gate `completado` solo con decisiones, nombres y fechas reales.
- Detalle: `contratos\ciclo.md` §5.

## 3. Gates de verificación de la skill (antes de certificar)

- [ ] La carpeta contiene `SKILL.md`.
- [ ] El campo `name` del frontmatter es igual al nombre de la carpeta.
- [ ] La `description` dice qué hace, cuándo usarla y qué entrada requiere.
- [ ] Cada regla importante tiene su motivo.
- [ ] La salida tiene plantilla en `assets/`, y esquema JSON si aplica.
- [ ] No hay datos inventados ni datos reales.

**Gate mecánico:**

```
python <ruta-del-framework>\herramientas\check_skill.py <ruta-absoluta-de-la-skill>
```

- Código de salida **0:** todas las comprobaciones pasaron.
- Código de salida **1:** hay al menos un FAIL.

`herramientas\check_skill.py` comprueba lo binario: `name` igual a la carpeta, `description` ≤ 1024 caracteres, menos de 500 líneas, JSON de esquemas válido y presencia de `SKILL.md`.

**Gate de rúbrica:** `rubrica-autoevaluacion.md` sigue `No declarado`: el archivo no está en el material de origen.

## 4. Gates de SQAF (certificación)

De `orchestrator.md` de SQAF:

| Gate | Qué comprueba | Acción si falla |
|---|---|---|
| Hook fase 1 — SKILL.md | Ruta absoluta única, termina en `/SKILL.md`, existe en disco, ≤ 500 KB | Bloquea |
| Hook fase 2 — eval.json | Ruta absoluta, existe, JSON válido, ≤ 5 MB (solo si se referencia) | Bloquea |
| Hook fase 3 — seguridad / tamaño | Prompt ≤ 50 KB, sin patrones de inyección | Bloquea |
| Hook fase 4 — idioma | Detecta el idioma del usuario | No bloquea |
| Re-Assessment Guard | Si la carpeta de assessment ya existe | Detiene y pide confirmación |
| Validación de artefactos | Cada salida de revisor existe y cumple su esquema | Fixing Loop, máximo 2 intentos |
| Workflow health | PASS, INCOMPLETE, FAIL | Se informa |
| Meta del curso | 90 % o más en los tres revisores de diseño, sin ERROR ni CRITICAL | README del material |

Las skills tienen `evals\evals.json`. SQAF exige el nombre `eval.json`. Mientras ese archivo no exista, la ejecución sigue `NOT ASSESSED`.

## 5. Regla de avance

- Gate de etapa en `pass` → se despacha la etapa siguiente.
- Gate de etapa en `fail` → el mismo sub-agente corrige, máximo 2 intentos. Si sigue fallando, el ciclo se detiene, la salud queda `INCOMPLETE` y no se continúa.
- Gate humano `pendiente` → el ciclo se detiene y espera al usuario.
- Veredicto de Análisis distinto de `Listo para Desarrollo` → el ciclo se detiene, salvo autorización humana con nombre y fecha.
- Detalle: `contratos\ciclo.md` §§6 y 7.
