---
name: qa-refinamiento
description: Refina los casos de prueba de la etapa de planificación antes del diseño: elimina duplicados, ajusta resultados esperados poco deterministas, reordena por prioridad y registra cada cambio con motivo y origen, sin crear requisitos nuevos. Usar cuando el usuario pida refinar, depurar, consolidar o revisar los casos de prueba antes de decidir qué se automatiza. Requiere la ruta del plan de pruebas o de los casos (.md o .json); el informe de análisis es opcional, pero si existe se usa como referencia de origen. No diseña escenarios de automatización ni ejecuta pruebas.
metadata:
  version: "1.1.0"
  stage: "refinamiento"
compatibility: Requiere lectura y escritura de archivos locales.
allowed-tools: Read Write Glob Grep
---

# Refinamiento de casos (etapa 03)

Esta skill toma los casos producidos en Planificación y los deja listos para la etapa de Diseño: consolidados, sin duplicados y con cada cambio documentado. Produce un informe `.md` y un resumen `.json` con los casos refinados y el registro de cambios.

## 1. Alcance

**Dentro del alcance**
- Consolidar casos duplicados o solapados.
- Ajustar los resultados esperados que no sean observables ni deterministas.
- Reordenar por la regla de prioridad de Planificación.
- Registrar cada cambio con acción, motivo y origen.
- Listar los casos que dependen de ambigüedades abiertas, para llevarlos al Gate humano.

**Fuera del alcance.** Si el usuario lo pide, indícalo y continúa solo con el refinamiento:
- Crear casos nuevos o requisitos que el plan no declare.
- Definir los escenarios que se automatizan (etapa de Diseño).
- Ejecutar pruebas o modificar el plan de origen.

**Por qué:** el registro de cambios permite revertir cualquier decisión de refinamiento y evita que la depuración añada requisitos por la puerta trasera.

## 2. Entradas

| Entrada | Obligatoria | Si falta o falla |
|---|---|---|
| Plan de pruebas `.md` o `.json` con los casos | Sí | Si el usuario no indicó ruta, busca `plan_pruebas_*.md` y `plan_pruebas_*.json` en `directorio_salida` y en el directorio de trabajo, lista los candidatos y pide la ruta exacta. Si no hay, o el archivo no existe o no contiene casos, detén la ejecución e informa qué se esperaba. |
| Informe de análisis `.md` o `.json` | No | Si se aporta, se usa para validar el origen de cada caso. Si no, el origen es el propio plan. |
| Directorio de salida | No | Usa el `directorio_salida` de la configuración. Si no hay configuración, usa `qa-outputs/` en el directorio de trabajo y créalo si no existe. |

- La fecha es la fecha actual del entorno. Si no está disponible, pídela.

## 3. Flujo de ejecución

1. **Validar entradas.** Aplica la sección 2.
2. **Leer los casos de entrada.** Carga todos los casos con su ID, origen, prioridad, precondiciones, pasos y resultado esperado.
3. **Detectar duplicados con regla fija.** Dos casos son duplicados cuando coinciden sus precondiciones y su resultado esperado, y cubren el mismo origen.
   - Acción: fusionar en el ID de menor número; los IDs fusionados se listan en el registro de cambios.
   - **Motivo:** dos casos idénticos duplican el esfuerzo de ejecución y de mantenimiento sin añadir cobertura.
4. **Ajustar resultados no deterministas.** Si un resultado esperado no se puede observar («funciona correctamente», «es correcto»), reescríbelo como observable. Acción: `ajustar`.
   - Si para reescribirlo haría falta un dato que el documento no declara, no lo inventes: deja el caso como está y regístralo como bloqueado con origen `No declarado`.
5. **Reordenar.** Ordena los casos por prioridad (Alta, Media, Baja) y, dentro de cada nivel, por ID. Conserva la numeración original: no se reasignan IDs.
6. **Marcar dependencias.** Un caso **depende** de un hallazgo abierto solo si su resultado esperado exige asertar un dato que el hallazgo (`GAP-xxx`, `AMB-xxx`, `RSK-xxx`) deja sin declarar; si el caso puede escribirse y observarse sin ese dato, no depende. Cuando depende, márcalo con el ID del hallazgo.
   - **Motivo:** sin esta definición, «depende» se lee distinto según quién lo evalúe y el mismo caso queda `activo` o `bloqueado` según la lectura.
