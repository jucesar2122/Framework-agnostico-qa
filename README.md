# Framework agnóstico del ciclo de QA (con certificación SQAF)

Este framework define la arquitectura de un ciclo de QA automatizado: agnóstico de proyecto, de herramienta y de ruta, con **QA gates** en cada etapa y **certificación de calidad con SQAF** (Skill Quality Assurance Framework).

No contiene datos de ningún proyecto concreto. Los datos entran como entrada.

Un ciclo completo de las etapas 00–09 se ejecutó sobre un proyecto externo. Ese registro histórico está en `CIERRE-PROYECTO.md` y no fija el dominio ni el stack de este framework.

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
├── contratos\
│   └── ciclo.md                             contrato único: configuración, IDs, gates, release
├── templates\
│   └── cycle.config.template.yaml           plantilla de configuración del proyecto
├── herramientas\
│   └── check_skill.py                       comprobador mecánico de skills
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
| `contratos/ciclo.md` | Tú y el agente | Contrato único del ciclo: configuración, salida, IDs, Gate humano, ejecución y dictamen de release. |
| `templates/cycle.config.template.yaml` | Tú | Plantilla para copiar al proyecto. Lo no declarado queda `No declarado`. |
| `arquitectura/arquitectura-agnostica.md` | Tú y el agente | Cómo funciona el ciclo: configuración, orquestador, pipeline, etapas, gate humano y estado del ciclo. |
| `etapas/*.md` | Tú | Ficha de tu etapa: entradas, salidas, reglas y criterio de salida (QA gate). |
| `gates/qa-gates.md` | Tú | Todos los QA gates consolidados. |
| `certificacion/plan-certificacion-sqaf.md` | Tú | Paso a paso para certificar cada skill con SQAF. |
| `skill-plantilla/SKILL.md` | El agente | Esqueleto que el agente copia y completa. |
| `ejemplos/qa-analisis-requerimientos/SKILL.md` | El agente | Ejemplo real de la etapa de análisis. |
| `agentes/` | Tú y el agente | Capa agéntica: orquestador + 10 sub-agentes delgados. Sus contratos y permisos: `agentes/contratos-y-permisos-agentes.md`. |

**Importante:** el agente escribe la skill, pero no decide si está bien. Tú verificas con los QA gates y con SQAF.

## Reglas de este framework

- La skill no fija rutas de un proyecto anterior. Si el agente o SQAF necesitan una ruta, la reciben como entrada del proyecto en curso.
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
| 6 | Toda prueba silenciada sale con un ticket y su causa raíz. Ese ticket no autoriza el verde. | Healer | 06 |
| 7 | Dos fuentes completas en conflicto no se eligen: cuál prevalece queda `No declarado`. | Planner | 04, 07 |
| 8 | Un parche se contrasta con los vecinos. Localizador o espera, con la regla igual, es `selector/sincronización`. Cambiar el valor esperado no es un arreglo. | Healer | 05, 06 |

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

- `rubrica-autoevaluacion.md`: descrita en el README del material, archivo no disponible. Queda `No declarado`.
- `referencias-etapas\02-planificacion\assets\` del material de origen: no disponibles. La skill de planificación ya tiene plantilla y esquema propios.
- El material de origen detalla Análisis, Planificación, Diseño y los contratos de Implementación. Las fichas de `etapas\` recogen ahora el contrato operativo de `contratos\ciclo.md` y de cada skill.
- Los agentes ya existen en `agentes\`. El material de origen los dejó `No declarado`; la arquitectura §8 registra esa diferencia.

## Estado actual del framework

- Arquitectura, QA gates y plan de certificación: documentados.
- Fichas de etapa: alineadas con `contratos\ciclo.md` y con la skill de cada etapa.
- Contrato único del ciclo: `contratos\ciclo.md`. Configuración de proyecto: `templates\cycle.config.template.yaml`.
- Skills de las etapas: **10 creadas** en `skills\`, cada una con su plantilla y esquema en `assets\`.
- **Certificación SQAF de diseño: ejecutada en rondas anteriores.** La ejecución de las skills sigue en `NOT ASSESSED`: SQAF pide `eval.json` y las skills tienen `evals\evals.json`. Los scores vigentes en `framework-assessment\` son los de esas rondas. Esta edición del contrato de ciclo **no reejecuta SQAF** y no declara scores nuevos.
- **Ajuste posterior a la evaluación del ejercicio:** un solo directorio de salida, Gate humano con nombre y fecha, gates de las 10 etapas, multi-navegador, clasificación timeout/`ERROR`, y dictamen de release separado de la salud del ciclo.
- **Piloto de ciclo completo sobre un proyecto externo: ejecutado.** El ciclo 1 se detuvo al faltar la suite. El ciclo 2 recorrió las 10 etapas. El nombre del proyecto y la herramienta usada están solo en `CIERRE-PROYECTO.md`; no son el stack de este framework. La cobertura de ese piloto no certifica la ejecución de las skills.
- Agentes principales y sub-agentes: **creados** (`agentes\`, orquestador + 10 sub-agentes) con contratos, permisos por mínimo privilegio, escalamiento humano, prevención de falsos verdes y métricas en `agentes\contratos-y-permisos-agentes.md`. El material de origen no los definía.
