---
name: qa-mantenimiento
description: Mantiene la suite de automatización tras la retrospectiva: detecta pruebas inestables (flaky) con una regla fija sobre el historial de ejecuciones, propone actualizaciones cuando cambian los requisitos y marca pruebas obsoletas, siempre con evidencia de ejecución o de documento de cambio. Usar cuando el usuario pida mantener, estabilizar, actualizar o limpiar la suite de automatización, revisar pruebas flaky o aplicar los cambios de la retrospectiva. Requiere la ruta de la suite y una carpeta con registros de ejecución (.json); los documentos de cambio son opcionales. No ejecuta la suite ni borra pruebas: propone y registra.
metadata:
  version: "1.3.0"
  stage: "mantenimiento"
compatibility: Requiere lectura y escritura de archivos locales.
allowed-tools: Read Write Glob Grep
---

# Mantenimiento de la suite (etapa 09)

Esta skill revisa el historial de ejecuciones y los cambios declarados para proponer el mantenimiento de la automatización: corrección de pruebas inestables, actualización por cambio de requisito y retirada de pruebas obsoletas. Produce un `.md` y un `.json` con los ítems de mantenimiento.

## 1. Alcance

**Dentro del alcance**
- Detectar pruebas inestables con la regla fija de la sección 3.4.
- Relacionar cambios de requisito con pruebas afectadas, si hay documento de cambio.
- Marcar como obsoleta la prueba cuyo requisito de origen fue retirado, con el impacto listado.
- Proponer acciones con prioridad y evidencia.

**Fuera del alcance.** Si el usuario lo pide, indícalo y continúa solo con la propuesta:
- Ejecutar la suite (etapa de Ejecución).
- Borrar o modificar pruebas: la skill propone; el cambio lo aplica el usuario, o el agente solo después de una confirmación explícita (`contratos\ciclo.md` §12).
- Cambiar requisitos o escenarios aprobados.

**Por qué:** una suite que nadie mantiene pierde confianza; una suite que se limpia sin evidencia pierde cobertura.

## 2. Entradas

| Entrada | Obligatoria | Si falta o falla |
|---|---|---|
| Carpeta con registros de ejecución `.json` | Sí | Si el usuario no indicó ruta, busca `ejecucion_*.json` en `directorio_salida` y en el directorio de trabajo, lista los candidatos y pide la ruta exacta. Si no hay ninguno, detén la ejecución e informa que se necesita historial de ejecuciones. |
| Ruta de la suite | Sí | Si no se declara o la ruta no existe, detén la ejecución e informa qué se esperaba. |
| Documentos de cambio (requisitos, informe de análisis actualizado) | No | Si se aportan, se usan para detectar requisitos modificados o retirados. Si no, ese tipo de ítems queda `No declarado`. |
| Prioridad de los escenarios (del plan o del diseño) | No | Si no se declara, la prioridad del ítem queda `Media` con la nota `No declarado: prioridad de origen`. |
| Retrospectiva (acciones `ACC-nnn`) | No | Si se aporta, cada acción se cruza con su ítem de mantenimiento. |
| Directorio de salida | No | Usa el `directorio_salida` de la configuración. Si no hay configuración, usa `qa-outputs/` en el directorio de trabajo y créalo si no existe. |

- La fecha es la fecha actual del entorno. Si no está disponible, pídela.

## 3. Flujo de ejecución

