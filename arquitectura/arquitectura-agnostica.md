# Arquitectura agnóstica del ciclo de QA

Documento de arquitectura del ciclo. El contrato operativo está en `contratos\ciclo.md`.

**Fuentes utilizadas (las únicas):**

| Fuente | Ruta absoluta |
|---|---|
| Instrucción de creación | `C:\Users\PC 2026\OneDrive\Documents\IA\IA\Framework agnostico\instruccion crear un framework.txt` |
| Captura de la arquitectura | `C:\Users\PC 2026\OneDrive\Documents\IA\IA\Framework agnostico\Captura arquitectura ciclo QA.PNG` |
| README del material | `C:\Users\PC 2026\OneDrive\Documents\IA\IA\Framework agnostico\README.md` |
| Estándar común | `C:\Users\PC 2026\OneDrive\Documents\IA\IA\Framework agnostico\01-estandar-comun.md` |
| Skill de ejemplo (etapa análisis) | `C:\Users\PC 2026\OneDrive\Documents\IA\IA\Framework agnostico\SKILL.md` |
| SQAF | `C:\Users\PC 2026\Skill-Quality-Assurance-Framework-SQAF\` |

Donde el material no define un dato, figura `No declarado`. No se inventó contenido.

## 1. Objetivo del framework

De la instrucción:

- Entrada: un **documento funcional**.
- **Análisis** → salida: reporte de **Gaps y Riesgos**, garantizando **Shift-Left Testing**.
- **Planificación** → salida: **plan de pruebas** y **casos de prueba**.
- **Diseño** → se debe cumplir el **human in the loop** para definir los **escenarios que se van a automatizar**.
- **Implementación** → etapa donde se automatizan esos escenarios.
- **Ejecución**, **Reporte**, **Retrospectiva** y **Mantenimiento**.
- La captura añade: **Configuración del ciclo**, **Orquestador**, **Discovery**, **Refinamiento**, **Gate humano**, **Pipeline de fases** y **Estado del ciclo**.

## 2. Diagrama operativo

```mermaid
flowchart TD
    CFG[Configuración del ciclo] --> ORQ[Orquestador]
    ORQ --> D00[00 Discovery]
    D00 --> D01[01 Análisis]
    D01 --> D02[02 Planificación]
    D02 --> D03[03 Refinamiento]
    D03 --> D04[04 Diseño]
    D04 --> GH{Gate humano}
    GH --> D05[05 Implementación]
    D05 --> D06[06 Ejecución]
    D06 --> D07[07 Reporte]
    D07 --> D08[08 Retro]
    D08 --> D09[09 Mantenimiento]
    D00 --> EST[Estado del ciclo]
    D09 --> EST
