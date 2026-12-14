
# Skill Quality Assessment Report

---

## Assessment Summary

| Property | Value |
|----------|-------|
| Skill | qa-implementacion (etapa 05, v1.1.0) |
| Framework | Skill Quality Assurance Framework |
| Assessment Date | 2026-12-14 (UTC) |
| Assessment Run ID | trz-20261214-agnostico-v3 |
| trace_id | trz-20261214-agnostico-v3 |
| Workflow Health | PASS |
| Overall Recommendation | APPROVED WITH IMPROVEMENTS |

---

# Overall Scores

| Dimension | Score |
|-----------|------:|
| Design Quality | 83 |
| Execution Quality | NOT ASSESSED |
| Overall Quality | 83 |
| Risk Level | MEDIUM |

*Design Quality, Overall Quality, Overall Risk y Final Recommendation calculados con `scripts/calculator.py` (oficial). No existe `eval.json`, por lo que no se calculó puntuación de ejecución.*

---

# Skill Classification

| Property | Value |
|----------|-------|
| Domain | QA / Automatización de pruebas |
| Capability | Implementación de los escenarios aprobados en el Gate humano (registro mapeo-archivo y datos sintéticos) |

---

# Reviewer Summary

| Reviewer | Status | Score | Risk |
|----------|--------|------:|------|
| Intent Reviewer | COMPLETED | 78 | MEDIUM |
| Instruction Reviewer | COMPLETED | 86 | MEDIUM |
| QA Reviewer | COMPLETED | 85 | MEDIUM |
| Eval Results Reviewer | SKIPPED | N/A | N/A |

---

# Executive Findings

## Strengths

- Estructura mínima completa: frontmatter con `name`, `description` y `metadata`, y las 10 secciones del cuerpo presentes y referenciando recursos que existen en disco (intent-review).
- Descripción del frontmatter que declara propósito, cuándo usar la skill, entradas obligatorios y límites explícitos, coherente con el alcance del cuerpo (intent-review).
- La regla de conteo «aprobados = implementados + no implementados» está completa y testeable en cuatro puntos del documento y está respaldada por plantilla y esquema (intent-review, instruction-review).
- Las reglas del taller de automatización están respaldadas con contexto ejecutable («Por qué») en lugar de enunciados secos (qa-review).
- Progressive disclosure correcto: plantilla y esquema viven fuera de SKILL.md con carga explícita; SKILL.md se mantiene en 136 líneas, muy por debajo del límite de 500 (qa-review).
- Description dentro del límite (668 < 1024 caracteres), con «Usar cuando...», intención del usuario, entradas obligatorias y límites declarados (instruction-review).

## Weaknesses

- La regla «toda salida termina en una decisión» no está testeable de punta a punta: la opción «pregunta A)/B)» no está en el flujo (sección 3), en la terminación (sección 9) ni en el enum `estado` del esquema (intent-review, instruction-review, qa-review).
- La regla «apagar un test no es arreglarlo» omite la variante «tolerancia ampliada» (y reintentos que oculten fallos) exigida por el estándar común §8 (intent-review, instruction-review).
- La regla «toda prueba silenciada sale con un ticket y su causa raíz» quedó como prohibición sin salida: sin campo de ticket ni causa raíz en plantilla/esquema, y `motivo` admite `No declarado` (intent-review, instruction-review, qa-review).
- La regla de orden negocio→suite no aparece en el checklist (sección 5) ni en la terminación (sección 9), y choca con la deducción del lenguaje del paso 1 (intent-review, instruction-review).
- El esquema no exige `convenciones` aunque plantilla y checklist lo declaran obligatorio; dos verdades de salida en conflicto (qa-review).
- Los puntos binarios del gate (JSON válido, conteo, coincidencia .md/.json) no tienen mecanismo de verificación (qa-review).
- Orden de filas del mapeo no definido, pese a la exigencia de determinismo del estándar común (instruction-review, qa-review).
- Comportamiento no definido ante escenarios sin `CP-xxx`, lo que presiona a inventar identificadores (qa-review).

## Risks

- Riesgo general: **MEDIUM**. Un agente puede cerrar (y guardar) un ciclo sin comprobar el orden de lectura, aceptar pruebas con tolerancia ampliada o registrar deuda sin causa raíz.
- Contrato de salida ambiguo: una ejecución que emita la pregunta A)/B) quedaría sin representación en el esquema.
- Gate dependiente de autocomprobación sin validador disponible (`allowed-tools` no incluye ejecución).
- Falta de caso de referencia canónico y de trazabilidad de las reglas §8 del estándar común, lo que dificulta detectar desalineaciones futuras.
- Execution Quality **NOT ASSESSED**: sin `eval.json` no hay evidencia de comportamiento en ejecución.