1. **Validar entradas.** Aplica la sección 2. No continúes sin historial ni sin la ruta de la suite.
2. **Leer el historial.** Carga todos los registros de ejecución: escenario, resultado, intento, fecha y, si existe, hash o identificador de la versión de la prueba.
3. **Ordenar por escenario y fecha.** Construye la serie temporal de resultados de cada `ESC-nnn`.
4. **Detectar inestabilidad con regla fija.** Una prueba es `flaky` cuando, **sin cambio declarado** en su implementación, cumple las tres condiciones a la vez:
   - la serie tiene **3 o más ejecuciones** registradas;
   - en esa serie aparecen **ambos resultados** `PASS` y `FAIL`;
   - el periodo arranca en la última modificación declarada de la prueba; si la hubo, se reinicia desde ahí.
   - Si tiene menos de 3 ejecuciones, el veredicto es `No verificado: historial insuficiente`.
   - Si solo tiene `FAIL` (ningún `PASS`), **no es inestable**: se registra como ítem `correccion` con la evidencia de esos `FAIL`. **Motivo:** sin esta categoría, un fallo real se confunde con inestabilidad o se ignora.
   - Si la traza o la nota del registro muestra `Timeout de presupuesto` y el observable se cumplió después del corte, el ítem es `presupuesto`, no `correccion` de localizador. La acción conserva el `FAIL`, no cambia el localizador y no sube el timeout. **Motivo:** el corte de duración no demuestra un selector roto.
   - Si el mismo `ESC-nnn` es `PASS` en un navegador declarado y `FAIL` por timeout en otro, y la traza muestra que el localizador resolvió y el elemento existía, no se propone cambio de localizador. Si la evidencia muestra anuncios o rastreadores de terceros retrasando la estabilidad, la acción propuesta aísla esas peticiones en el fixture o setup base. Esa acción no usa pausa fija, no fuerza la acción, no agrega reintentos y no sube el timeout. **Motivo:** el elemento presente y el `PASS` del otro navegador descartan un selector roto; el retraso de terceros se aísla en red, no se tapa con espera ni con reintento.
   - **Motivo:** con un umbral fijo y un periodo definido, dos revisores coinciden en qué es inestable y qué es un fallo real.
5. **Detectar cambios de requisito.** Si hay documento de cambio, lista los requisitos modificados o retirados y las pruebas que los referencian vía `ESC-nnn` → `CP-xxx` → requisito.
   - Requisito modificado → ítem `actualizacion`.
   - Requisito retirado → ítem `obsoleto`, listando qué cobertura se pierde.
   - Sin documento de cambio: `No declarado`.
6. **Cruzar con la retrospectiva.** Si se aportó, cada acción `ACC-nnn` relacionada con la suite genera un ítem con su ID de origen.
7. **Priorizar con regla fija.**
   - **Alta:** ítem `flaky` en un escenario de prioridad Alta, u `obsoleto` que deja un flujo principal sin cobertura.
   - **Media:** `actualizacion` de requisito o `flaky` de prioridad Media.
   - **Baja:** el resto, incluido todo ítem `presupuesto`.
   - Sin prioridad disponible: `Media` con nota `No declarado: prioridad de origen`.
8. **Proponer la acción.** Cada ítem lleva ID `MNT-001`, …, tipo, prioridad, evidencia (IDs de ejecución o documento de cambio) y acción propuesta. **No se borra ni se modifica nada.**
9. **Redactar la propuesta.** Usa `assets/mantenimiento-template.md` y `assets/mantenimiento-schema.json`. Conserva sus secciones y campos.
10. **Verificar.** Recorre la sección 5. Corrige todo lo que falle y vuelve a verificar la lista completa. Máximo 2 ciclos de corrección. Si tras el segundo sigue fallando algo, no guardes nada e informa qué puntos fallan.
11. **Guardar.** Aplica la sección 4.

## 4. Salida y nomenclatura

Se generan dos archivos en el directorio de salida:

- `mantenimiento_<nombre>_<AAAA-MM-DD>.md`
- `mantenimiento_<nombre>_<AAAA-MM-DD>.json`

`<nombre>` es el nombre de la carpeta de historial, sin normalizar.

**Si alguno de los dos ya existe:** no sobrescribas nada. Informa al usuario y espera confirmación explícita para guardar con sufijo `_v2`, `_v3`. Sin confirmación, no guardes nada.
- **Por qué:** cada propuesta de mantenimiento es evidencia de una revisión concreta de la suite.

**Tras guardar:** comprueba que ambos archivos existen, que se pueden leer y que el `.json` es JSON válido. Si uno falla, informa cuál se guardó y cuál no, sin borrar ni modificar nada.

## 5. Lista de verificación antes de guardar

