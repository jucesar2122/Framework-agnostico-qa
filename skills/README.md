# Skills del ciclo de QA

Una skill por etapa del pipeline, creadas con el **patrón de SQAF** (frontmatter con `metadata`, secciones de propósito, entradas, responsabilidades, reglas de procesamiento, salida, restricciones, definición de terminación y criterios de éxito) y con el `01-estandar-comun.md` del framework.

| # | Etapa | Carpeta de la skill | Salida principal |
|---|---|---|---|
| 00 | Discovery (QA-Discover) | `qa-discovery\` | `descubrimiento_<nombre>_<fecha>.md` + `.json` |
| 01 | Análisis | `qa-analisis-requerimientos\` | `analisis_requerimientos_<nombre>_<fecha>.md` + `.json` |
| 02 | Planificación | `qa-planificacion\` | `plan_pruebas_<nombre>_<fecha>.md` + `.json` |
| 03 | Refinamiento | `qa-refinamiento\` | `refinamiento_casos_<nombre>_<fecha>.md` + `.json` |
| 04 | Diseño (Gate humano) | `qa-diseno\` | `escenarios_automatizar_<nombre>_<fecha>.md` + `.json` |
| 05 | Implementación | `qa-implementacion\` | código en la suite + `implementacion_<nombre>_<fecha>.md` + `.json` |
| 06 | Ejecución | `qa-ejecucion\` | `ejecucion_<nombre>_<fecha>.md` + `.json` |
| 07 | Reporte | `qa-reporte\` | `reporte_qa_<nombre>_<fecha>.md` + `.json` |
| 08 | Retrospectiva | `qa-retro\` | `retrospectiva_<nombre>_<fecha>.md` + `.json` |
| 09 | Mantenimiento | `qa-mantenimiento\` | `mantenimiento_<nombre>_<fecha>.md` + `.json` |

## Patrón aplicado en todas

- Frontmatter: `name` igual a la carpeta, `description` ≤ 1024 caracteres con qué hace, cuándo usarla y qué entrada requiere, `metadata.version` y `metadata.stage`, `compatibility`, `allowed-tools`.
- Cuerpo: alcance con motivo, entradas con manejo de lo que falta, flujo numerado, salida con plantilla en `assets/` y esquema JSON, vocabulario de datos ausentes, restricciones (`Debe | Debería | Podría | No hará`), gotchas, definición de terminación (= QA gate de la etapa) y recursos.
- Determinismo: reglas de precedencia y umbrales explícitos, máximo 2 ciclos de verificación, sin sobrescribir. Un rerun pedido por el usuario se guarda con sufijo `_v2`, `_v3`.
- Agnosticismo: ninguna skill nombra un proyecto ni una herramienta concreta; la herramienta de automatización y las rutas entran como entrada (Estándar común, sección 7).
- Contrato del ciclo: `..\contratos\ciclo.md`. Salida por defecto: `directorio_salida` de la configuración, o `qa-outputs/` si no hay configuración.
- Sin `eval.json` todavía: las skills tienen `evals\evals.json`. SQAF pide el nombre `eval.json`. La evaluación de ejecución sigue `NOT ASSESSED`.

## Notas

- `qa-analisis-requerimientos\` es la skill de ejemplo del material: se copió tal cual y se le crearon los tres archivos que referenciaba (`references\taxonomia.md`, `assets\report-template.md`, `assets\report-schema.json`), reconstruidos desde lo que el propio `SKILL.md` declara (los tres veredictos, los niveles, la matriz de riesgo y el criterio de preguntas).
- Las fichas de `..\etapas\` siguen `..\contratos\ciclo.md` y la skill de esta tabla.
- Certificación: `..\certificacion\plan-certificacion-sqaf.md`.