---

# Reviewer Findings

## Intent Review

*Origen: `qa-implementacion-assessment/intent-review.json` — score 78, risk MEDIUM, status PARTIAL.*

### Findings

- **[INFO][STRUCTURE]** La skill cumple la estructura mínima: frontmatter con name, description y metadata, y las 10 secciones del cuerpo están presentes y referencian recursos que existen en disco.
  - Evidencia: Líneas 1-9 (frontmatter: name: qa-implementacion, metadata.version "1.1.0") y líneas 135-136 ("assets/implementacion-template.md", "assets/implementacion-schema.json", ambos verificados en el repositorio).
- **[INFO][DESCRIPTION_QUALITY]** La descripción del frontmatter declara propósito, cuándo usar la skill, entradas obligatorias y límites explícitos, y coincide con el cuerpo (alcance y fuera de alcance).
  - Evidencia: Línea 3: "Implementa la automatización de los escenarios aprobados en el Gate humano, sin nombrar herramientas... Requiere la ruta de los escenarios aprobados (.json), el nombre de la herramienta de automatización y la ruta absoluta de la suite. No ejecuta pruebas ni aprueba escenarios." Coincide con líneas 23-27.
- **[INFO][OBJECTIVE_CLARITY]** La regla de conteo «aprobados = implementados + no implementados» está completa y es testeable: aparece en el flujo, en la checklist, en las restricciones, en los gotchas y en los criterios de terminación, con los tres números exigidos en el registro.
  - Evidencia: Línea 87: "El conteo cuadra: escenarios aprobados = implementados + no implementados, y los tres números están en el registro."; línea 106 (Restricciones/Debe); línea 115 (gotcha «Cuenta antes de cerrar»); línea 124 (sección 9).
- **[INFO][OBJECTIVE_CLARITY]** La regla «apagar un test no es arreglarlo» está clara y testeable en tres puntos independientes: checklist de guardado, restricción «No hará» y criterio de terminación.
  - Evidencia: Línea 88: "Ninguna prueba quedó deshabilitada, saltada (`skip`/`xfail`) ni sin aserción."; línea 106: "Dejar pruebas deshabilitadas, saltadas o sin aserción" (No hará); línea 125: "ninguna prueba quedó deshabilitada, saltada ni sin aserción".
- **[WARNING][OBJECTIVE_CLARITY]** La regla de orden negocio→suite (leer escenarios aprobados antes que la suite) solo está en el paso 2 del flujo: no aparece en la lista de verificación de la sección 5 ni en los criterios de terminación de la sección 9, por lo que un ciclo de verificación puede cerrar (y guardar) sin comprobarla. La regla no queda testeable en el QA gate de la etapa.
  - Evidencia: Línea 47: "**Leer los escenarios aprobados, antes que la suite.**... **Por qué (order Planner):** primero las reglas de negocio, después el código...". Las secciones 5 (líneas 75-91) y 9 (líneas 117-127) no contienen ningún punto sobre el orden de lectura.
- **[WARNING][OBJECTIVE_CLARITY]** La regla «toda salida termina en una decisión» está solo parcialmente testeable: la checklist la aplica únicamente a los escenarios, no al resto de la salida (resumen, recomendaciones, hallazgos). Además, el gotcha exige «una pregunta A)/B)» como alternativa válida, pero ni la plantilla ni el flujo definen dónde se emite esa pregunta ni cómo se espera (el estándar exige emitirla y esperar).
  - Evidencia: Línea 114: "Si el mapeo o una recomendación terminan en «Documentar el comportamiento observado», falta una decisión: `implementado`, `no implementado` con motivo, o una pregunta A)/B)."; línea 89 solo cubre escenarios: "Ningún escenario quedó solo documentado...". Plantilla (assets/implementacion-template.md) no tiene sección de recomendaciones ni de preguntas A)/B). Estándar común línea 66: "Ante una salida que no decide, emite una pregunta con opciones A) y B) y espera."