```

El orden completo y el Gate humano están en `contratos\ciclo.md` §2.

## 3. Componentes

| Componente | Qué dice el material | Estado |
|---|---|---|
| Configuración del ciclo | Nodo inicial. Contenido operativo: `contratos\ciclo.md` §1 y `templates\cycle.config.template.yaml`. | Definido |
| Orquestador | Valida, despacha, comprueba gates y reporta estado. | `agentes\orquestador-ciclo-qa.md` |
| Pipeline de fases | Recorre las etapas 00–09 en el orden de `contratos\ciclo.md` §2. | Definido |
| Etapas | Las 8 de la instrucción más Discovery y Refinamiento de la captura. | Fichas en `etapas\` |
| Gate humano | Dentro de Diseño. Procedimiento: `contratos\ciclo.md` §5. | Definido |
| Estado del ciclo | Tabla del orquestador en `<directorio_salida>\estado_ciclo.md`. | Definido |
| Skills del ciclo | Una skill por etapa, siguiendo `01-estandar-comun.md` y el patrón de SQAF. | **10 creadas** en `skills\` |

## 4. Contratos entre etapas (entrada → salida)

| Etapa | Entrada | Salida | Fuente |
|---|---|---|---|
| Discovery (QA-Discover) | Directorio de trabajo | `descubrimiento_*.md/.json` | Skill 00 |
| Análisis | Documento funcional | `analisis_requerimientos_*.md/.json` | Instrucción + skill 01 |
| Planificación | Informe de análisis | `plan_pruebas_*.md/.json` | Skill 02 |
| Refinamiento | Plan de pruebas | `refinamiento_casos_*.md/.json` | Skill 03 |
| Gate humano | Propuesta de escenarios | Decisión con nombre y fecha | `contratos\ciclo.md` §5 |
| Diseño | Casos refinados | `escenarios_automatizar_*.md/.json` | Instrucción + skill 04 |
| Implementación | Escenarios aprobados + herramienta + suite | Código + `implementacion_*.md/.json` | Skill 05 |
| Ejecución | Suite + comando | `ejecucion_*.md/.json` | Skill 06 |
| Reporte | Registro de ejecución | `reporte_qa_*.md/.json` | Skill 07 |
| Retro | Reporte de QA | `retrospectiva_*.md/.json` | Skill 08 |
| Mantenimiento | Historial + suite | `mantenimiento_*.md/.json` | Skill 09 |

## 5. Agnosticismo

Del `01-estandar-comun.md`, sección 7 (Requisitos del proyecto):

- La skill es agnóstica: **no menciona un proyecto, una herramienta ni una ruta concreta**.
- Si necesita una ruta, la recibe como **entrada**.
- La carpeta se guarda en el repositorio del curso → aquí: `C:\Framework-Agnostico-QA`.

Esto aplica a todo el framework: ninguna ficha, gate ni plantilla nombra un proyecto concreto ni una herramienta de automatización.

## 6. QA gates

Resumen (detalle completo en `C:\Framework-Agnostico-QA\gates\qa-gates.md`):

1. **Gate por etapa:** cada etapa tiene un criterio de salida; el README del material dice: «Su criterio de salida es lo que tu skill debe cumplir».
2. **Gate humano:** nodo de la captura; la instrucción exige human in the loop en Diseño.
3. **Gates de verificación de la skill:** checklist del paso 4 del README, `check_skill.py` (salida 0/1) y rúbrica.
4. **Gates de SQAF:** hooks de validación, Re-Assessment Guard, validación de artefactos con Fixing Loop (máximo 2 intentos) y estados PASS / INCOMPLETE / FAIL.

## 7. Certificación SQAF de la arquitectura

Detalle en `C:\Framework-Agnostico-QA\certificacion\plan-certificacion-sqaf.md`.

- SQAF evalúa **skills** (`SKILL.md` con ruta absoluta), no arquitecturas: su alcance declarado es «skill design and execution quality» (`orchestrator.md`).
- Por eso, la arquitectura se certifica **etapa por etapa**, a través de la skill de cada etapa.
- Revisores de diseño: **Intent**, **Instruction**, **QA**. Revisor de ejecución: **Eval** (solo con `eval.json`).
- Meta del curso (README): **90 % o más** en los tres revisores de diseño, **sin ERROR ni CRITICAL**.

## 8. Agentes principales y sub-agentes

El material de origen no define los agentes: en esa fuente siguen `No declarado`. En este framework ya existen.

- Orquestador y 10 sub-agentes, uno por etapa: `agentes\`.
- Contratos, permisos y escalamiento: `agentes\contratos-y-permisos-agentes.md`.
- El patrón de SQAF (`orchestrator.md` y sus revisores) sirvió de modelo, no de contenido de estas etapas.

## 9. Pendientes de construcción

- `rubrica-autoevaluacion.md`: descrita en el material de origen, archivo `No declarado`.
- `referencias-etapas\02-planificacion\assets\` del material de origen: no disponibles. La skill `qa-planificacion` ya tiene plantilla y esquema propios en `skills\qa-planificacion\assets\`.
- Recertificación SQAF de diseño tras el contrato de ciclo: pendiente. Esta edición no inventa scores nuevos.
- Ejecución SQAF: las skills tienen `evals\evals.json`; SQAF pide `eval.json`. Sigue `NOT ASSESSED`.
- Experimento comparativo con/sin capa agéntica (§12 del análisis del taller).
- ~~Skills de cada etapa~~ — creadas en `skills\`.
- ~~Agentes~~ — creados en `agentes\`.
- ~~`herramientas\check_skill.py`~~ — creado para las comprobaciones binarias.
- ~~Contrato único del ciclo~~ — `contratos\ciclo.md`.
