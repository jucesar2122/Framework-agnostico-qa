# Skill Quality Assessment Report

---

## Assessment Summary

| Property | Value |
|----------|-------|
| Skill | qa-retro |
| Framework | Skill Quality Assurance Framework |
| Assessment Date | 2026-12-10T20:36:27Z |
| Assessment Run ID | trz-20261210-agnostico |
| Workflow Health | PASS |
| Overall Recommendation | APPROVED |

---

# Overall Scores

| Dimension | Score |
|-----------|------:|
| Design Quality | 85 |
| Execution Quality | NOT ASSESSED |
| Overall Quality | 85 |
| Risk Level | MEDIUM |

> Execution Quality = `NOT ASSESSED`: no hay resultados de ejecución (solo existe `evals/evals.json`), por lo que el Eval Results Reviewer no se activó (regla condicional del orquestador). No se calculó ningún puntaje de ejecución.

---

# Skill Classification

| Property | Value |
|----------|-------|
| Domain | QA de software / aseguramiento de pruebas |
| Capability | Retrospectiva del ciclo de QA (etapa 08) |

---

# Reviewer Summary

| Reviewer | Status | Score | Risk |
|----------|--------|------:|------|
| Intent Reviewer | COMPLETED | 90 | LOW |
| Instruction Reviewer | COMPLETED | 84 | MEDIUM |
| QA Reviewer | COMPLETED | 82 | MEDIUM |
| Eval Results Reviewer | SKIPPED | — | — |

---

# Executive Findings

## Strengths

- Intento bien definido: descripción de 531 caracteres con propósito, disparadores, entradas requeridas y límites; alcance dentro/fuera y criterios de éxito verificables en la sección 9.
- Flujo determinista de 11 pasos con checklist previa al guardado, máximo de 2 ciclos de corrección y vocabulario cerrado para datos ausentes.
- Prevención de alucinación sólida: toda causa y toda acción trazan a un `evidencia_id`; sin evidencia, el punto no entra.
- Contrato de salida externalizado (`assets/retro-template.md` + `assets/retro-schema.json`) con descubrimiento progresivo y SKILL.md compacto (117 líneas).

## Weaknesses

- (ERROR, QA Reviewer) El contrato JSON exige conteos enteros (`hallazgos_abiertos`, `escenarios_reintentados`) sin opción `No declarado`, en conflicto con el registro de ejecución opcional y la regla de no inventar datos.
- (WARNING, Instruction Reviewer) La validación de entrada «no contiene métricas» no define qué métricas son obligatorias ni umbral mínimo.
- (WARNING, Instruction Reviewer) Sin registro de ejecución no se define el valor de «escenarios con más de un intento» (0 frente a `No declarado`).
- (WARNING, Instruction Reviewer) La fecha de las acciones no tiene formato normalizado, mientras que el contrato solo acepta `AAAA-MM-DD` o `No declarado`.
- (WARNING, QA Reviewer) El procedimiento tras fallar los 2 ciclos de corrección no resuelve el caso de escritura parcial, en tensión con la prohibición de borrar de la sección 4.

## Risks

- Riesgo global MEDIUM: en el escenario soportado sin registro de ejecución, el `.json` puede violar el contrato o requerir conteos no fundamentados. La skill fallaría su propia verificación tras 2 ciclos y no guardaría nada (modo seguro: no produce salida inválida, pero tampoco entrega resultado).
- Riesgo residual LOW de activación inadecuada: la descripción es precisa pero densa en límites negativos.

---

# Reviewer Findings

## Intent Review

### Findings

