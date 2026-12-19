---
name: qa-discovery
description: QA-Discover: inventaría las entradas disponibles del ciclo de QA antes del análisis en un directorio indicado —documentos funcionales, context.md y artefactos de QA existentes— y emite un informe de descubrimiento en Markdown y JSON con rutas verificadas y huecos. Usar cuando el usuario pida iniciar el ciclo de QA, descubrir o inventariar los archivos de entrada, preparar el análisis de un proyecto o preguntar qué documentos hay disponibles antes de analizar. Requiere la ruta absoluta de un directorio; context.md es opcional, pero si existe se lee antes de inventariar. Solo lectura: no modifica archivos ni diseña casos de prueba.
metadata:
  version: "1.1.0"
  stage: "discovery"
compatibility: Requiere lectura y escritura de archivos locales.
allowed-tools: Read Write Glob Grep
---

# QA-Discover (etapa 00 — Discovery)

Esta skill ejecuta el inventario de entradas del ciclo de QA: qué documentos y artefactos existen realmente en el directorio indicado, cuáles faltan y cuáles no se pudieron verificar. Produce un informe `.md` y un resumen `.json`.

Es la primera etapa del pipeline (nodo «Discovery» de la captura de arquitectura). Su salida alimenta la etapa de Análisis.

## 1. Alcance

**Dentro del alcance**
- Inventariar archivos `.md` del directorio y de sus subcarpetas declaradas.
- Detectar `context.md` y leerlo si existe.
- Identificar candidatos a documento funcional según lo que se leyó (título y secciones), sin suponer.
- Inventariar artefactos de QA existentes (planes, casos, resultados) solo si aparecen en el directorio.
- Clasificar cada elemento como `Disponible`, `Faltante`, `No disponible` o `No verificado` y emitir el informe.

**Fuera del alcance.** Si el usuario lo pide, indícalo y continúa solo con el inventario:
- Analizar requisitos, clasificar gaps o emitir veredictos (etapa de Análisis).
- Diseñar o modificar casos de prueba.
- Modificar, mover o borrar cualquier archivo del directorio.
- Ejecutar pruebas.

**Por qué:** separar el inventario del análisis evita que el mismo paso asuma entradas que no existen. Solo cuenta como hallazgo lo que efectivamente se leyó.

## 2. Entradas

| Entrada | Obligatoria | Si falta o falla |
|---|---|---|
| Ruta absoluta de un directorio | Sí | Si el usuario no indicó ruta, pide la ruta exacta. Si la ruta no existe, no es un directorio o no se puede leer, detén la ejecución e informa qué se esperaba. |
| `context.md` | No | Se busca en `directorio_salida`, en el directorio de trabajo y en su carpeta padre, en ese orden (`contratos\ciclo.md` §4). Si existe, es obligatorio leerlo antes de inventariar. Si no, continúa y registra `No declarado`. |
| Directorio de salida | No | Usa el `directorio_salida` de la configuración. Si no hay configuración, usa `qa-outputs/` en el directorio de trabajo y créalo si no existe. |

- La fecha del informe es la fecha actual del entorno. Si no está disponible, pídela. No uses fechas de los archivos.
- Si el usuario aporta varias rutas, usa solo la primera e indica que las demás se ignoraron.

## 3. Flujo de ejecución

1. **Validar entradas.** Aplica la sección 2. No inicies el inventario si falta la entrada obligatoria.
2. **Leer `context.md` si existe.** Extrae negocio, actores, vocabulario y flujos principales. Úsalo solo para clasificar qué documentos son candidatos principales. Motivo: sin contexto, el mismo documento se clasifica como principal o secundario según quien lo lea.
   - Si el contexto contradice un archivo inventariado, registra la discrepancia citando ambos.
   - Si contiene credenciales o datos reales, no los copies: usa `[dato omitido]`.