- **[WARNING][CONSISTENCY]** La regla «toda prueba silenciada sale con un ticket y su causa raíz» no quedó incorporada de forma verificable: ni la checklist ni la plantilla/schema exigen ticket ni causa raíz, y el `motivo` de un escenario no implementado puede ser `No declarado`, lo que permite registrar deuda sin causa raíz —justamente lo que la regla busca evitar.
  - Evidencia: Línea 99: "| Escenario sin implementar | `no implementado` + motivo |" y línea 56 ("estado (`implementado`, o `no implementado` con motivo)") no exigen causa raíz; assets/implementacion-template.md línea 29: "| `<motivo>` o `No declarado` |"; assets/implementacion-schema.json línea 37: "motivo": "Obligatorio si estado = 'no implementado'; 'No declarado' si no se informó.". Estándar común línea 70: "Toda prueba silenciada sale con un ticket y su causa raíz."
- **[WARNING][CONSISTENCY]** El estándar común considera «tolerancia ampliada» como forma de silenciar una prueba, y la skill no la menciona en ninguna de sus prohibiciones: solo cubre deshabilitadas, saltadas y sin aserción. Una prueba con tolerancia ampliada (p. ej. umbral de flaky ampliado) pasaría todas las verificaciones de la sección 5 y de la sección 9.
  - Evidencia: SKILL.md líneas 88, 113 y 125 solo nombran «deshabilitada, saltada (`skip`/`xfail`) ni sin aserción». 01-estandar-comun.md línea 69: "Una prueba deshabilitada, saltada, sin aserción o con tolerancia ampliada ya no verifica nada, pero sigue reportando como si verificara."
- **[INFO][CONSISTENCY]** La regla «al diagnosticar un fallo, revisa primero todo lo que cambió y después el resultado» (estándar común, sección 8) no aparece en la skill. Probablemente sea aceptable porque la etapa 05 no diagnostica fallos (la ejecución es otra etapa), pero la omisión no está declarada, lo que deja una ambigüedad sobre si la skill debe aplicarla.
  - Evidencia: 01-estandar-comun.md línea 68: "Al diagnosticar un fallo, revisa primero todo lo que cambió y después el resultado."; ninguna coincidencia en SKILL.md.
- **[INFO][AMBIGUITY]** Inconsistencia menor interna: el gotcha «Documentar no es decidir» menciona «una recomendación» como posible salida de la skill, pero la plantilla y el schema no contienen sección alguna de recomendaciones, por lo que la regla aplica a un elemento que esta skill no produce.
  - Evidencia: Línea 114: "Si el mapeo o una recomendación terminan en «Documentar el comportamiento observado»..."; assets/implementacion-template.md solo define las secciones 1-6 (Resumen, Mapeo, No implementados, Hallazgos, Convenciones, Datos ausentes).

### Recommendations

- Añadir el orden negocio→suite a la checklist de la sección 5 y a los criterios de terminación de la sección 9 para que sea testeable en el QA gate.
- Ampliar «toda salida termina en una decisión» más allá de los escenarios y definir en el flujo el mecanismo de «pregunta A)/B) y espera» que exige el estándar común.
- Exigir causa raíz (y ticket opcional) en el motivo de `no implementado`; no aceptar `No declarado` como motivo efectivo sin registrarlo como hallazgo.
- Incluir «tolerancia ampliada» entre las formas prohibidas de silenciar una prueba en las secciones 5, 7, 8 y 9.
- Declarar la no aplicación (o incorporación) de la regla de diagnóstico «cambios primero» en la etapa de implementación.
- Coherencia menor: alinear el gotcha «Documentar no es decidir» con las salidas que esta skill realmente produce.

---

## Instruction Review

*Origen: `qa-implementacion-assessment/instruction-review.json` — score 86, risk MEDIUM, status PASS.*

### Findings

- **[WARNING][VALIDATION]** La regla «toda salida termina en una decisión» está incorporada con la prohibición literal de «Documentar el comportamiento observado», pero la tercera opción que admite el gotcha («una pregunta A)/B)») no tiene instrucción de emisión ni está contemplada en el flujo (sección 3) ni en la definición de terminación (sección 9), y el checklist de la sección 5 solo admite los estados `implementado`/`no implementado`. Un agente no sabe cuándo emitir la pregunta, cómo formarla ni si la skill termina (o se detiene) mientras espera la respuesta; además el gotcha menciona «una recomendación» que quede en «Documentar...», pero la salida de la sección 4 no incluye recomendaciones.
  - Evidencia: L114: «Documentar no es decidir. Si el mapeo o una recomendación terminan en «Documentar el comportamiento observado», falta una decisión: `implementado`, `no implementado` con motivo, o una pregunta A)/B).» | L89: «Ningún escenario quedó solo documentado: todos terminan en `implementado` o `no implementado` con motivo.» | L119-127 (sección 9): los criterios de terminación no contemplan un estado de «pregunta pendiente».