- [INFO] METADATA_COMPLETENESS: El frontmatter cumple la especificación de Agent Skills: name 'qa-retro' válido (minúsculas, guion simple, coincide con el nombre del directorio), description con 531 caracteres (<1024) y metadata (version, stage: 'retro') coherente con el cuerpo. — Evidencia: SKILL.md, frontmatter líneas 1-9.
- [INFO] PURPOSE_CLARITY: El propósito está declarado explícitamente: la introducción y la sección 1 definen qué produce la skill (retrospectiva .md y .json), sus entradas, su alcance dentro/fuera y el porqué del diseño. — Evidencia: SKILL.md, introducción (línea 13) y sección '1. Alcance' (líneas 15-28).
- [INFO] OBJECTIVE_CLARITY: Los criterios de éxito están definidos y son verificables: la sección 9 lista cinco condiciones observables y el comportamiento tras 2 ciclos de corrección fallidos. — Evidencia: SKILL.md, sección '9. Definición de terminación' (líneas 102-112).
- [INFO] SCOPE_DEFINITION: El alcance es consistente con la metadata y la descripción: 'etapa 08', stage 'retro' y la restricción de no modificar el reporte ni asignar responsables aparecen en descripción, alcance y restricciones. — Evidencia: SKILL.md, líneas 3, 23-26 y 94.
- [INFO] METADATA_OPTIONAL: No se declara el campo opcional 'license' en el frontmatter; la especificación lo marca como opcional, por lo que no invalida la definición. — Evidencia: SKILL.md, frontmatter (líneas 1-9).

### Recommendations

- Añadir el campo opcional 'license' al frontmatter para completar la metadata de la skill.
- Mantener la descripción actual: declara qué hace, cuándo usarla, qué necesita y qué no hace, dentro del límite de 1024 caracteres.
- Mantener la sección 9 como criterios de éxito: sus condiciones son objetivas y comprobables por un revisor externo.

---

## Instruction Review

### Findings

- [WARNING] INSTRUCTION_DETERMINISM: La condición de parada «el archivo ... no contiene métricas» no define qué métricas son obligatorias ni un umbral mínimo: dos ejecuciones ante el mismo reporte pueden decidir de forma distinta si continúan o se detienen. — Evidencia: SKILL.md, sección '2. Entradas', línea 34.
- [WARNING] MISSING_OPERATIONAL_GUIDANCE: El registro de ejecución es opcional, pero el paso 3 deriva de él 'escenarios con más de un intento' y el checklist exige que los conteos coincidan con las listas; sin registro, las instrucciones no indican el valor a reportar. — Evidencia: SKILL.md, líneas 35, 46, 77 y 83.
- [WARNING] INSTRUCTION_COMPLETENESS: La fecha de las acciones se recibe sin formato impuesto, mientras que el contrato JSON solo acepta 'No declarado' o un patrón AAAA-MM-DD; no se indica cómo normalizar la fecha informada. — Evidencia: SKILL.md, sección 3 paso 7 (línea 50); assets/retro-schema.json (línea 72).
- [INFO] INSTRUCTION_ORGANIZATION: Buena estructura ejecutiva: flujo numerado de 11 pasos con orden lógico, vocabulario de datos ausentes y checklist previa al guardado con máximo explícito de 2 ciclos de corrección. — Evidencia: SKILL.md, secciones 3, 5 y 6.
- [INFO] DESCRIPTION_ALIGNMENT: La descripción es consistente con el cuerpo instruccional: disparadores, entradas requeridas y límites coinciden con las secciones 1, 2 y 7. — Evidencia: SKILL.md, línea 3 frente a líneas 23-26, 32-40 y 94.
- [INFO] TRIGGER_DESCRIPTION: La descripción sigue las prácticas de activación: imperativo ('Usar cuando el usuario pida...'), términos de disparo, requisitos previos y límites declarados. — Evidencia: SKILL.md, línea 3; reference/skill_description.md.

### Recommendations

- Definir el conjunto mínimo de métricas que el reporte de QA debe contener para superar la validación de entrada (por ejemplo % PASS, recomendación y hallazgos abiertos) y detallar el comportamiento cuando falte alguna.
- Especificar el valor de 'escenarios con más de un intento' cuando no se aporta registro de ejecución (0 explícito o 'No declarado') y alinearlo con el contrato de assets/retro-schema.json.
- Restringir el formato de la fecha de las acciones a AAAA-MM-DD o 'No declarado' en la sección 3, para que el contrato JSON sea siempre satisfacible.
- Mantener el flujo numerado y la checklist de verificación: son la base del determinismo de la skill.

---

## QA Review

### Findings

