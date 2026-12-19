---
name: qa-reporte
description: Consolida los resultados de ejecución y el estado de los hallazgos de análisis en un reporte de QA con métricas calculadas desde los archivos de origen, trazabilidad de cada número, una recomendación determinista y un dictamen de release separado. Usar cuando el usuario pida generar el reporte de QA, resumir los resultados de la ejecución, informar el estado del ciclo o preparar el reporte para las partes interesadas. Requiere la ruta del registro de ejecución (.json); el informe de análisis y el plan de pruebas son opcionales pero si existen se usan para cobertura y hallazgos abiertos. No ejecuta pruebas ni corrige resultados.
metadata:
  version: "1.3.0"
  stage: "reporte"
compatibility: Requiere lectura y escritura de archivos locales.
allowed-tools: Read Write Glob Grep
---

# Reporte de QA (etapa 07)

Esta skill consolida lo que el ciclo produjo: resultados de ejecución, cobertura frente al plan y hallazgos de análisis todavía abiertos. Produce un reporte `.md` y un resumen `.json`.

## 1. Alcance

**Dentro del alcance**
- Calcular métricas de ejecución desde el registro de origen.
- Calcular cobertura frente al plan, si se aporta.
- Listar hallazgos de análisis abiertos, si se aporta el informe.
- Emitir la recomendación con la regla de precedencia fija.
- Emitir el dictamen de release (`GO` / `NO-GO` / `No declarado`) por separado, según `contratos\ciclo.md` §11.

**Fuera del alcance.** Si el usuario lo pide, indícalo y continúa solo con el reporte:
- Ejecutar pruebas o repetir la ejecución.
- Modificar resultados o hallazgos.
- Decidir la aceptación del producto (eso es del usuario).

**Por qué:** una métrica que no se puede rastrear hasta su archivo de origen no es una métrica: es una opinión.

## 2. Entradas

| Entrada | Obligatoria | Si falta o falla |
|---|---|---|
| Registro de ejecución `.json` (o `.md`) | Sí | Si el usuario indicó ruta, usa esa. Si no, busca `ejecucion_*.json` en `directorio_salida` y usa el de mayor `intento` con `cuenta_para_cupo` verdadero; si el esquema anterior no trae ese campo, usa el de mayor intento o el sufijo `_vN` más alto. Declara la ruta y el intento. Un registro anterior no alimenta las métricas vigentes. Si no hay, o el archivo no existe o no contiene resultados, detén la ejecución e informa qué se esperaba. |
| Mapeo de implementación `.json` | No | Si se aporta, permite calcular la cobertura caso → escenario. Si no, o si el archivo no existe, la cobertura es `No declarado`. |
| Informe de análisis `.md` o `.json` | No | Si se aporta, se listan los hallazgos abiertos. Si no, esa sección figura `No declarado`. |
| Plan de pruebas `.md` o `.json` | No | Si se aporta, se calcula la cobertura. Si no, la cobertura figura `No declarado`. |
| Umbrales de release (`pass_rate_min`, `defectos_criticos_max`, `flakiness_max`) | No | Si no están en el plan ni en la configuración, el dictamen de release es `No declarado`. No se inventa un umbral. |
| Directorio de salida | No | Usa el `directorio_salida` de la configuración. Si no hay configuración, usa `qa-outputs/` en el directorio de trabajo y créalo si no existe. |

- La fecha es la fecha actual del entorno. Si no está disponible, pídela.

## 3. Flujo de ejecución