- **[WARNING][VALIDATION]** La regla «Apagar un test no es arreglarlo» se transcribió de forma incompleta respecto del estándar común: cubre pruebas deshabilitadas, saltadas (`skip`/`xfail`) y sin aserción, pero omite la variante «tolerancia ampliada» (y reintentos que ocultan el fallo) que el estándar lista explícitamente. Un gate que no detecta tolerancia ampliada aprueba una prueba debilitada que ya no verifica nada, justo el fallo que la regla pretende evitar.
  - Evidencia: L88: «Ninguna prueba quedó deshabilitada, saltada (`skip`/`xfail`) ni sin aserción.» | L125: «ninguna prueba quedó deshabilitada, saltada ni sin aserción;» | 01-estandar-comun.md L69: «Una prueba deshabilitada, saltada, sin aserción o con tolerancia ampliada ya no verifica nada, pero sigue reportando como si verificara.»
- **[WARNING][VALIDATION]** La regla «Toda prueba silenciada sale con un ticket y su causa raíz» quedó convertida en una prohibición absoluta con una salida alternativa («no implementado» con `motivo`), sin mecanismo de ticket y sin usar el vocabulario «causa raíz» del estándar. La prohibición es más estricta que el estándar, lo cual es aceptable, pero la divergencia no está declarada y «motivo» (que además puede quedar como `No declarado`) es más débil que «causa raíz»: no exige identificar por qué la prueba quedó sin cubrir.
  - Evidencia: L113: «Apagar un test no es arreglarlo. ... Lo que no se puede automatizar va como `no implementado` con motivo.» | L99: «| Escenario sin implementar | `no implementado` + motivo |» | 01-estandar-comun.md L70: «Toda prueba silenciada sale con un ticket y su causa raíz.»
- **[WARNING][VALIDATION]** La regla de orden negocio→suite (recién incorporada) choca con otro camino instruccional: el paso 1 manda «Aplica la sección 2», y la sección 2 permite deducir el lenguaje «de los archivos existentes en la ruta de la suite», lo que obliga a leer la suite antes que los escenarios aprobados, justo lo que la regla de orden prohíbe. La instrucción de orden no aclara si la deducción del lenguaje cuenta como «leer la suite», por lo que dos agentes pueden ejecutar el flujo en orden distinto.
  - Evidencia: L46: «**Validar entradas.** Aplica la sección 2. No inicies sin las tres entradas obligatorias.» | L38: «Si no se declara, se deduce solo de los archivos existentes en la ruta de la suite;» | L47: «**Leer los escenarios aprobados, antes que la suite.** ... si se lee la suite antes, lo que ella no cubre se vuelve el comportamiento esperado»
- **[INFO][VALIDATION]** Referencia interna ambigua: el ítem del checklist dice «aparece en la sección 3» sin indicar de qué documento. La sección 3 de este SKILL.md es «Flujo de ejecución»; la sección 3 de la plantilla referenciada es «No implementados». Un agente puede buscar en el lugar equivocado y dar el ítem por cumplido sin verificar el registro.
  - Evidencia: L81: «Todo escenario con estado `no implementado` tiene motivo en el mapeo y aparece en la sección 3.» | L44: «## 3. Flujo de ejecución» | assets/implementacion-template.md L25: «## 3. No implementados»
- **[INFO][VALIDATION]** Falta de trazabilidad: la skill cita explícitamente «Estándar común, sección 7» para la regla de agnosticismo, pero las reglas nuevas del taller de automatización (sección 8) se incorporan sin ninguna cita, pese a estar repartidas en los pasos 2 y 6 del flujo, el checklist, la sección 7 y los gotchas. Al actualizar el estándar será difícil localizar qué puntos dependen de esa sección y detectar desalineaciones futuras como las anteriores.
  - Evidencia: L29: «Por qué: recibir la herramienta como entrada mantiene el framework agnóstico (Estándar común, sección 7)» | Reglas de la sección 8 presentes en L47, L87, L89, L113-L115 sin cita al estándar.
- **[INFO][VALIDATION]** Determinismo parcial: se define el identificador de cada prueba y los IDs de origen, pero no se define el orden de las filas del mapeo (sección 2 del registro), pese a que el estándar común exige «Orden de filas e IDs definido». Dos ejecuciones pueden producir el mismo contenido con filas en distinto orden, lo que dificulta comparar versiones del registro.
  - Evidencia: L56: «Cada escenario aprobado queda con: ID, sus `CP-xxx` de origen, archivo, identificador de la prueba, herramienta declarada y estado...» (sin orden de filas) | 01-estandar-comun.md L39: «Orden de filas e IDs definido.»