7. **Registrar los cambios.** Cada cambio lleva: ID del caso, acción (`mantener`, `fusionar`, `ajustar`, `bloquear`), motivo y origen. Los casos sin cambio figuran como `mantener`. El **origen** es la fuente que justifica la acción: el plan de origen por defecto; si el cambio cita un hallazgo, el ID `GAP-xxx`, `AMB-xxx` o `RSK-xxx` del informe de análisis.
8. **Redactar el informe.** Usa `assets/refinamiento-template.md` y `assets/refinamiento-schema.json`. Conserva sus secciones y campos.
9. **Verificar.** Recorre la sección 5. Corrige todo lo que falle y vuelve a verificar la lista completa. Máximo 2 ciclos de corrección. Si tras el segundo sigue fallando algo, no guardes nada e informa qué puntos fallan.
10. **Guardar.** Aplica la sección 4.

## 4. Salida y nomenclatura

Se generan dos archivos en el directorio de salida:

- `refinamiento_casos_<nombre>_<AAAA-MM-DD>.md`
- `refinamiento_casos_<nombre>_<AAAA-MM-DD>.json`

`<nombre>` es el nombre del plan de origen sin extensión, **sin el sufijo de fecha `_<AAAA-MM-DD>`** (para que la fecha no se acumule entre etapas) y sin normalizar.

**Si alguno de los dos ya existe:** no sobrescribas nada. Informa al usuario y espera confirmación explícita para guardar con sufijo `_v2`, `_v3`. Sin confirmación, no guardes nada.
- **Por qué:** el registro de cambios es evidencia; sobrescribirlo borra la trazabilidad de las decisiones.

**Tras guardar:** comprueba que ambos archivos existen, que se pueden leer y que el `.json` es JSON válido. Si uno falla, informa cuál se guardó y cuál no, sin borrar ni modificar nada.

## 5. Lista de verificación antes de guardar

- [ ] Las secciones están presentes y en el orden de la plantilla.
- [ ] Todo caso de entrada aparece en la salida con estado `activo`, `fusionado` o `bloqueado`.
- [ ] Todo cambio tiene acción (`mantener`, `fusionar`, `ajustar`, `bloquear`), motivo y origen.
- [ ] Estado y acción no se intercambian: ningún caso usa una acción como estado ni al revés.
- [ ] No se crearon casos nuevos: los IDs de salida son subconjunto de los de entrada.
- [ ] Los IDs fusionados quedaron listados.
- [ ] Ningún resultado esperado quedó sin ser observable ni marcado como bloqueado.
- [ ] Los conteos del resumen coinciden con el registro de cambios.
- [ ] Ningún dato inventado: los ausentes usan `No declarado`.
- [ ] El `.json` es válido y coincide con el `.md`.
- [ ] Los nombres de archivo siguen la sección 4.

## 6. Vocabulario para datos ausentes

| Situación | Valor |
|---|---|
| Un dato no está declarado | `No declarado` |
| Una fuente no existe o no se pudo abrir | `No disponible` |
| Caso que no se puede ajustar por falta de dato | `No verificado: requiere dato declarado` |
| Dato sensible | `[dato omitido]` |

## 7. Restricciones

| Debe | Debería | Podría | No hará |
|---|---|---|---|
| Registrar cada cambio con motivo y origen. Conservar los IDs originales. Verificar la lista de la sección 5 antes de guardar. | Mantener el orden por prioridad. Fusionar duplicados con la regla fija. | Reagrupar casos por flujo cuando el flujo esté declarado. | Crear casos o requisitos nuevos. Modificar el plan de origen. Definir escenarios de automatización. Sobrescribir sin confirmación. |

## 8. Gotchas

- **Fusionar no es borrar.** Un caso fusionado desaparece de la lista activa pero su ID queda registrado con el ID que lo absorbe.
- **Estado frente a acción.** El **estado** del caso describe su destino (`activo`, `fusionado`, `bloqueado`); la **acción** del cambio describe qué se hizo (`mantener`, `fusionar`, `ajustar`, `bloquear`). Son campos distintos: usar uno en el otro rompe el `.json`.
- **Ajustar sin inventar.** Reescribir un resultado esperado solo es válido si el dato ya está declarado en el documento de origen.
- **Bloqueado sigue siendo visible.** Un caso bloqueado por ambigüedad se mantiene en la salida para que el Gate humano lo vea.

## 9. Definición de terminación (QA gate de la etapa)

La skill termina cuando:

- el informe `.md` y el `.json` existen, se leen y el `.json` es válido;
- todo caso de entrada tiene estado y todo cambio tiene acción, motivo y origen;
- no hay casos nuevos ni IDs reasignados;
- los conteos del resumen coinciden con el registro de cambios;
- los nombres de archivo cumplen la sección 4.

Si algún punto falla tras 2 ciclos de corrección, no se guarda nada.

## 10. Recursos

- `assets/refinamiento-template.md`: estructura del informe `.md`.
- `assets/refinamiento-schema.json`: contrato del resumen `.json`.