1. **Validar entradas.** Aplica la sección 2.
2. **Leer el registro de ejecución vigente.** Extrae resultados por categoría, intento, duración y evidencia. El Markdown cita ese archivo y ese intento.
3. **Calcular métricas.** Totales, porcentajes y duración se derivan de los conteos del registro: `porcentaje_pass = pass × 100 / alcance_total` (redondeado a 1 decimal; si `alcance_total` es 0, `No declarado`). **Integridad:** `pass + fail + error + blocked` debe ser igual a `alcance_total`; si no coincide, no guardes nada e informa que el registro de ejecución es inconsistente. **Por qué:** calcular desde el origen permite que un revisor repita la cuenta.
4. **Cobertura (si hay plan).** Compara los `CP-xxx` del plan con los `ESC-nnn` ejecutados mediante el mapeo de implementación. Si falta el mapeo, cobertura `No declarado`.
5. **Hallazgos abiertos (si hay análisis).** Lista gaps, riesgos y ambigüedades que siguen abiertos, con su ID (`GAP-xxx`, `RSK-xxx` o `AMB-xxx`), severidad o impacto y veredicto vigente.
6. **Recomendación con precedencia fija.** Se aplica en este orden y se detiene en la primera que cumple:
   1. Veredicto de análisis `Bloqueado por Gaps Críticos` → **`Requiere aclaración del negocio`**.
   2. Ejecución con `ERROR` o `BLOCKED` mayores que 0 → **`Requiere desbloqueo`**.
   3. Ejecución con `FAIL` mayor que 0 → **`Requiere corrección`**.
   4. En cualquier otro caso → **`Apto para continuar`**.
   - **Motivo:** sin precedencia, el mismo informe puede recomendar dos cosas según quién lo resuma.
   - **Conflicto de oráculos.** Si dos fuentes completas contradicen el resultado esperado, se escribe `Conflicto de oráculos` en el Markdown, con las dos fuentes. No se elige la fuente ganadora y no se crea un valor nuevo de `recomendacion.valor`. Si ninguna regla 1, 2 o 3 ya se cumple por el registro, no se aplica la regla 4 y no se guarda el JSON: el dato queda en `datos_ausentes` solo cuando el archivo sí se guarda por otra regla, con valor `No declarado`.
   - **Custodia.** El Markdown cierra con una línea: las reglas que el registro cita como cubiertas, y los bloqueos o silencios (`skip`, `xfail`, o una etapa que no se guardó). No se inventan reglas que el registro no cite. Esa línea no añade un campo al JSON.
7. **Dictamen de release, distinto de la recomendación.** Aplica `contratos\ciclo.md` §11, en este orden: sin `pass_rate_min` declarado → `No declarado`; `ERROR` o `BLOCKED` > 0 → `NO-GO`; `porcentaje_pass` < `pass_rate_min` → `NO-GO`; defectos críticos abiertos por encima de `defectos_criticos_max` si ese umbral está declarado → `NO-GO`; flakiness por encima de `flakiness_max` si está declarado → `NO-GO`; en otro caso con umbral declarado → `GO`. `Apto para continuar` no equivale a `GO`. **Por qué:** un ciclo puede recorrer sus gates y el producto seguir sin cumplir el umbral declarado.
8. **Redactar el reporte.** Usa `assets/reporte-template.md` y `assets/reporte-schema.json`. Conserva sus secciones y campos.
9. **Verificar.** Recorre la sección 5. Corrige todo lo que falle y vuelve a verificar la lista completa. Máximo 2 ciclos de corrección. Si tras el segundo sigue fallando algo, no guardes nada e informa qué puntos fallan.
10. **Guardar.** Aplica la sección 4.

## 4. Salida y nomenclatura

Se generan dos archivos en el directorio de salida:

- `reporte_qa_<nombre>_<AAAA-MM-DD>.md`
- `reporte_qa_<nombre>_<AAAA-MM-DD>.json`

`<nombre>` es el nombre del registro de ejecución sin extensión, **sin el sufijo de fecha `_<AAAA-MM-DD>`** (para que la fecha no se acumule entre etapas) y sin normalizar.

**Si alguno de los dos ya existe:** no sobrescribas nada. Si el usuario pidió repetir la ejecución o el reporte, esa petición autoriza guardar con el siguiente sufijo `_v2`, `_v3`. Si no hubo esa petición, informa y espera confirmación. Sin confirmación, no guardes nada.
- **Por qué:** cada reporte es evidencia del estado del ciclo en una fecha concreta. El reporte anterior se conserva.

