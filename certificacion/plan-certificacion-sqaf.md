# Plan de certificación con SQAF

SQAF = **Skill Quality Assurance Framework**, en `C:\Users\PC 2026\Skill-Quality-Assurance-Framework-SQAF\`.

Este plan describe cómo se certifica la arquitectura del framework con SQAF, sin inventar nada fuera de `orchestrator.md`, `README.md` (del material) y `01-estandar-comun.md`.

## 1. Qué certifica SQAF

De `orchestrator.md`:

- SQAF evalúa la calidad de **diseño y ejecución de una skill** (alcance declarado: «skill design and execution quality»).
- **No evalúa** valor de negocio, idoneidad organizativa, decisiones de implementación del usuario ni aceptación de dominio.
- **No tiene un revisor de arquitectura.** Por eso, la arquitectura de este framework se certifica **etapa por etapa**, a través de la skill de cada etapa.

| Revisor | Qué revisa | Estados |
|---|---|---|
| Intent | Claridad, completitud y testabilidad de la intención (metadatos, propósito, alcance) | PASS, PARTIAL, FAIL |
| Instruction | Claridad, completitud y testabilidad de las instrucciones | PASS, PARTIAL, FAIL |
| QA | Contexto, prevención de alucinaciones, contrato de salida, determinismo y testabilidad | PASS, PARTIAL, FAIL |
| Eval (solo con `eval.json`) | Aserciones sobre la ejecución | PASS o FAIL por aserción |

- **Capa de diseño:** Intent + Instruction + QA.
- **Capa de ejecución:** Eval Results Reviewer (condicional).

**Meta del curso** (README del material): score de **90 % o más** en los tres revisores de diseño, **sin ERROR ni CRITICAL**. Los revisores son modelos de lenguaje y su puntuación puede variar entre ejecuciones.

## 2. Rutas absolutas (obligatorias en SQAF)

| Qué | Ruta |
|---|---|
| Framework | `C:\Framework-Agnostico-QA` |
| Carpeta de skills | `C:\Framework-Agnostico-QA\skills` |
| Skill a certificar | `C:\Framework-Agnostico-QA\skills\<nombre>\SKILL.md` |
| Coordinador de SQAF | `C:\Users\PC 2026\Skill-Quality-Assurance-Framework-SQAF\orchestrator.md` |
| Informes de evaluación | `framework-assessment\` en el directorio de trabajo (la crea el orquestador) |

Las rutas relativas no funcionan con SQAF (README del material).

## 3. Proceso por etapa

1. **Crear la skill** de la etapa en `C:\Framework-Agnostico-QA\skills\<nombre>\`, siguiendo la instrucción del `README.md` de este framework (paso 4) y `01-estandar-comun.md`.
2. **Aplicar los QA gates de verificación** (`C:\Framework-Agnostico-QA\gates\qa-gates.md`, sección 3): checklist, `check_skill.py` (cuando esté disponible) y rúbrica.
3. **Ejecutar la evaluación SQAF** con el prompt de la sección 4.
4. **Leer el informe** `skill-quality-report.md`. Meta: 90 % en Intent, Instruction y QA, sin ERROR ni CRITICAL.
5. **Si no cumple:** corregir la skill y repetir. Atención al **Re-Assessment Guard**: si la carpeta `framework-assessment\<SKILL-NAME>-assessment\` ya existe, el orquestador se detiene y pide `CONFIRM OVERWRITE`, `ARCHIVE AND REASSESS` o `ABORT`.

## 4. Prompt de evaluación

Formato del paso 7 del README del material, con las rutas absolutas de este entorno:

```
Assess the quality of the following skill: C:\Framework-Agnostico-QA\skills\<nombre>\SKILL.md

Use as workflow coordinator: C:\Users\PC 2026\Skill-Quality-Assurance-Framework-SQAF\orchestrator.md

No eval.json is provided: run design review only and skip the eval-reviewer.
```

**Precondiciones del orquestador (obligatorias):**

- Ruta absoluta al `SKILL.md`; sin ella, el orquestador no arranca.
- Patrones prohibidos: «Assess skills in the current directory / workspace / project / repository», «Execute the assessment workflow», «Start the assessment», etc.
- El orquestador **nunca** genera la carpeta de la skill ni el `SKILL.md`, ni el `eval.json`: eso es responsabilidad del usuario.
- Si `eval.json` no existe: solo revisión de diseño, se informa al usuario y se entrega el esquema de referencia.

## 5. Artefactos que genera SQAF

```
framework-assessment/
└── <SKILL-NAME>-assessment/
    ├── intent-review.json
    ├── instruction-review.json
    ├── qa-review.json
    ├── eval-review.json            (solo con eval.json)
    ├── assessment-summarizer.json
    ├── skill-quality-report.md
    └── skill-quality-report.json
```

## 6. Estados del workflow

| Estado | Condición |
|---|---|
| PASS | Todos los revisores requeridos completaron su evaluación |
| INCOMPLETE | Al menos un revisor falló la validación de artefactos |
| FAIL | La ejecución del framework no pudo continuar |

## 7. Estado de la certificación

- Skills de las etapas: **creadas** (10 en `C:\Framework-Agnostico-QA\skills\`).
- **Certificación ejecutada: sí — 2 rondas.**
  - Ronda 1: archivo en `framework-assessment-v1-precorrecciones\` (con ERROR/CRITICAL posteriores corregidos).
  - Ronda 2 (`trace_id: trz-20261210-agnostico-v2`): **0 ERROR/CRITICAL en las 10 skills**; 8 APPROVED y 2 APPROVED WITH IMPROVEMENTS (`qa-refinamiento`, `qa-diseno`, mejoras ya aplicadas); Execution Quality = NOT ASSESSED; validaciones de 24+652+235+103 checks sin fallos.
- Validación posterior al piloto (Sauce Demo, ciclo 00–09): 7 hallazgos de las skills corregidos y re-validados con 28/28 comprobaciones.
- `eval.json`: opcional; la evaluación de ejecución queda pendiente (se hace «en una etapa posterior» según el README del material).