3. **Inventariar.** Lista cada archivo `.md` con su ruta absoluta, tamaño en líneas leídas y título observado. Solo registra lo leído.
4. **Detectar artefactos de QA.** Si aparecen planes, casos de resultado o carpetas de resultados, regístralos con su ruta. Si no hay, registra `Faltante`.
5. **Clasificar.** Asigna estado a cada elemento: `Disponible`, `Faltante`, `No disponible` (existe pero no se pudo leer) o `No verificado`.
6. **Redactar el informe.** Usa `assets/descubrimiento-template.md` para el `.md` y `assets/descubrimiento-schema.json` como contrato del `.json`. Conserva sus secciones y campos.
7. **Verificar.** Recorre la sección 5. Corrige todos los puntos que fallen y vuelve a verificar la lista completa. Máximo 2 ciclos de corrección. Si tras el segundo sigue fallando algo, no guardes nada e informa qué puntos fallan.
8. **Guardar.** Aplica la sección 4.

## 4. Salida y nomenclatura

Se generan dos archivos en el directorio de salida:

- `descubrimiento_<nombre>_<AAAA-MM-DD>.md`
- `descubrimiento_<nombre>_<AAAA-MM-DD>.json`

`<nombre>` es el nombre del directorio analizado, sin normalizar.

**Si alguno de los dos ya existe:** no sobrescribas nada. Informa al usuario y espera su confirmación explícita para guardar con sufijo `_v2`, `_v3` (el menor número libre para ambos). Sin confirmación, no guardes nada.
- **Por qué:** cada informe es evidencia de una revisión concreta. Sobrescribirlo borra el historial.

**Tras guardar:** comprueba que ambos archivos existen, que se pueden leer y que el `.json` es JSON válido. Si uno falla, informa cuál se guardó y cuál no, sin borrar ni modificar nada.

## 5. Lista de verificación antes de guardar

- [ ] Las secciones del informe están presentes y en el orden de la plantilla.
- [ ] Cada elemento tiene su ruta absoluta como evidencia.
- [ ] Todo archivo inventariado registra su tamaño en líneas leídas o `No declarado`.
- [ ] Los estados usan solo `Disponible`, `Faltante`, `No disponible` o `No verificado`.
- [ ] Los conteos del resumen coinciden con las filas del inventario.
- [ ] Ningún archivo fue inventado: solo aparecen los efectivamente leídos.
- [ ] Si existe `context.md`, el informe registra su ruta; si no, `No declarado`.
- [ ] No hay credenciales, tokens ni datos personales reales: se sustituyen por `[dato omitido]`.
- [ ] El `.json` es válido y sus conteos coinciden con el `.md`.
- [ ] Los nombres de archivo siguen la sección 4.

## 6. Vocabulario para datos ausentes

| Situación | Valor |
|---|---|
| Un dato no figura en el directorio | `No declarado` |
| El archivo existe pero no se pudo leer | `No disponible` |
| No se pudo verificar por falta de permiso o de fuente | `No verificado` |
| Dato sensible encontrado | `[dato omitido]` |

## 7. Restricciones

| Debe | Debería | Podría | No hará |
|---|---|---|---|
| Registrar solo archivos leídos con su ruta. Usar el vocabulario de la sección 6. Verificar la lista de la sección 5 antes de guardar. | Mantener el informe ordenado por ruta. Limitar el inventario al directorio indicado. | Marcar como candidato principal los documentos que el contexto declara principales. | Modificar, mover o borrar archivos. Analizar requisitos ni emitir veredictos. Inventar archivos, tamaños o fechas. Copiar datos sensibles. |

## 8. Gotchas

- **Leído frente a existente.** Un archivo que no se abrió no es una observación: se registra `No disponible`.
- **Inventario frente a análisis.** Esta skill no juzga calidad del documento; eso es la etapa de Análisis.
- **Contexto ausente.** Sin `context.md` no se deduce el negocio: los candidatos principales se marcan `No declarado`.
- **Proyectos sin `.md`.** El inventario cubre solo archivos `.md`; en un directorio de puro código sale vacío y la ausencia queda registrada como hueco (`Faltante`). No se inventariarán otros formatos: ampliarlo cambiaría el alcance declarado de la skill.

## 9. Definición de terminación (QA gate de la etapa)

La skill termina cuando:

- el informe `.md` y el `.json` existen, se leen y el `.json` es válido;
- cada elemento del inventario tiene ruta como evidencia;
- los conteos del resumen coinciden con las filas;
- los nombres de archivo cumplen la sección 4.

Si algún punto falla tras 2 ciclos de corrección, no se guarda nada.

## 10. Recursos

- `assets/descubrimiento-template.md`: estructura del informe `.md`.
- `assets/descubrimiento-schema.json`: contrato del resumen `.json`.
