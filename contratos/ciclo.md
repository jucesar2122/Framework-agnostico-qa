# Contrato único del ciclo de QA

Este archivo es la fuente operativa del ciclo. Fichas, gates, orquestador, skills y agentes lo citan. Si otro archivo del framework contradice este contrato, prevalece este archivo y la contradicción se corrige en el otro archivo.

**Motivo:** un ciclo profesional necesita una sola regla de configuración, salida, IDs, gates y dictamen. Varias reglas distintas producen artefactos que no se pueden auditar juntos.

## 1. Configuración del ciclo

La configuración vive en el proyecto, nunca dentro de este framework.

| Campo | Obligatorio | Si falta |
|---|---|---|
| `directorio_trabajo` (ruta absoluta) | Sí | El orquestador se detiene y la solicita. |
| `documento_funcional` (ruta absoluta `.md`) | Sí, para llegar a Análisis | Discovery puede listar candidatos. Sin ruta exacta, Análisis no arranca. |
| `directorio_salida` (ruta absoluta) | No | `<directorio_trabajo>\qa-outputs` |
| `herramienta` y `version_herramienta` | Sí, al llegar a Implementación | Implementación queda BLOQUEADA. |
| `ruta_suite` (ruta absoluta) | Sí, al llegar a Implementación | Implementación se detiene. |
| `comando` | Sí, al llegar a Ejecución | Ejecución queda BLOQUEADA. El comando no se infiere. |
| `entorno` | No | Se registra `No declarado`. |
| `navegadores` | No | Se registra `No declarado`. La corrida usa solo lo que el comando declare. |
| `reintentos` | No | `0`. Un reintento del runner no convierte un `FAIL` en `PASS` de primer intento. |
| `timeout_ms` | No | `No declarado`. El framework no sube el timeout para forzar un verde. El registro anota el timeout que la herramienta aplicó. |
| `pass_rate_min` | No | El dictamen de release queda `No declarado`. |
| `defectos_criticos_max` | No | El dictamen de release queda `No declarado` si tampoco hay `pass_rate_min`. |
| `flakiness_max` | No | La flakiness se informa; el dictamen no usa un umbral inventado. |
| `autorizacion_continuar_analisis` | No | Si el veredicto de Análisis es `Bloqueado por Gaps Críticos` o `Requiere Aclaración del Negocio`, el ciclo se detiene. |

Plantilla: `templates\cycle.config.template.yaml`.

El orquestador escribe el estado en `<directorio_salida>\estado_ciclo.md`.

## 2. Orden del ciclo

1. `00` Discovery  
2. `01` Análisis  
3. `02` Planificación  
4. `03` Refinamiento  
5. `04` Diseño, con Gate humano  
6. `05` Implementación  
7. `06` Ejecución  
8. `07` Reporte  
9. `08` Retro  
10. `09` Mantenimiento  

El Gate humano ocurre dentro de Diseño: la skill propone, se detiene y espera. Implementación no arranca mientras el gate esté `pendiente`.

## 3. IDs

| Pieza | ID |
|---|---|
| Gap | `GAP-001` |
| Riesgo | `RSK-001` |
| Ambigüedad | `AMB-001` |
| Pregunta | `PRG-001` |
| Caso | `CP-001` |
| Escenario | `ESC-001` |
| Acción de retro | `ACC-001` |
| Ítem de mantenimiento | `MNT-001` |

Los IDs no se reasignan. Un identificador de otro formato no entra en los esquemas de este framework.

## 4. Salida y nombres

Todas las etapas escriben en `directorio_salida`. Los nombres de archivo siguen la skill de cada etapa. Una etapa no sobrescribe un archivo existente. Si el usuario pide repetir la etapa y el archivo del día ya existe, esa petición autoriza guardar con el siguiente sufijo `_v2`, `_v3`. El archivo anterior se conserva.

`context.md` se busca, en este orden: `directorio_salida`, `directorio_trabajo`, carpeta del documento funcional. Si no aparece, se registra `No declarado`.

## 5. Gate humano

- Quién decide: la persona que el usuario nombra. El orquestador y la skill no rellenan ese nombre.
- Qué se registra por escenario: `aprobado` o `rechazado`, `decisor`, `fecha_decision` (`AAAA-MM-DD`).
- Rechazo: lleva motivo. Sin motivo, `No declarado` y se pregunta una sola vez más.
- Gate `completado`: todos los escenarios elegibles tienen decisión, decisor y fecha reales.
- Falta nombre o fecha: el campo queda `No declarado` y el gate sigue `pendiente`.

## 6. Gate de etapa y fallo

Cada etapa termina cuando cumple la definición de terminación de su skill y el criterio de `gates\qa-gates.md`.

Si el gate falla: el mismo sub-agente corrige, máximo 2 intentos. Si sigue fallando, el ciclo se detiene, la salud queda `INCOMPLETE` y no se despacha la etapa siguiente.

