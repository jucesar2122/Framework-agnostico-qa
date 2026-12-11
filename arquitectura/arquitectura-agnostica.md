# Arquitectura agnóstica del ciclo de QA

Documento de análisis arquitectónico para discutir y luego construir.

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

## 2. Diagrama (según la captura)

```mermaid
flowchart LR
    CFG[Configuración del ciclo] --> ORQ[Orquestador]
    ORQ --> DIS[Discovery]
    ORQ --> ANA[Análisis]
    ORQ --> REF[Refinamiento]
    ORQ --> PIP[Pipeline de fases]
    PIP --> GH{Gate humano}
    PIP --> DIS2[Diseño]
    PIP --> IMP[Implementación]
    PIP --> EJE[Ejecución]
    PIP --> REP[Reporte]
    PIP --> RET[Retro]
    DIS --> EST[Estado del ciclo]
    ANA --> EST
    REF --> EST
    GH --> EST
    DIS2 --> EST
    IMP --> EST
    EJE --> EST
    REP --> EST
    RET --> EST
```

Nota: las conexiones entre `Orquestador`, `Pipeline de fases` y `Gate humano` se representan según lo que se distingue en la captura. Si el sentido de alguna flecha no coincide con tu diseño, corrígelo en este archivo.

## 3. Componentes

| Componente | Qué dice el material | Estado |
|---|---|---|
| Configuración del ciclo | Nodo inicial que alimenta al Orquestador (captura). Su contenido: No declarado. | Por definir |
| Orquestador | Nodo que distribuye hacia las etapas del pipeline (captura). Su contenido: No declarado. | Por definir |
| Pipeline de fases | Nodo que coordina el recorrido de las etapas (captura). Su contenido: No declarado. | Por definir |
| Etapas | Las 8 de la instrucción más Discovery y Refinamiento de la captura. | Fichas en `etapas\` |
| Gate humano | Nodo de la captura. La instrucción exige human in the loop en la etapa de Diseño. | Ver `gates\qa-gates.md` |
| Estado del ciclo | Nodo donde convergen todas las etapas (captura). Su contenido: No declarado. | Por definir |
| Skills del ciclo | Una skill por etapa, siguiendo `01-estandar-comun.md` y el patrón de SQAF. | **10 creadas** en `skills\` |

## 4. Contratos entre etapas (entrada → salida)

| Etapa | Entrada | Salida | Fuente |
|---|---|---|---|
| Discovery (QA-Discover) | No declarado | No declarado | Solo captura |
| Análisis | Documento funcional | Reporte de Gaps y Riesgos | Instrucción |
| Refinamiento | No declarado | No declarado | Solo captura |
| Gate humano | No declarado | No declarado (condiciona Diseño) | Captura + instrucción |
| Diseño | No declarado | Escenarios a automatizar, definidos con human in the loop | Instrucción |
| Implementación | Escenarios a automatizar | No declarado | Instrucción |
| Ejecución | No declarado | No declarado | Instrucción (solo nombra la etapa) |
| Reporte | No declarado | No declarado | Instrucción (solo nombra la etapa) |
| Retro | No declarado | No declarado | Instrucción (solo nombra la etapa) |
| Mantenimiento | No declarado | No declarado | Instrucción (solo nombra la etapa) |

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

## 8. Agentes principales y sub-agentes (por crear después)

El usuario indicó que después se crearán los agentes principales y los sub agentes. El material no define cuáles:

- Agente principal: **No declarado** (el nodo `Orquestador` de la captura es el hueco previsto).
- Sub-agentes: **No declarado**.
- Referencia disponible para cuando se definan: el patrón de SQAF (`orchestrator.md` + `sub-agents\`: intent-reviewer, instruction-reviewer, qa-reviewer, eval-reviewer + la skill `assessment-summarizer`), que sirve de modelo, no de contenido.

**Actualización (2026-12-11):** los agentes **sí se crearon** siguiendo ese hueco — `C:\Framework-Agnostico-QA\agentes\` (orquestador + 10 sub-agentes, uno por etapa, traducidos al español). Como el material no los define, su contenido operativo sigue sin ser material de origen; los contratos, permisos y escalamientos formalizados están en `C:\Framework-Agnostico-QA\agentes\contratos-y-permisos-agentes.md` (derivado del análisis del taller: `C:\Users\PC 2026\OneDrive\Documents\Carrer Center 2\analisis_y_mejoras_framework_qa_agentico.md`).

## 9. Pendientes de construcción

- Detalle de las etapas Discovery, Refinamiento, Implementación, Ejecución, Reporte, Retro y Mantenimiento (hoy `No declarado` en sus fichas).
- `herramientas\check_skill.py` y `rubrica-autoevaluacion.md` (descritos en el README, archivos no disponibles en el material).
- `referencias-etapas\02-planificacion\assets\` (plantilla y esquema, descritos en el README, archivos no disponibles).
- `references\taxonomia.md`, `assets\report-template.md`, `assets\report-schema.json` de la skill de ejemplo (referenciados por la skill, no disponibles).
- ~~Skills de cada etapa~~ — creadas: `C:\Framework-Agnostico-QA\skills\` (10 skills con el patrón de SQAF).
- ~~Certificación SQAF de cada skill~~ — ejecutada (2 rondas; ronda 2 en `framework-assessment\`, ronda 1 archivada en `framework-assessment-v1-precorrecciones\`).
- ~~Validación de punta a punta~~ — piloto completo del ciclo 00–09 con el proyecto Sauce Demo (`C:\Sauce-Demo`): ciclo 1 detenido en 05–09 por falta de suite (gates funcionando); ciclo 2 con suite E2E Playwright (15/15 PASS) → **10/10 etapas PASS**; 7 hallazgos de las skills corregidos tras el piloto. Detalle en `CIERRE-PROYECTO.md`.
- ~~Agentes principales y sub-agentes~~ — creados: `C:\Framework-Agnostico-QA\agentes\` (orquestador + 10 sub-agentes), con contratos y permisos en `agentes\contratos-y-permisos-agentes.md`.
- Pendiente: experimento comparativo con/sin capa agéntica (§12 del análisis del taller) y creación de `herramientas\check_skill.py` y `rubrica-autoevaluacion.md` si el material vuelve a estar disponible.