- [ ] Las secciones están presentes y en el orden de la plantilla.
- [ ] Todo ítem tiene `MNT-nnn`, tipo, prioridad, evidencia y acción propuesta.
- [ ] Todo ítem `flaky` cita una serie de 3 o más ejecuciones que contiene `PASS` y `FAIL`, sin cambio declarado.
- [ ] Todo ítem `presupuesto` cita el timeout de presupuesto y no propone cambio de localizador ni subida de timeout.
- [ ] Un `FAIL` por timeout en un solo navegador, con el localizador resuelto y el elemento presente, no propone cambio de localizador, pausa fija, acción forzada, reintento ni subida de timeout.
- [ ] Todo ítem `obsoleto` lista la cobertura que se pierde.
- [ ] Ninguna prueba fue borrada ni modificada: solo se propone.
- [ ] Sin documento de cambio, los ítems de actualización figuran `No declarado`.
- [ ] Los conteos del resumen coinciden con la lista de ítems.
- [ ] El `.json` es válido y coincide con el `.md`.
- [ ] Los nombres de archivo siguen la sección 4.

## 6. Vocabulario para datos ausentes

| Situación | Valor |
|---|---|
| Un dato no está declarado | `No declarado` |
| Documento de cambio no aportado | `No declarado` |
| Sin historial suficiente para juzgar | `No verificado: historial insuficiente` |
| Dato sensible | `[dato omitido]` |

## 7. Restricciones

| Debe | Debería | Podría | No hará |
|---|---|---|---|
| Evidenciar cada ítem con ejecuciones o documentos. Aplicar la regla fija de inestabilidad. Priorizar con la regla fija. Verificar la lista de la sección 5 antes de guardar. | Ordenar los ítems por prioridad. Agrupar ítems del mismo tipo. | Cruzar los ítems con las acciones `ACC-nnn` de la retrospectiva. | Borrar ni modificar pruebas. Ejecutar la suite. Cambiar requisitos ni escenarios aprobados. Sobrescribir sin confirmación. |

## 8. Gotchas

- **Inestable frente a roto.** `flaky` exige `PASS` y `FAIL` en una serie de 3 o más ejecuciones; un `FAIL` consistente es fallo real y se registra como `correccion`, nunca como inestabilidad.
- **Presupuesto frente a localizador.** Si el observable se cumplió después del corte de timeout, el ítem es `presupuesto`. Cambiar el localizador o subir el timeout no es la acción.
- **Un navegador pasa y el otro agota el timeout.** Si el localizador resolvió y el elemento existía, no se cambia el selector. Si anuncios o rastreadores de terceros retrasaron la estabilidad, se propone aislar esas peticiones en el setup base, sin pausa fija, sin `force`, sin reintento y sin subir el timeout.
- **Propuesta frente a cambio.** El mantenimiento termina en una propuesta; el cambio de código lo aplica el usuario.
- **Historial insuficiente.** Con menos de 3 ejecuciones de un escenario, el veredicto es `No verificado: historial insuficiente`, nunca `flaky`.

## 9. Definición de terminación (QA gate de la etapa)

La skill termina cuando:

- la propuesta `.md` y el `.json` existen, se leen y el `.json` es válido;
- todo ítem tiene evidencia verificable;
- la regla de inestabilidad se aplicó con sus 3 ejecuciones mínimas;
- un timeout de presupuesto no se propuso como cambio de localizador;
- un timeout de un solo navegador, con el elemento presente, no se propuso como cambio de localizador ni como subida de timeout;
- no se modificó ni borró nada de la suite;
- los nombres de archivo cumplen la sección 4.

**Etapa bloqueada:** si falta una entrada obligatoria (sección 2), la skill termina en estado **BLOQUEADA**: no se guarda ningún archivo y se informa qué entrada falta y qué se esperaba. La skill no genera un informe de bloqueo.

Si algún punto falla tras 2 ciclos de corrección, no se guarda nada.

## 10. Recursos

- `assets/mantenimiento-template.md`: estructura de la propuesta `.md`.
- `assets/mantenimiento-schema.json`: contrato del resumen `.json`.