- **[INFO][VERIFICATION]** La description cumple los límites (668 caracteres < 1024), usa «Usar cuando...», lista cuatro frases de intención del usuario, declara las tres entradas obligatorias y acota lo que no hace; sin embargo abre describiendo mecanismos internos (framework, lenguaje y ruta recibidos como entrada, código, mapeo y registro producidos) antes que la intención del usuario, y su primera cláusula es más de implementación que de propósito.
  - Evidencia: L3: «Implementa la automatización de los escenarios aprobados en el Gate humano, sin nombrar herramientas: el framework de automatización, el lenguaje y la ruta de la suite se reciben como entrada, y la skill produce el código, el mapeo escenario-archivo y el registro de datos sintéticos.»
- **[INFO][VALIDATION]** Alineación description↔cuerpo parcial: la description se ancla en «el Gate humano», término que no aparece en ningún punto del cuerpo; el cuerpo usa «etapa de Diseño» para la misma etapa. No es una contradicción funcional, pero obliga a interpretar sin definición y puede diluir la activación cuando el usuario evoque una u otra expresión.
  - Evidencia: L3: «...los escenarios aprobados en el Gate humano...» | L25: «Aprobar o rechazar escenarios (etapa de Diseño).»

### Recommendations

- Integrar la opción «pregunta A)/B)» en el flujo (sección 3), en la terminación (sección 9) y en el checklist (sección 5) para que «toda salida termina en una decisión» sea determinista de punta a punta.
- Completar la regla «apagar un test no es arreglarlo» con la variante «tolerancia ampliada/reintentos» del estándar común §8 en checklist y terminación.
- Alinear el vocabulario de pruebas silenciadas con el estándar: exigir causa raíz (y declarar la ausencia o presencia de ticket) en lugar del solo `motivo`.
- Resolver la contradicción de orden negocio→suite en la deducción del lenguaje (sección 2 vs paso 2), fijando la secuencia exacta de lecturas.
- Sustituir la referencia ambigua «la sección 3» (L81) por «sección 3 del registro (plantilla)».
- Citar «Estándar común, sección 8» en los puntos donde se aplican sus reglas y definir el orden de filas del mapeo por `ESC-nnn` ascendente.
- Reordenar la description poniendo la intención del usuario primero y unificar el término «Gate humano» / «etapa de Diseño» entre description y cuerpo.

---

## QA Review

*Origen: `qa-implementacion-assessment/qa-review.json` — score 85, risk MEDIUM, status PARTIAL.*

### Findings

- **[INFO][CONTEXT_QUALITY]** Fortaleza: las reglas del taller de automatización (sección 8 del estándar común) están respaldadas con contexto ejecutable («Por qué») en lugar de enunciados secos, lo que reduce la interpretación libre durante la ejecución.
  - Evidencia: SKILL.md:47 «**Por qué (order Planner):** primero las reglas de negocio, después el código; si se lee la suite antes, lo que ella no cubre se vuelve el comportamiento esperado...»; SKILL.md:113 «Apagar un test no es arreglarlo... no verifica nada y aun así reporta cobertura»; SKILL.md:115 «Cuenta antes de cerrar... sin esos tres números, la cobertura es una afirmación sin evidencia».
- **[INFO][PROGRESSIVE_DISCLOSURE]** Fortaleza: el material de apoyo voluminoso (plantilla y esquema del registro) vive fuera de SKILL.md con condición de carga explícita; SKILL.md se mantiene en 136 líneas, muy por debajo del límite de 500.
  - Evidencia: SKILL.md:57 «Usa `assets/implementacion-template.md` y `assets/implementacion-schema.json`. Conserva sus secciones y campos.»; SKILL.md:133-136 sección «10. Recursos».
- **[WARNING][OUTPUT_CONTRACT]** La regla «toda prueba silenciada sale con un ticket y su causa raíz» (sección 8 del estándar común) quedó respaldada solo como prohibición, no como salida: la skill prohíbe pruebas deshabilitadas/saltadas pero no define ticket, ni causa raíz, ni qué hacer si el inventario detecta pruebas ya silenciadas en la suite existente. El registro no tiene campo donde registrarlas.
  - Evidencia: SKILL.md:88 «Ninguna prueba quedó deshabilitada, saltada (`skip`/`xfail`) ni sin aserción»; SKILL.md:113 prohíbe silenciar; SKILL.md:48 (paso 3, inventario) no contempla pruebas silenciadas preexistentes; `assets/implementacion-schema.json` no define ningún campo de ticket o causa raíz.
