# Framework agnóstico del ciclo de QA (con certificación SQAF)

Este framework define la arquitectura de un ciclo de QA automatizado: agnóstico de proyecto, de herramienta y de ruta, con **QA gates** en cada etapa y **certificación de calidad con SQAF** (Skill Quality Assurance Framework).

No contiene datos de ningún proyecto concreto. Los datos entran como entrada.

**Piloto completo (etapas 00–09) ejecutado con este framework:** [jucesar2122/SauceDemo-](https://github.com/jucesar2122/SauceDemo-)

## Autor

**Julio Delamar** — QA Engineer  
Taller TesteandoYa LLC  
Especialidad: Automatización E2E, Shift-Left Testing & Playwright

## Fuente de la información

Todo el contenido proviene de estos archivos. No se añadió nada más:

| Archivo | Ruta absoluta |
|---|---|
| Instrucción de creación del framework | `C:\Users\PC 2026\OneDrive\Documents\IA\IA\Framework agnostico\instruccion crear un framework.txt` |
| Arquitectura del ciclo (captura) | `C:\Users\PC 2026\OneDrive\Documents\IA\IA\Framework agnostico\Captura arquitectura ciclo QA.PNG` |
| README del material | `C:\Users\PC 2026\OneDrive\Documents\IA\IA\Framework agnostico\README.md` |
| Estándar común | `C:\Users\PC 2026\OneDrive\Documents\IA\IA\Framework agnostico\01-estandar-comun.md` |
| Skill de ejemplo (etapa análisis) | `C:\Users\PC 2026\OneDrive\Documents\IA\IA\Framework agnostico\SKILL.md` |
| SQAF | `C:\Users\PC 2026\Skill-Quality-Assurance-Framework-SQAF\` |
| Análisis del taller (mejoras de la capa agéntica) | `C:\Users\PC 2026\OneDrive\Documents\Carrer Center 2\analisis_y_mejoras_framework_qa_agentico.md` |

Copias de esos archivos están dentro de este framework (`fuente\`, `01-estandar-comun.md` y `ejemplos\`). El análisis del taller se usó únicamente para las mejoras de `agentes\contratos-y-permisos-agentes.md`; no altera las skills certificadas.

## Estructura

```
C:\Framework-Agnostico-QA\
├── README.md                                este archivo
├── 01-estandar-comun.md                     reglas comunes a toda skill (copia literal)
├── fuente\                                  copias de los archivos de origen
│   ├── README-material.md
│   ├── instruccion-crear-un-framework.txt
│   └── arquitectura-ciclo-qa.PNG
├── arquitectura\
│   └── arquitectura-agnostica.md            análisis arquitectónico del ciclo
├── gates\
│   └── qa-gates.md                          todos los QA gates en un solo lugar
├── certificacion\
│   └── plan-certificacion-sqaf.md           cómo se certifica cada etapa con SQAF
├── etapas\                                  una ficha por etapa
│   ├── 00-discovery.md                      QA-Discover
│   ├── 01-analisis.md
│   ├── 02-planificacion.md
│   ├── 03-refinamiento.md
│   ├── 04-diseno.md                         incluye el Gate humano
│   ├── 05-implementacion.md
│   ├── 06-ejecucion.md
│   ├── 07-reporte.md
│   ├── 08-retro.md
│   └── 09-mantenimiento.md
├── skill-plantilla\
│   └── SKILL.md                             esqueleto que el agente copia y completa
├── ejemplos\
│   └── qa-analisis-requerimientos\SKILL.md  skill de ejemplo (etapa análisis)
├── agentes\                                 capa agéntica (despachantes delgados sobre las skills)
│   ├── orquestador-ciclo-qa.md              valida, despacha, comprueba gates, reporta estado
│   ├── contratos-y-permisos-agentes.md      contratos, permisos, escalamiento, falsos verdes, métricas
│   └── sub-agentes\                         10 sub-agentes (uno por etapa)
└── skills\                                  aquí se crearon las skills de cada etapa (patrón SQAF) + índice README.md
```

## Qué hace cada parte

| Parte | Quién la usa | Para qué |
|---|---|---|
| `01-estandar-comun.md` | Tú | Reglas que toda skill debe cumplir, con su motivo. |
| `arquitectura/arquitectura-agnostica.md` | Tú y el agente | Cómo funciona el ciclo: configuración, orquestador, pipeline, etapas, gate humano y estado del ciclo. |
| `etapas/*.md` | Tú | Ficha de tu etapa: entradas, salidas, reglas y criterio de salida (QA gate). |
| `gates/qa-gates.md` | Tú | Todos los QA gates consolidados. |
| `certificacion/plan-certificacion-sqaf.md` | Tú | Paso a paso para certificar cada skill con SQAF. |
| `skill-plantilla/SKILL.md` | El agente | Esqueleto que el agente copia y completa. |
| `ejemplos/qa-analisis-requerimientos/SKILL.md` | El agente | Ejemplo real de la etapa de análisis. |
| `agentes/` | Tú y el agente | Capa agéntica: orquestador + 10 sub-agentes delgados. Sus contratos y permisos: `agentes/contratos-y-permisos-agentes.md`. |

**Importante:** el agente escribe la skill, pero no decide si está bien. Tú verificas con los QA gates y con SQAF.

## Reglas de este framework

- Todas las rutas deben ser **absolutas**, empezando por la unidad (`C:\...`). Las rutas relativas no funcionan con SQAF.
- La skill es agnóstica: no menciona un proyecto, una herramienta ni una ruta concreta. Si necesita una ruta, la recibe como entrada (Estándar común, sección 7).
- Si un dato no está declarado, se escribe `No declarado`. No se inventa.
- Toda regla importante lleva su motivo.
- Cada salida que ya existe no se sobrescribe sin confirmación.

## Reglas del taller de automatización

Vienen del taller de automatización y sus roles **Planner**, **Generator** y **Healer**. Están en `01-estandar-comun.md`, sección 8, y son criterio de salida (QA gate) en las etapas 05 y 06.

| # | Regla | Rol | Etapas |
|---|---|---|---|
| 1 | Primero las reglas de negocio, después la página o la suite. | Planner | 05 |
| 2 | Toda salida termina en una decisión. Si es «Documentar el comportamiento observado», falta una decisión. | Planner | 01, 05 |
| 3 | Cuenta lo pedido frente a lo entregado: N pedidos = M entregados + X faltantes. | Generator | 05 |
| 4 | Al diagnosticar, revisa primero todo lo que cambió y después el resultado. | Healer | 06 |
| 5 | Apagar un test no es arreglarlo. | Healer | 05, 06 |
| 6 | Toda prueba silenciada sale con un ticket y su causa raíz. | Healer | 06 |

**Por qué existen:** sin ellas el ciclo puede reportar cobertura que no existe (pruebas apagadas), decisiones que nadie tomó (salidas que solo documentan) y fallos parcheados en lugar de diagnosticados.

## Flujo de trabajo

### Paso 1. Lee la arquitectura

`C:\Framework-Agnostico-QA\arquitectura\arquitectura-agnostica.md`

### Paso 2. Lee el estándar común

`C:\Framework-Agnostico-QA\01-estandar-comun.md`

### Paso 3. Lee la ficha de tu etapa

`C:\Framework-Agnostico-QA\etapas\NN-nombre.md`

### Paso 4. Pide la skill al agente

Copia esta instrucción en tu agente CLI y reemplaza `<NN>` y `<nombre>`:

```
Quiero crear una skill de QA para la etapa <NN> (<nombre>) del ciclo de QA.

Sigue el framework en:
C:\Framework-Agnostico-QA

Lee primero estos archivos, en este orden:
1. C:\Framework-Agnostico-QA\01-estandar-comun.md
2. C:\Framework-Agnostico-QA\etapas\<NN>-<nombre>.md
3. C:\Framework-Agnostico-QA\skill-plantilla\SKILL.md
4. C:\Framework-Agnostico-QA\ejemplos\qa-analisis-requerimientos\SKILL.md  (como ejemplo de estructura)

Nombre de la skill: qa-<nombre>
Carpeta padre donde crear la skill: C:\Framework-Agnostico-QA\skills
La skill quedará en: C:\Framework-Agnostico-QA\skills\qa-<nombre>

Reglas:
- No modifiques ningún archivo dentro de C:\Framework-Agnostico-QA, salvo la carpeta de la skill.
- Antes de escribir nada, pregúntame lo que no esté claro sobre entradas, salidas y criterios de éxito.
- Si no te doy un dato, escribe "No declarado". No lo inventes.
- Cada regla importante debe llevar su motivo.
- Al terminar, recorre el QA gate (criterio de salida) de la ficha de la etapa y muéstrame el resultado punto por punto.
```

**Qué debe generar el agente:** la carpeta `qa-<nombre>` con `SKILL.md`, y si la etapa lo requiere, `references/` y `assets/`.

### Paso 5. Revisa lo que generó

- [ ] La carpeta contiene `SKILL.md`.
- [ ] El campo `name` del frontmatter es igual al nombre de la carpeta.
- [ ] La `description` dice qué hace, cuándo usarla y qué entrada requiere.
- [ ] Cada regla importante tiene su motivo.
- [ ] La salida tiene plantilla en `assets/`, y esquema JSON si aplica.
- [ ] No hay datos inventados ni datos reales.

### Paso 6. Aplica los QA gates

`C:\Framework-Agnostico-QA\gates\qa-gates.md`

### Paso 7. Certifica con SQAF

`C:\Framework-Agnostico-QA\certificacion\plan-certificacion-sqaf.md`

## Qué falta (no está en el material)

- `herramientas\check_skill.py` (comprobador mecánico): el README lo describe, pero el archivo no está en la carpeta de origen.
- `rubrica-autoevaluacion.md`: descrita en el README, archivo no disponible.
- `referencias-etapas\02-planificacion\assets\` (plantilla y esquema del plan): descritos en el README, archivos no disponibles.
- `references\taxonomia.md`, `assets\report-template.md`, `assets\report-schema.json` de la skill de ejemplo: referenciados por la skill, no disponibles.
- El material de origen detalla Análisis, Planificación, Diseño y los contratos de Implementación; las fichas reflejan eso. La definición operativa de las 10 etapas está en `skills\` (creada siguiendo el patrón de SQAF).

## Estado actual del framework

- Arquitectura, QA gates y plan de certificación: documentados.
- Fichas de etapa: creadas; las que el material no define quedan con `No declarado`.
- Skills de las etapas: **10 creadas** en `skills\`, cada una con su plantilla y esquema en `assets\`. Verificación mecánica sobre las 10: `name` igual a la carpeta, descripción ≤ 1024 caracteres, menos de 500 líneas y JSON de esquema válido (resultado: todo OK).
- **Certificación SQAF: ejecutada (3 rondas).** Ronda 3 (`trace_id: trz-20261214-agnostico-v3`): re-certificación de `qa-implementacion`, `qa-ejecucion` y `qa-analisis-requerimientos` tras incorporar las reglas del taller de automatización (v1.1.0) — 0 ERROR/CRITICAL, scores de diseño 83/86/89 (APPROVED WITH IMPROVEMENTS, APPROVED, APPROVED) y 157/157 comprobaciones del validador; ronda 2 archivada en `framework-assessment-v2-precorrecciones\`. Ronda 2 (`trace_id: trz-20261210-agnostico-v2`): 0 ERROR/CRITICAL en las 10 skills, APPROVED en 8 y APPROVED WITH IMPROVEMENTS en `qa-refinamiento` y `qa-diseno` (mejoras ya aplicadas); ronda 1 archivada en `framework-assessment-v1-precorrecciones\`.
- **Reglas del taller de automatización (Planner/Generator/Healer): integradas.** Están en `01-estandar-comun.md` §8, en las fichas 05 y 06, en `gates/qa-gates.md` (filas 05 y 06: *Definido*) y en las 3 skills certificadas en la ronda 3.
- **Piloto de ciclo completo (Sauce Demo, etapas 00–09): ejecutado y cerrado.** Ciclo 1: 5 etapas PASS y 5 detenidas por entradas obligatorias ausentes (sin suite de pruebas) — demostró que los gates frenan de verdad. Ciclo 2 con suite E2E real (Playwright, 15/15 PASS en Chromium/Firefox/WebKit): **10/10 etapas PASS**, +400 comprobaciones, 0 datos inventados. El piloto detectó 7 hallazgos en las skills, todos corregidos y re-validados (28/28). Ver `CIERRE-PROYECTO.md`.
- **Validaciones empíricas adicionales (sin `sleep()`, sin `force: true` y con `retries: 0`):**
  - *Web cross-browser (Playwright, Chromium + Firefox, `workers: 2`):* 7 falsos timeouts exclusivos en Firefox resueltos abortando anuncios/trackers de terceros con `page.route()` en el fixture base — resultado: **26/26 passed en 2.9m** (caso más lento: `23.7s`).
  - *Mobile Web iOS (Playwright, WebKit, `375 × 812`, SauceDemo):* 2 fallos reales en `CheckoutPage.ts` diagnosticados con capturas literales (`ESC-010` y `ESC-015`) y resueltos validando `toHaveValue` tras cada `fill()` y la URL `/checkout-step-two.html` antes del `tap()` en `Cancel` — resultado: **15/15 passed en 24.0s**.
- Agentes principales y sub-agentes: **creados** (`agentes\`, orquestador + 10 sub-agentes) con contratos, permisos por mínimo privilegio, escalamiento humano, prevención de falsos verdes y métricas en `agentes\contratos-y-permisos-agentes.md` (según el análisis del taller). La arquitectura §8 los sigue marcando como `No declarado` en el material de origen.