- [ERROR] OUTPUT_CONTRACT: El contrato assets/retro-schema.json exige resumen.hallazgos_abiertos y resumen.escenarios_reintentados como enteros >= 0 sin alternativa, pero la skill declara el registro de ejecución como opcional y su vocabulario de datos ausentes obliga a 'No declarado'. En el escenario soportado sin registro de ejecución, el .json o viola el esquema o la skill debe inventar un conteo, contradiciendo su propia regla de no inventar datos. — Evidencia: assets/retro-schema.json líneas 15-22; SKILL.md sección 2 línea 35, sección 6 y sección 5 línea 78.
- [WARNING] EVALUATION_METHODOLOGY: El checklist exige 'Los conteos del resumen coinciden con las listas', pero no se define la fuente de hallazgos_abiertos ni cómo se contabilizan cuando el reporte no los declara; el criterio no es verificable de forma unívoca. — Evidencia: SKILL.md sección 5 (línea 77) y sección 3 paso 2 (línea 45).
- [WARNING] OUTPUT_DETERMINISM: La regla 'máximo 2 ciclos de corrección y luego no guardar nada' no indica qué hacer con archivos ya escritos si el primer ciclo guardó parcialmente: la sección 4 prohíbe borrar, pero el paso 10 exige no guardar nada. — Evidencia: SKILL.md sección 3 paso 10 (línea 53) y sección 4 (línea 68).
- [INFO] HALLUCINATION_PREVENTION: Prevención de alucinación sólida: toda causa exige evidencia o queda 'No declarado', todo punto cita métrica/ID, las acciones trazan a un evidencia_id y existe vocabulario cerrado para datos ausentes y sensibles. — Evidencia: SKILL.md secciones 3, 6 y 7.
- [INFO] PROGRESSIVE_DISCLOSURE: Contexto eficiente y descubrimiento progresivo: SKILL.md con 117 líneas concentra el flujo esencial y externaliza plantilla y contrato en assets/ referenciados en la sección 10. — Evidencia: SKILL.md sección 10; paso 9 (línea 52).
- [INFO] TESTABILITY: Alta testabilidad general: la definición de terminación lista cinco condiciones observables verificables sin ejecutar la skill. — Evidencia: SKILL.md sección 9 (líneas 102-112).

### Recommendations

- Ampliar assets/retro-schema.json para permitir 'No declarado' en hallazgos_abiertos y escenarios_reintentados, o exigir en la skill que esos datos siempre estén presentes en el reporte de entrada, de modo que el contrato sea siempre satisfacible.
- Definir en la skill la fuente y el método de cálculo de cada conteo del resumen, para que la verificación del checklist sea objetiva y reproducible.
- Aclarar en la sección 3 el procedimiento de rollback o de no escritura parcial cuando fallan los 2 ciclos de corrección, sin entrar en conflicto con la prohibición de borrar de la sección 4.
- Añadir una validación automática (script o reglas explícitas) que compruebe el .json contra el esquema y los conteos contra las listas, en lugar de depender solo del recorrido manual del checklist.

---

## Eval Results Review *(Optional)*

### Findings

- No ejecutado: no existen resultados de ejecución (solo `evals/evals.json`). Execution Quality = NOT ASSESSED.

### Recommendations

- N/A (sin revisión de ejecución).

---

# Validation Summary

| Validation | Status |
|------------|--------|
| Assessment Schema | PASSED |
| Required Artifacts | PASSED (3/3 revisores de diseño) |
| Reviewer Completion | 3/3 design COMPLETED; eval SKIPPED |
| Repair Attempts | 0 |

Missing Artifacts:

- Ninguno (eval-review.json no aplica: revisión de diseño únicamente).

Validation Errors:

- Ninguno.

---

# Resource Consumption

| Component | Input Tokens | Output Tokens | Total Tokens | Time (s) |
|-----------|-------------:|--------------:|-------------:|---------:|
| Intent Reviewer | 0 | 0 | 0 | 0 |
| Instruction Reviewer | 0 | 0 | 0 | 0 |
| QA Reviewer | 0 | 0 | 0 | 0 |
| Eval Results Reviewer | N/A | N/A | N/A | N/A |
| Assessment Aggregator | 0 | 0 | 0 | 0 |
| Framework Total | 0 | 0 | 0 | 0 |

> No se midió el consumo de recursos en esta ejecución (valores registrados en 0).

---

# Final Recommendation

**Decision**

- APPROVED

---

# Assessment Artifacts

| Artifact | Location |
|----------|----------|
| Skill Assessment | framework-assessment/qa-retro-assessment/skill-quality-report.json |
| Eval Assessment | N/A |
| Skill Assessment Executive Report | framework-assessment/qa-retro-assessment/skill-quality-report.md |