- **[WARNING][OUTPUT_CONTRACT]** Inconsistencia entre las tres vías de decisión que declara la skill y el contrato de salida: la skill admite terminar en «una pregunta A)/B)», pero el esquema solo permite `implementado` y `no implementado`, y la definición de terminación (sección 9) solo contempla esos dos estados. Una ejecución que emita la pregunta quedaría sin representación en el contrato.
  - Evidencia: SKILL.md:114 «falta una decisión: `implementado`, `no implementado` con motivo, o una pregunta A)/B)»; `assets/implementacion-schema.json:36` «"estado": { "enum": ["implementado", "no implementado"] }»; SKILL.md:117-127 (gate solo con implementado/no implementado).
- **[WARNING][OUTPUT_CONTRACT]** El esquema no exige `convenciones` aunque la plantilla y el checklist la declaran obligatoria: un `.json` puede ser válido según el esquema e incumplir la lista de verificación, dejando dos verdades de salida en conflicto.
  - Evidencia: `assets/implementacion-schema.json:5` «required": ["etapa", "origen", "herramienta", "suite", "fecha", "resumen", "mapeo", "no_implementados", "secretos", "datos_ausentes"] (sin `convenciones`); SKILL.md:82 «Las convenciones observadas quedaron registradas con su evidencia, o `No disponible`»; `assets/implementacion-template.md` sección 5.
- **[WARNING][OVERALL_TESTABILITY]** Los puntos binarios del gate dependen de autocomprobación sin mecanismo de verificación especificado: «el `.json` es JSON válido», «el conteo cuadra» y «el `.md` coincide con el `.json`» no tienen procedimiento ni herramienta, y las `allowed-tools` no incluyen ejecución, por lo que el agente no puede correr un validador.
  - Evidencia: SKILL.md:73 «comprueba que ambos archivos existen... y que el `.json` es JSON válido»; SKILL.md:87 y 124 (conteo N = M + X); SKILL.md:90 «El `.json` es válido y coincide con el `.md`»; SKILL.md:8 «allowed-tools: Read Write Glob Grep»; `gates/qa-gates.md:57` indica que `herramientas/check_skill.py` «no está en el material».
- **[WARNING][EXECUTION_DETERMINISM]** No se define el orden de las filas del mapeo ni de los registros de salida, pese a que el estándar común (sección 4, Determinismo) exige «Orden de filas e IDs definido»: dos ejecuciones con la misma entrada pueden producir archivos distintos.
  - Evidencia: SKILL.md:56 «Registrar el mapeo» (sin criterio de orden); `assets/implementacion-template.md:17-21` (tabla de mapeo sin orden especificado); `assets/implementacion-schema.json:24-45` (array `mapeo` sin orden). Estándar común:01-estandar-comun.md:39 «Orden de filas e IDs definido».
- **[WARNING][HALLUCINATION_PREVENTION]** Comportamiento no definido cuando un escenario aprobado no trae casos `CP-xxx` de origen: el esquema exige al menos un CP con patrón cerrado y el vocabulario de datos ausentes no contempla ese caso, lo que presiona al agente a inventar el identificador de caso de origen.
  - Evidencia: SKILL.md:51 «precondiciones y pasos del caso de origen `CP-xxx`»; `assets/implementacion-schema.json:32` «casos_origen: { "minItems": 1, "items": { "pattern": "^CP-[0-9]{3}$" } }»; SKILL.md:93-100 (vocabulario sin entrada para «escenario sin CP-xxx»).
- **[INFO][HALLUCINATION_PREVENTION]** El `motivo` de los escenarios `no implementado` es texto libre sin exigencia de fuente, mientras que el estándar común (sección 5) pide que toda observación cite su fuente; el motivo podría quedar como afirmación sin evidencia observable.
  - Evidencia: `assets/implementacion-schema.json:37` «motivo: { "type": "string", "description": "Obligatorio si estado = 'no implementado'; 'No declarado' si no se informó." }»; SKILL.md:56 (registro del mapeo con motivo); 01-estandar-comun.md:45 «Toda observación cita su fuente: sección del documento, elemento leído, o ID existente».
- **[INFO][EVALUATION_METHODOLOGY]** No hay caso de referencia con entrada y salida esperada para el registro completo; la verificación depende de comparar la salida contra la plantilla sin un ejemplo canónico que sirva de acepción compartida.
  - Evidencia: SKILL.md:133-136 (solo lista los recursos `assets/`); `assets/implementacion-template.md:21` (una única fila de ejemplo, sin registro completo ni escenario de entrada); 01-estandar-comun.md:51 «Al menos un caso de referencia con entrada y salida esperada».
