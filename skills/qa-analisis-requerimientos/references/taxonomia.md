# Taxonomía del análisis de requerimientos

Reglas de clasificación, severidad, riesgo, veredicto, orden de filas y criterio de preguntas. Las usa `SKILL.md` antes de clasificar cualquier hallazgo.

Los tres dictámenes, los niveles y los umbrales de este archivo salen de las definiciones y los ejemplos del `SKILL.md` de la etapa. Lo que el material no define se marca `No declarado`.

## 1. Tipos de hallazgo

| Tipo | Definición | Motivo |
|---|---|---|
| **Gap** | Un requisito que falta o está incompleto (sin formato, límite o mensaje declarado). | Lo ausente no se puede asertar; completarlo por cuenta propia sería inventar requisitos. |
| **Ambigüedad** | Un texto que existe pero admite varias lecturas, no se puede comprobar o se contradice con otro texto del documento. | Impide una aserción determinista sin que falte el requisito. |
| **Riesgo** | Efecto posible derivado de un gap o una ambigüedad, valorado por probabilidad e impacto. | Prioriza qué aclarar primero. |

**Exclusiones.** Lo que el documento declara fuera de alcance no es un gap. Si esa misma cosa aparece descrita o exigida en otra sección, es una ambigüedad que cita ambas secciones.

## 2. Flujos principales

- Son principales solo los flujos que el documento o `context.md` **declaran** como principales.
- Si ninguno lo declara, se registra `No declarado`. No se supone.
- Motivo: sin declaración, la misma regla se clasifica como principal o secundaria según quien la lea.

## 3. Severidad de los gaps

| Nivel | Criterio operativo (comprobable) | Efecto |
|---|---|---|
| **Alta** | Gap confirmado que contradice lo observado en la UI o impide una aserción determinista (ej.: «obligatorio» y el campo sin marca de obligatorio). | Alcanza el umbral de bloqueo. |
| **Media** | Requisito incompleto que **no impide una aserción determinista** y sin contradicción observada (falta formato, límite o mensaje), incluido el pendiente de verificación por falta de fuente de UI. | No bloquea; se informa y genera pregunta. |

**Precedencia entre niveles:** si un gap cumple los criterios de ambos niveles, aplica **Alta**: impedir una aserción determinista prevalece sobre estar incompleto. Media es solo para lo que no bloquea la aserción.

Los ejemplos del `SKILL.md` solo evidencian los niveles Alta y Media. Un hallazgo que no encaje en ninguno se registra como `Media` con la nota `No declarado: nivel no definido`.

## 4. Probabilidad e impacto (riesgo)

| Probabilidad | Criterio operativo |
|---|---|
| **Alta** | Ya se observó en la UI o es consecuencia directa de un gap confirmado. |
| **Media** | Puede materializarse si el gap o la ambigüedad no se aclara. |
| **Baja** | Depende de una combinación excepcional. |

| Impacto | Criterio operativo |
|---|---|
| **Alto** | Impide una aserción determinista o afecta el flujo principal. |
| **Medio** | Afecta validaciones o flujos secundarios. |
| **Bajo** | No afecta flujos ni aserciones. |

**Matriz de riesgo:**

| Probabilidad \ Impacto | Bajo | Medio | Alto |
|---|---|---|---|
| **Alta** | Medio | Alto | Crítico |
| **Media** | Bajo | Medio | Alto |
| **Baja** | Bajo | Bajo | Alto |

## 5. Veredicto

Solo existen tres dictámenes. Se aplican en este orden de precedencia:

1. **`Bloqueado por Gaps Críticos`** — si existe algún gap con severidad Alta, o algún riesgo con nivel Crítico.
2. **`Requiere Aclaración del Negocio`** — si no se cumple 1 y existe alguna ambigüedad con impacto Alto.
3. **`Listo para Desarrollo`** — en cualquier otro caso. No significa sin hallazgos: indica que ningún hallazgo alcanza los umbrales de bloqueo o de aclaración. Los hallazgos bajo umbral se informan igualmente.

**Por qué:** la precedencia evita que el mismo informe reciba dos dictámenes según quién lo lea.

El veredicto de un informe **es preliminar**: depende de lo declarado en el documento y de lo observado en la fuente de UI.

## 6. Orden de filas e IDs

| Matriz | ID | Orden de filas |
|---|---|---|
| Gaps | `GAP-001`, `GAP-002`, … | Severidad Alta primero, después Media; dentro de cada nivel, orden de aparición en el documento. |
| Riesgos | `RSK-001`, `RSK-002`, … | Nivel Crítico primero, después Alto y Medio; dentro de cada nivel, orden de aparición. |
| Ambigüedades | `AMB-001`, `AMB-002`, … | Impacto Alto primero, después Medio y Bajo; dentro de cada nivel, orden de aparición. |
| Preguntas | `PRG-001`, `PRG-002`, … | Orden del ID del hallazgo que la origina. |

Los IDs son secuenciales desde `001` y no se reutilizan dentro del mismo informe.

## 7. Criterio de generación de preguntas

Genera preguntas para el Product Owner cuando el hallazgo cumple una de estas condiciones:

- gap con severidad **Alta**;
- riesgo con nivel **Crítico**;
- ambigüedad con impacto **Alto**;
- gap **pendiente de verificación** (severidad Media sin fuente de UI).

Reglas de cada pregunta:

- Cita el ID del hallazgo que la origina.
- Trae **al menos dos opciones**, marcadas `A)` y `B)`; puede añadir `C)`.
- Las opciones son conductos posibles, no la respuesta del documento.
- Si ningún hallazgo cumple las condiciones, el informe figura **`Sin preguntas abiertas`**.

**Motivo:** una pregunta sin opciones obliga al negocio a redactar la solución; con opciones solo confirma cuál aplica.
