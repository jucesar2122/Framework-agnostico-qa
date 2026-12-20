# Contratos y permisos de los agentes (capa agéntica)

**Fuente de estas mejoras:** `C:\Users\PC 2026\OneDrive\Documents\Carrer Center 2\analisis_y_mejoras_framework_qa_agentico.md` (análisis del taller).
**Fecha:** 2026-12-11

Este documento formaliza, para cada agente del framework, los ocho elementos del contrato recomendado en el análisis (objetivo, entradas, salidas, permisos, criterios de calidad, condiciones de bloqueo, escalamiento y trazabilidad), más los permisos por mínimo privilegio, las reglas de escalamiento, la prevención de falsos verdes y las métricas para evaluar la capa agéntica.

---

## 1. Diseño: agentes delgados sobre skills certificadas

El análisis advierte sobre el riesgo de mantener 11 agentes con instrucciones propias (§4.1). Este framework lo mitiga así:

- **La lógica vive en las skills** (`C:\Framework-Agnostico-QA\skills\<skill>\SKILL.md`), que están certificadas con SQAF. Los agentes son **despachantes delgados**: leen su skill, aplican sus entradas y devuelven el informe. No duplican reglas.
- **Sin solapamiento (§4.4):** un agente por etapa, con propiedad exclusiva de sus artefactos. Ningún agente escribe donde escribe otro.
- **Orquestador determinista (§6.4):** `C:\Framework-Agnostico-QA\agentes\orquestador-ciclo-qa.md` solo valida, despacha, comprueba gates y reporta estado. No aprueba, no decide, no ejecuta etapas.

## 2. Contratos por agente

| Agente (ruta) | Objetivo | Entradas | Salidas | Escalamiento humano |
|---|---|---|---|---|
| `C:\Framework-Agnostico-QA\agentes\orquestador-ciclo-qa.md` | Coordinar el ciclo: validar config, despachar, verificar gates, reportar estado | Configuración del ciclo; artefactos de cada etapa | Tabla de estado + resumen final (`PASS`/`INCOMPLETE`/`FAIL`) | Entrada obligatoria faltante; gate humano |
| `C:\Framework-Agnostico-QA\agentes\sub-agentes\qa-discovery-agent.md` | Etapa 00: inventario y huecos del proyecto | Directorio de trabajo | `descubrimiento_*.md/.json` | Proyecto sin `.md` declarables |
| `C:\Framework-Agnostico-QA\agentes\sub-agentes\qa-analisis-agent.md` | Etapa 01: requisitos, gaps, riesgos, ambigüedades, veredicto | Documento funcional `.md` (obligatorio) | `analisis_requerimientos_*.md/.json` | Sin documento funcional; veredicto con hallazgos críticos |
| `C:\Framework-Agnostico-QA\agentes\sub-agentes\qa-planificacion-agent.md` | Etapa 02: casos con trazabilidad y prioridad | Informe de análisis | `plan_pruebas_*.md/.json` | Requisitos sin cubrir por caso ni pendiente |
| `C:\Framework-Agnostico-QA\agentes\sub-agentes\qa-refinamiento-agent.md` | Etapa 03: depurar duplicados y resultados no observables | Plan de pruebas | `refinamiento_casos_*.md/.json` | Caso que requiere dato no declarado (bloqueado) |
| `C:\Framework-Agnostico-QA\agentes\sub-agentes\qa-diseno-agent.md` | Etapa 04: proponer escenarios y **detenerse en el Gate humano** | Casos `activo` | `escenarios_automatizar_*.md/.json` con gate `pendiente` | **Siempre:** decisión de aprobar/rechazar escenarios |
| `C:\Framework-Agnostico-QA\agentes\sub-agentes\qa-implementacion-agent.md` | Etapa 05: mapear escenarios aprobados a pruebas | Escenarios `aprobado` + herramienta (obligatorias) | `implementacion_*.md/.json` | Herramienta sin declarar; 0 escenarios aprobados |
| `C:\Framework-Agnostico-QA\agentes\sub-agentes\qa-ejecucion-agent.md` | Etapa 06: correr la suite declarada y registrar resultado real | Suite + comando + entorno (obligatorias) | `ejecucion_*.md/.json` + log de evidencia | Entorno no responde; entradas faltantes |
| `C:\Framework-Agnostico-QA\agentes\sub-agentes\qa-reporte-agent.md` | Etapa 07: métricas, cobertura y recomendación por precedencia | Registro de ejecución (+ mapeo y análisis) | `reporte_qa_*.md/.json` | Métricas sin origen trazable |
| `C:\Framework-Agnostico-QA\agentes\sub-agentes\qa-retro-agent.md` | Etapa 08: qué funcionó, qué no, causas y acciones | Reporte de QA + registro | `retrospectiva_*.md/.json` | Acciones sin responsable (quedan `No declarado`) |
| `C:\Framework-Agnostico-QA\agentes\sub-agentes\qa-mantenimiento-agent.md` | Etapa 09: salud de la suite con historial | Carpeta de registros + ruta de suite (obligatorias) | `mantenimiento_*.md/.json` | Sin historial ni suite → detención |