**Tras guardar:** comprueba que ambos archivos existen, que se pueden leer y que el `.json` es JSON válido. Si uno falla, informa cuál se guardó y cuál no, sin borrar ni modificar nada.

## 5. Lista de verificación antes de guardar

- [ ] Las secciones están presentes y en el orden de la plantilla.
- [ ] Cada métrica coincide con los conteos del registro de ejecución vigente, y el Markdown cita ese archivo y ese intento.
- [ ] Cada porcentaje está calculado con la fórmula de la sección 3.3.
- [ ] Toda cifra traza a su archivo de origen.
- [ ] Los hallazgos abiertos citan su `GAP-xxx`, `RSK-xxx` o `AMB-xxx`.
- [ ] `pass + fail + error + blocked` es igual a `alcance_total`; si no, no se guardó nada.
- [ ] La recomendación sigue la precedencia de la sección 3.6 y muestra la regla aplicada.
- [ ] El dictamen de release es `GO`, `NO-GO` o `No declarado` según `contratos\ciclo.md` §11, y no se copia de la recomendación.
- [ ] Un conflicto de oráculos no elige fuente ni crea un valor nuevo de `recomendacion.valor`.
- [ ] El Markdown cierra con la línea de custodia y esa línea no añade un campo al JSON.
- [ ] Los campos sin entrada figuran `No declarado`, no vacíos ni en cero.
- [ ] El `.json` es válido y coincide con el `.md`.
- [ ] Los nombres de archivo siguen la sección 4.

## 6. Vocabulario para datos ausentes

| Situación | Valor |
|---|---|
| Una entrada no fue proporcionada | `No declarado` |
| Una fuente no existe o no se pudo abrir | `No disponible` |
| Métrica no calculable | `No declarado` |
| Dato sensible | `[dato omitido]` |

## 7. Restricciones

| Debe | Debería | Podría | No hará |
|---|---|---|---|
| Calcular desde los archivos de origen. Aplicar la precedencia de recomendación. Marcar `No declarado` lo no proporcionado. Verificar la lista de la sección 5 antes de guardar. | Mantener el mismo orden de secciones en `.md` y `.json`. Redondear porcentajes a 1 decimal. | Añadir un resumen ejecutivo al inicio cuando el usuario lo pida. | Modificar resultados o hallazgos. Ejecutar pruebas. Rellenar entradas faltantes con ceros o estimaciones. Sobrescribir sin confirmación. |

## 8. Gotchas

- **Cero frente a no evaluado.** Sin entrada de análisis, los hallazgos no son 0: son `No declarado`.
- **Recomendación ≠ aprobación.** La recomendación es técnica; la aceptación la decide el usuario.
- **Porcentaje sin denominador.** Si el alcance es 0, el porcentaje es `No declarado`, nunca 0 %.

## 9. Definición de terminación (QA gate de la etapa)

La skill termina cuando:

- el reporte `.md` y el `.json` existen, se leen y el `.json` es válido;
- cada métrica coincide con el registro de ejecución vigente;
- la recomendación aplica la precedencia y muestra la regla aplicada;
- el dictamen de release aplica `contratos\ciclo.md` §11;
- lo no proporcionado figura `No declarado`;
- los nombres de archivo cumplen la sección 4.

**Etapa bloqueada:** si falta una entrada obligatoria (sección 2), la skill termina en estado **BLOQUEADA**: no se guarda ningún archivo y se informa qué entrada falta y qué se esperaba. La skill no genera un informe de bloqueo.

Si algún punto falla tras 2 ciclos de corrección, no se guarda nada.

## 10. Recursos

- `assets/reporte-template.md`: estructura del reporte `.md`.
- `assets/reporte-schema.json`: contrato del resumen `.json`.
