---
name: qa-reporte
description: Consolida los resultados de ejecución y el estado de los hallazgos de análisis en un reporte de QA con métricas calculadas desde los archivos de origen, trazabilidad de cada número y una recomendación determinista. Usar cuando el usuario pida generar el reporte de QA, resumir los resultados de la ejecución, informar el estado del ciclo o preparar el reporte para las partes interesadas. Requiere la ruta del registro de ejecución (.json); el informe de análisis y el plan de pruebas son opcionales pero si existen se usan para cobertura y hallazgos abiertos. No ejecuta pruebas ni corrige resultados.
metadata:
  version: "1.0.0"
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

**Fuera del alcance.** Si el usuario lo pide, indícalo y continúa solo con el reporte:
- Ejecutar pruebas o repetir la ejecución.
- Modificar resultados o hallazgos.
- Decidir la aceptación del producto (eso es del usuario).

**Por qué:** una métrica que no se puede rastrear hasta su archivo de origen no es una métrica: es una opinión.

## 2. Entradas

| Entrada | Obligatoria | Si falta o falla |
|---|---|---|
| Registro de ejecución `.json` (o `.md`) | Sí | Si el usuario no indicó ruta, busca `ejecucion_*.json` y `ejecucion_*.md` en el directorio de trabajo, lista los candidatos y pide la ruta exacta. Si no hay, o el archivo no existe o no contiene resultados, detén la ejecución e informa qué se esperaba. |
| Mapeo de implementación `.json` | No | Si se aporta, permite calcular la cobertura caso → escenario. Si no, o si el archivo no existe, la cobertura es `No declarado`. |
| Informe de análisis `.md` o `.json` | No | Si se aporta, se listan los hallazgos abiertos. Si no, esa sección figura `No declarado`. |
| Plan de pruebas `.md` o `.json` | No | Si se aporta, se calcula la cobertura. Si no, la cobertura figura `No declarado`. |
| Directorio de salida | No | Usa `qa-reporte/` en el directorio de trabajo y créalo si no existe. |

- La fecha es la fecha actual del entorno. Si no está disponible, pídela.

## 3. Flujo de ejecución

1. **Validar entradas.** Aplica la sección 2.
2. **Leer el registro de ejecución.** Extrae resultados por categoría, intento, duración y evidencia.
3. **Calcular métricas.** Totales, porcentajes y duración se derivan de los conteos del registro: `porcentaje_pass = pass × 100 / alcance_total` (redondeado a 1 decimal; si `alcance_total` es 0, `No declarado`). **Integridad:** `pass + fail + error + blocked` debe ser igual a `alcance_total`; si no coincide, no guardes nada e informa que el registro de ejecución es inconsistente. **Por qué:** calcular desde el origen permite que un revisor repita la cuenta.
4. **Cobertura (si hay plan).** Compara los `CP-xxx` del plan con los `ESC-nnn` ejecutados mediante el mapeo de implementación. Si falta el mapeo, cobertura `No declarado`.
5. **Hallazgos abiertos (si hay análisis).** Lista gaps, riesgos y ambigüedades que siguen abiertos, con su ID (`GAP-xxx`, `RSK-xxx` o `AMB-xxx`), severidad o impacto y veredicto vigente.
6. **Recomendación con precedencia fija.** Se aplica en este orden y se detiene en la primera que cumple:
   1. Veredicto de análisis `Bloqueado por Gaps Críticos` → **`Requiere aclaración del negocio`**.
   2. Ejecución con `ERROR` o `BLOCKED` mayores que 0 → **`Requiere desbloqueo`**.
   3. Ejecución con `FAIL` mayor que 0 → **`Requiere corrección`**.
   4. En cualquier otro caso → **`Apto para continuar`**.
   - **Motivo:** sin precedencia, el mismo informe puede recomendar dos cosas según quién lo resuma.
7. **Redactar el reporte.** Usa `assets/reporte-template.md` y `assets/reporte-schema.json`. Conserva sus secciones y campos.
8. **Verificar.** Recorre la sección 5. Corrige todo lo que falle y vuelve a verificar la lista completa. Máximo 2 ciclos de corrección. Si tras el segundo sigue fallando algo, no guardes nada e informa qué puntos fallan.
9. **Guardar.** Aplica la sección 4.

## 4. Salida y nomenclatura

Se generan dos archivos en el directorio de salida:

- `reporte_qa_<nombre>_<AAAA-MM-DD>.md`
- `reporte_qa_<nombre>_<AAAA-MM-DD>.json`

`<nombre>` es el nombre del registro de ejecución sin extensión, **sin el sufijo de fecha `_<AAAA-MM-DD>`** (para que la fecha no se acumule entre etapas) y sin normalizar.

**Si alguno de los dos ya existe:** no sobrescribas nada. Informa al usuario y espera confirmación explícita para guardar con sufijo `_v2`, `_v3`. Sin confirmación, no guardes nada.
- **Por qué:** cada reporte es evidencia del estado del ciclo en una fecha concreta.

**Tras guardar:** comprueba que ambos archivos existen, que se pueden leer y que el `.json` es JSON válido. Si uno falla, informa cuál se guardó y cuál no, sin borrar ni modificar nada.

## 5. Lista de verificación antes de guardar

- [ ] Las secciones están presentes y en el orden de la plantilla.
- [ ] Cada métrica coincide con los conteos del registro de ejecución.
- [ ] Cada porcentaje está calculado con la fórmula de la sección 3.3.
- [ ] Toda cifra traza a su archivo de origen.
- [ ] Los hallazgos abiertos citan su `GAP-xxx`, `RSK-xxx` o `AMB-xxx`.
- [ ] `pass + fail + error + blocked` es igual a `alcance_total`; si no, no se guardó nada.
- [ ] La recomendación sigue la precedencia de la sección 3.6 y muestra la regla aplicada.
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
- cada métrica coincide con su archivo de origen;
- la recomendación aplica la precedencia y muestra la regla aplicada;
- lo no proporcionado figura `No declarado`;
- los nombres de archivo cumplen la sección 4.

**Etapa bloqueada:** si falta una entrada obligatoria (sección 2), la skill termina en estado **BLOQUEADA**: no se guarda ningún archivo y se informa qué entrada falta y qué se esperaba. La skill no genera un informe de bloqueo.

Si algún punto falla tras 2 ciclos de corrección, no se guarda nada.

## 10. Recursos

- `assets/reporte-template.md`: estructura del reporte `.md`.
- `assets/reporte-schema.json`: contrato del resumen `.json`.