**Criterio de calidad de todo agente:** su QA gate (sección «Criterio de terminación» del propio agente) y la checklist §5 de su skill, con máximo 2 ciclos de corrección; si tras el segundo falla, no se guarda nada.

**Condiciones de bloqueo comunes:** entrada obligatoria ausente; gate fallido tras 2 ciclos; gate humano `pendiente`; evidencia insuficiente para registrar un resultado.

**Trazabilidad de todo agente:** rutas absolutas en cada artefacto; IDs del framework (`GAP-xxx`, `AMB-xxx`, `RSK-xxx`, `CP-xxx`, `ESC-nnn`, `ACC-nnn`) sin reasignar; fechas del entorno; vocabulario `No declarado` para lo ausente.

## 3. Permisos por mínimo privilegio (§7.1)

| Rol | Lectura | Escritura | Ejecución |
|---|---|---|---|
| Orquestador | Skills, fichas, gates, artefactos del ciclo | Solo su tabla de estado y resumen final | No ejecuta etapas |
| Sub-agentes 00–04 y 07–09 | Su skill y sus entradas declaradas | Solo sus artefactos de salida en el directorio de trabajo | No ejecutan suites |
| `qa-implementacion-agent` | Escenarios aprobados y proyecto | El código de la suite y sus artefactos de mapeo | No corre suites |
| `qa-ejecucion-agent` | Suite, comando y entorno declarados | Sus artefactos + log de evidencia | **Solo** el comando declarado |

> Estos permisos son una política; para hacerlos efectivos hay que reflejarlos en los permisos reales de la herramienta que ejecute los agentes (carpeta, repositorio, entorno). Un prompt por sí solo no impone restricciones (§4.6 del análisis).

## 4. Escalamiento humano (§10)

| Situación | Respuesta del framework |
|---|---|
| Entrada obligatoria faltante | Detener e informar qué se esperaba |
| Requisito ambiguo | Veredicto `Requiere Aclaración del Negocio` (etapa 01) |
| QA gate fallido tras 2 ciclos | Detener el ciclo y reportar los puntos que fallan |
| Aprobación de escenarios (Diseño) | Gate humano: **espera al usuario**, nunca decide el agente |
| Fallo de infraestructura | `ERROR` (no `FAIL`): se clasifica separado de un defecto funcional |
| Evidencia insuficiente | No se registra resultado; `BLOCKED` con motivo o detención |
| Resultado inestable | No se marca aprobado; la etapa 09 exige 3 ejecuciones para opinar |
| Riesgo crítico no resuelto o decisión de liberación | Escalamiento humano |

## 5. Prevención de falsos verdes (§8)

Aplica sobre todo a `qa-implementacion-agent` y `qa-ejecucion-agent`:

1. Assertions del **resultado observable de negocio**, no solo que un elemento exista.
2. Validar errores esperados y que las acciones sensibles queden bloqueadas.
3. Selectores estables (roles, labels, atributos) frente a contenedores genéricos.
4. Esperar condiciones observables; **nunca pausas fijas** como sustituto de sincronización. Tampoco acción forzada ni reintento no declarado. Si hay más de un navegador y la herramienta intercepta red, el setup base aísla anuncios y rastreadores de terceros.
5. Aislamiento entre pruebas: ninguna depende del estado dejado por otra.
6. Datos de prueba idempotentes.
7. Pruebas negativas: el sistema debe rechazar entradas inválidas.
8. Perturbación controlada cuando sea viable (mutación para ver si las pruebas la detectan).
9. **Revisión de evidencias:** un verde sin saber qué se verificó no se acepta.
10. Reintentos limitados y registrados: repetir hasta ver verde no es recuperación.

## 6. Flujo proporcional al riesgo (§9)

El orquestador **recomienda** el nivel de revisión; las reglas de criticidad y las aprobaciones las define el equipo:

| Tipo de cambio | Flujo sugerido |
|---|---|
| Cambio menor de texto o presentación | Validación focalizada y pruebas afectadas |
| Cambio en una funcionalidad | Diseño focalizado, automatización y revisión |
| Cambio en autenticación, pagos o datos críticos | Ciclo ampliado, pruebas negativas y aprobación humana |
| Cambio transversal o de arquitectura | Evaluación integral, regresión y auditoría reforzada |

Clasificar por: impacto, probabilidad de fallo, criticidad del negocio, alcance técnico y dificultad de reversión. **El ciclo completo (00–09) es el flujo por defecto** para producto nuevo o evaluación integral.

## 7. Métricas para evaluar la capa agéntica (§11)

| Métrica | Qué permite evaluar |
|---|---|
| Cobertura de requisitos | Requisitos verificables con caso asociado |
| Cobertura de riesgos | Riesgos con prueba o control |
| Tasa de falsos verdes detectados | Pruebas que pasan incorrectamente |
| Tasa de falsos fallos | Fallos reportados que no son defectos reales |
| Flakiness | Resultados inconsistentes entre ejecuciones |
| Tiempo de ciclo | Requisito → reporte |
| Intervenciones humanas | Cuándo y cuánto necesita una persona |
| Costo por ciclo | Tokens, llamadas y recursos de ejecución |
| Tasa de retrabajo | Trabajo repetido por errores de etapas previas |
| Calidad de trazabilidad | Resultados con vínculos y evidencia completos |

No optimizar una métrica aislada (p. ej. bajar el tiempo perdiendo cobertura no es mejora).

## 8. Cómo responde este framework a los riesgos del análisis

| Riesgo del análisis | Mitigación en este framework |
|---|---|
| 4.1 Complejidad de mantener muchos agentes | Agentes delgados; la lógica está en las skills certificadas |
| 4.2 Errores en cascada desde un requisito ambiguo | QA gate entre etapas; veredicto de análisis previo; gate humano |
| 4.3 Independencia limitada del auditor | Evidencia externa al razonamiento: logs, trazas, reporter JSON, rutas de evidencia; el agente de ejecución no modifica pruebas |
| 4.4 Solapamiento entre agentes | Un agente por etapa, propiedad exclusiva de artefactos |
| 4.5 Burocracia para cambios pequeños | Flujo proporcional al riesgo (sección 6) |
| 4.6 Falsa sensación de seguridad | Controles deterministas: esquemas JSON, checklists §5, validación mecánica, QA gates |
| 4.7 Supervisión humana insuficiente | Gate humano, veredicto `Requiere Aclaración del Negocio`, recomendación del reporte con regla mostrada |
| 4.8 Falta de evidencia experimental | Piloto de ciclo completo sobre un proyecto externo, registrado en `CIERRE-PROYECTO.md`. Ese piloto no fija el stack. El experimento comparativo (§12 del análisis) queda como paso futuro |