- **[INFO][EVALUATION_METHODOLOGY]** La regla de orden negocio→suite es un criterio de proceso sin rastro verificable en la salida: un revisor externo no puede comprobarla a partir del registro, solo confiar en la autodeclaración del agente.
  - Evidencia: SKILL.md:47 «**Leer los escenarios aprobados, antes que la suite.**»; el registro (`assets/implementacion-template.md`) no incluye ningún campo que evidencie el orden de lectura ni qué archivo se leyó primero.
- **[INFO][CONTEXT_QUALITY]** Repetición deliberada de las reglas de conteo y de pruebas no deshabilitadas en cuatro puntos del documento; refuerza el gate, pero incrementa el consumo de tokens de una instrucción que ya está en el checklist.
  - Evidencia: SKILL.md:87 y SKILL.md:106 y SKILL.md:115 y SKILL.md:124 (conteo aprobados = implementados + no implementados); SKILL.md:88, 106 y 125 (pruebas deshabilitadas/saltadas/sin aserción).

### Recommendations

- Respaldar la regla «toda prueba silenciada sale con un ticket y su causa raíz» con un campo en el registro (plantilla + esquema) y un procedimiento para pruebas silenciadas detectadas en el inventario de la suite existente.
- Resolver la inconsistencia entre la «pregunta A)/B)» de la sección 8, el enum `estado` del esquema y la definición de terminación de la sección 9.
- Añadir `convenciones` a `required` del esquema para alinear el contrato con el checklist de la sección 5.
- Especificar el orden de las filas del mapeo (`ESC-nnn` ascendente) en plantilla, checklist y esquema, según el estándar común sección 4.
- Definir el comportamiento ante escenarios sin `CP-xxx` (`No declarado`) en el vocabulario de datos ausentes y en el esquema, evitando la invención de identificadores.
- Proveer un mecanismo de verificación mecánica (script en `scripts/`) o un procedimiento manual detallado para JSON válido, igualdad de conteos y coincidencia .md/.json.
- Añadir un caso de referencia con entrada y salida esperada en `assets/` para el registro completo.
- Exigir que el motivo de `no implementado` cite su fuente observable o admita `No declarado`.

---

## Eval Results Review *(Optional)* — SKIPPED

*No existe `eval.json`: la revisión de ejecución no fue solicitada. Execution Quality = **NOT ASSESSED**.*

### Findings

- N/A — revisor no ejecutado (SKIPPED).

### Recommendations

- N/A — revisor no ejecutado (SKIPPED).

---

# Validation Summary

| Validation | Status |
|------------|--------|
| Assessment Schema | PASSED |
| Required Artifacts | PASSED |
| Reviewer Completion | PASSED (3/4 revisores COMPLETED; eval_review SKIPPED) |
| Repair Attempts | 0 |

Missing Artifacts:

- Ninguno (los artefactos requeridos existen y son válidos; `eval-assessment.json` es opcional y no existe).

Validation Errors:

- Ninguna.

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

---

# Final Recommendation

**Decision**

- APPROVED
- **APPROVED WITH IMPROVEMENTS** ← decisión del framework (calculada por `scripts/calculator.py`)
- REQUIRES REVISION
- NOT APPROVED

*Riesgo general: MEDIUM. Design Quality: 83. Overall Quality: 83. Execution Quality: NOT ASSESSED.*

**Acciones recomendadas consolidadas (14)**