## 7. Veredicto de Análisis

| Veredicto | Avance |
|---|---|
| `Listo para Desarrollo` | Sigue a Planificación. |
| `Requiere Aclaración del Negocio` | El ciclo se detiene. Solo continúa si el usuario deja `autorizacion_continuar_analisis` con nombre y fecha. |
| `Bloqueado por Gaps Críticos` | Igual que la fila anterior. |

Una ambigüedad de impacto Alto genera pregunta `PRG-nnn` con opciones A) y B). `Sin preguntas abiertas` solo aplica cuando ningún hallazgo cumple el criterio de la taxonomía.

## 8. Diseño cuando no hay flujos declarados

Si ni el documento ni `context.md` declaran flujos, el caso no entra solo a la propuesta. Queda no elegible hasta que el usuario lo incluya de forma explícita en el Gate humano.

## 9. Ejecución multi-navegador

- Si `navegadores` está declarado, cada `ESC-nnn` produce una fila por navegador.
- `alcance_total` cuenta filas de resultado, no escenarios únicos.
- Cada fila registra `navegador`. Si no hay navegadores declarados, `navegador` = `No declarado`.
- Un mismo `ESC-nnn` puede ser `PASS` en un navegador y `FAIL` o `ERROR` en otro. El resumen no oculta esa diferencia.

## 10. Clasificación de resultado

| Resultado | Cuándo |
|---|---|
| `PASS` | La prueba terminó y la aserción se cumplió. |
| `FAIL` | La prueba corrió y la aserción no se cumplió, incluido el timeout de espera de un observable esperado. |
| `ERROR` | La prueba no pudo ejecutarse: entorno caído, navegador ausente, página de carga o cola llena antes de la aserción, dependencia rota. |
| `BLOCKED` | No se ejecutó: sin implementación, skip, dato o entorno no declarado cuando era obligatorio para lanzar. |

Un timeout no se reclasifica como `PASS` porque la traza muestre el flujo después del corte.

Si `timeout_ms` está `No declarado`, el registro anota el timeout que la herramienta aplicó. Si la traza muestra que el observable se cumplió después de ese corte, la nota dice `Timeout de presupuesto` y el resultado permanece `FAIL`.

El cupo es de 3 intentos por alcance que sí lanzaron el navegador del proyecto. Un intento que no llega a abrir ese ejecutable se conserva como evidencia, con `cuenta_para_cupo` = `false`, y no consume el cupo.

## 11. Dictamen de release

El reporte cita el registro de ejecución vigente: el de mayor intento con `cuenta_para_cupo` verdadero, o la ruta que el usuario indique. Un registro anterior no alimenta las métricas vigentes.

El reporte emite dos juicios distintos:

1. **Recomendación técnica:** `Requiere aclaración del negocio` / `Requiere desbloqueo` / `Requiere corrección` / `Apto para continuar`.
2. **Dictamen de release:** `GO` / `NO-GO` / `No declarado`.

Reglas del dictamen, en este orden:

1. Si no hay `pass_rate_min` declarado en el plan ni en la configuración → `No declarado`.
2. Si `ERROR` > 0 o `BLOCKED` > 0 → `NO-GO`.
3. Si `porcentaje_pass` < `pass_rate_min` → `NO-GO`.
4. Si `defectos_criticos_max` está declarado y los defectos críticos abiertos lo superan → `NO-GO`.
5. Si `flakiness_max` está declarado y la flakiness lo supera → `NO-GO`.
6. En cualquier otro caso con umbral declarado → `GO`.

`Apto para continuar` no equivale a `GO`. La salud del ciclo `PASS` significa que las 10 etapas recorrieron sus gates. Un ciclo `PASS` puede cerrar con release `NO-GO` o `No declarado`.

## 12. Mantenimiento

La etapa 09 propone. El cambio de código lo aplica una persona, o el agente solo después de una confirmación explícita del usuario. Un parche de localizador o espera, con la regla igual, se anota `selector/sincronización`. Cambiar el valor esperado es un defecto, no un arreglo.

Si la traza muestra que el observable se cumplió después del corte de timeout, el ítem es `presupuesto`: se conserva el `FAIL`, no se cambia el localizador y no se sube el timeout.

Si el mismo `ESC-nnn` es `PASS` en un navegador declarado y `FAIL` por timeout en otro, y la traza muestra que el localizador resolvió y el elemento existía, no se propone cambio de localizador. Si la evidencia muestra anuncios o rastreadores de terceros retrasando la estabilidad, la acción propuesta aísla esas peticiones en el fixture o setup base. Esa acción no usa pausa fija, no fuerza la acción, no agrega reintentos y no sube el timeout.

## 13. Artefactos

Los artefactos del ciclo quedan en el proyecto, en `directorio_salida`. Este framework no guarda resultados de un proyecto concreto.