1. **[MEDIUM]** Hacer testeable la regla de orden negocio→suite: añadir un punto en la checklist de la sección 5 («Los escenarios aprobados se leyeron antes que la suite (sección 3.2)») y el mismo criterio en la terminación de la sección 9, y resolver la contradicción con la deducción del lenguaje (sección 2 vs paso 1/2) fijando la secuencia exacta: validar ruta y herramienta → leer escenarios → deducir lenguaje/inventariar suite. *(intent-review, instruction-review)*
2. **[MEDIUM]** Integrar la opción «pregunta A)/B)» en el flujo (sección 3), en la terminación (sección 9), en el checklist (sección 5) y en el contrato de salida (enum `estado` del esquema, p. ej. `pregunta_pendiente`), definiendo cuándo se emite, si bloquea el guardado y cómo se registra, para que «toda salida termina en una decisión» sea determinista de punta a punta. *(intent-review, instruction-review, qa-review)*
3. **[MEDIUM]** Alinear la regla «toda prueba silenciada sale con un ticket y su causa raíz» con el estándar común §8: exigir en el motivo de `no implementado` la causa raíz (no aceptar `No declarado` como motivo efectivo sin registrarlo como hallazgo), añadir un campo opcional `ticket` y una sección/campo `pruebas_silenciadas` (archivo, estado, ticket, causa raíz) en plantilla y esquema, más un procedimiento en el paso 3 para pruebas silenciadas detectadas en la suite existente. *(intent-review, instruction-review, qa-review)*
4. **[MEDIUM]** Completar la regla «apagar un test no es arreglarlo» con la variante «tolerancia ampliada» (y reintentos que oculten fallos) del estándar común §8 en el checklist de la sección 5, la restricción «No hará» de la sección 7, el gotcha de la sección 8 y el criterio de terminación de la sección 9. *(intent-review, instruction-review)*
5. **[MEDIUM]** Definir el orden de las filas del mapeo por `ESC-nnn` ascendente en la plantilla, el checklist de la sección 5 y la descripción del campo `mapeo` en el esquema, y citar «Estándar común, sección 8» en los puntos donde se aplican sus reglas (L47, L89/L114, L87/L115 y L113). *(instruction-review, qa-review)*
6. **[MEDIUM]** Añadir `convenciones` a `required` del esquema (permitiendo array vacío cuando no haya convenciones observadas) para alinear el contrato de salida con el checklist de la sección 5. *(qa-review)*
7. **[MEDIUM]** Definir el comportamiento ante escenarios sin `CP-xxx` declarado: añadir al vocabulario de datos ausentes la fila «Escenario sin `CP-xxx` declarado → `No declarado`», permitirlo en el esquema de `casos_origen` e indicar en el paso 4 no inventar el identificador. *(qa-review)*
8. **[MEDIUM]** Proveer un mecanismo de verificación mecánica (script en `scripts/` referenciado en la sección 5) o, en su defecto, un procedimiento manual detallado con la salida observable de cada comprobación para: JSON válido, igualdad aprobados = implementados + no implementados y correspondencia .md/.json. *(qa-review)*
9. **[LOW]** Declarar explícitamente en la sección 1 (Fuera del alcance) o en la sección 7 que la regla de diagnóstico «cambios primero» (estándar común §8) aplica a las etapas de ejecución/reparación, no a la de implementación. *(intent-review)*
10. **[LOW]** Coherencia menor: alinear el gotcha «Documentar no es decidir» con las salidas reales de esta skill (mapeo, resumen, hallazgos) o eliminar la mención a «recomendación», aclarando si aplica a alguna salida de la sección 4. *(intent-review, instruction-review)*
11. **[LOW]** Sustituir la referencia ambigua «aparece en la sección 3» (L81) por «... y aparece en la sección 3 del registro (plantilla: No implementados)». *(instruction-review)*
12. **[LOW]** Reordenar la description poniendo la intención del usuario primero («Usar cuando...») y unificar el término «Gate humano» / «etapa de Diseño» entre description y cuerpo, manteniendo el límite de 1024 caracteres. *(instruction-review)*
13. **[LOW]** Añadir un `assets/ejemplo-referencia.md` con un mini registro completo (entrada: 2-3 escenarios; salida: `.md` y `.json` coherentes) cargado bajo demanda en el paso 7, como caso de referencia con entrada y salida esperada. *(qa-review)*
14. **[LOW]** Exigir que el motivo de `no implementado` cite el elemento observado que lo respalda (archivo, dependencia o caso) o admita `No declarado`, y reflejarlo en la descripción del esquema. *(qa-review)*

---

# Assessment Artifacts

| Artifact | Location |
|----------|----------|
| Skill Assessment | `qa-implementacion-assessment/skill-quality-report.json` |
| Eval Assessment | `qa-implementacion-assessment/eval-review.json` → **N/A** (eval_review = SKIPPED) |
| Skill Assessment Executive Report | `qa-implementacion-assessment/skill-quality-report.md` |
| Aggregation Artifact | `qa-implementacion-assessment/assessment-summarizer.json` |
| Intent Review | `qa-implementacion-assessment/intent-review.json` |
| Instruction Review | `qa-implementacion-assessment/instruction-review.json` |
| QA Review | `qa-implementacion-assessment/qa-review.json` |

*trace_id: trz-20261214-agnostico-v3 — assessment_run_id: trz-20261214-agnostico-v3 — generado por assessment-summarizer el 2026-12-14 (UTC).*
