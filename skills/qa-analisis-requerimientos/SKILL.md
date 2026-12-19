---
name: qa-analisis-requerimientos
description: Analiza un documento de requisitos funcionales en Markdown antes del diseño de pruebas o de la automatización para detectar gaps, ambigüedades y riesgos, y emite un veredicto de calidad con preguntas para el Product Owner. Usar cuando el usuario pida revisar, analizar o validar requerimientos, historias o especificaciones funcionales, hacer un análisis de gaps, evaluar si una especificación está lista para desarrollo o automatización, o aplicar shift-left en QA, aunque no use esos términos. Requiere la ruta de un archivo .md; una fuente de UI y un context.md del proyecto son opcionales, pero si existe context.md se lee antes de analizar. No diseña casos de prueba ni ejecuta pruebas.
metadata:
  version: "1.2.0"
  stage: "analisis"
compatibility: Requiere lectura y escritura de archivos locales. Para contrastar con la UI se necesita una herramienta de navegación en modo lectura; si no existe, la skill continúa solo con el documento.
allowed-tools: Read Write Glob Grep
---

# Análisis de requerimientos (shift-left QA)

Esta skill ejecuta un análisis estático de un documento de requisitos antes de diseñar pruebas o automatizar. Produce un informe en Markdown y un resumen en JSON con un veredicto de calidad.

Las reglas de clasificación, severidad, riesgo y veredicto están en `references/taxonomia.md`. Léelo antes de clasificar cualquier hallazgo.

## 1. Alcance

**Dentro del alcance**
- Analizar el documento en cuanto a completitud, consistencia, claridad y comprobabilidad.
- Contrastar con una fuente de UI, solo si el usuario la aporta y solo en modo lectura.
- Clasificar hallazgos, asignar niveles y emitir el veredicto.
- Generar el informe `.md` y el resumen `.json`.

**Fuera del alcance.** Si el usuario lo pide, indícalo y continúa solo con el análisis:
- Diseñar casos de prueba o escribir código de automatización.
- Ejecutar pruebas.
- Modificar el documento analizado.
- Escribir en campos, enviar formularios, crear cuentas o activar acciones con efecto en la UI.

**Por qué:** separar el análisis del diseño evita que el mismo paso invente requisitos para cubrir huecos. Lo que no está en el documento ni se observó en la UI debe quedar como hallazgo, nunca como supuesto.

## 2. Entradas

| Entrada | Obligatoria | Si falta o falla |
|---|---|---|
| Ruta a un archivo `.md` con los requisitos | Sí | Si el usuario no indicó ruta, busca archivos `.md` en el directorio de trabajo, lista los candidatos y pide la ruta exacta. Si no hay candidatos, o el archivo no existe, está vacío o no es `.md`, detén la ejecución e informa qué se esperaba. |
| Fuente de UI (URL, capturas, wireframes, notas de inspección) | No | Si no se aporta o no se puede abrir, continúa solo con el documento. |
| `context.md` del proyecto | No | Busca `context.md` en `directorio_salida`, en el directorio de trabajo y en la carpeta del documento, en ese orden (`contratos\ciclo.md` §4). Si existe, es obligatorio leerlo antes de analizar. Si no existe, continúa y registra `No declarado` en el informe. |
| Directorio de salida | No | Usa el `directorio_salida` de la configuración. Si no hay configuración, usa `qa-outputs/` en el directorio de trabajo y créalo si no existe. |

- Si el usuario aporta varias fuentes de UI, usa solo la primera e indica que las demás se ignoraron.
- La fecha del análisis es la fecha actual del entorno. Si no está disponible, pídela. No uses fechas del documento.

## 3. Flujo de ejecución

1. **Validar entradas.** Aplica la sección 2. No inicies el análisis si falta la entrada obligatoria.
2. **Leer el contexto del proyecto (si existe).** Lee `context.md` completo. Extrae el negocio, los actores, el vocabulario, los flujos principales y las restricciones del proyecto. Úsalo para entender el dominio y para decidir qué flujos son principales (ver `references/taxonomia.md`, sección 2). Motivo: sin contexto, la misma regla se clasifica como secundaria o principal según quien la lea.
   - El contexto no reemplaza al documento. Lo que el contexto diga no convierte un requisito faltante en cumplido.
   - Si el contexto contradice al documento, registra una ambigüedad que cite ambas fuentes, con formato `context.md, sección X`.
   - Si el contexto contiene credenciales o datos reales, no los copies al informe. Usa `[dato omitido]`.
   - Si no existe, registra `No declarado` en el campo de contexto del informe.
3. **Leer el documento completo.** Identifica título, versión, estado, secciones, requisitos (con su identificador o sección), reglas, validaciones, respuestas esperadas, exclusiones de alcance y glosario. **Por qué (orden Planner):** primero las reglas de negocio, después la página; si la fuente de UI se lee antes, lo que la pantalla no muestra se vuelve el comportamiento esperado y el hueco desaparece del informe.
4. **Observar la UI (opcional, solo lectura).** Abre la fuente y lee contenido, campos, etiquetas y controles.
   - Solo cuenta como observación lo que efectivamente se leyó. Una URL que no se abrió no es una observación.
   - No escribas en campos, no envíes formularios, no crees datos y no hagas clic en acciones con efecto (guardar, enviar, eliminar, comprar).
   - No solicites ni uses credenciales. Si el comportamiento solo es visible tras iniciar sesión o tras una acción prohibida, márcalo como `No verificado: requiere interacción`.
   - Si no hay herramienta de navegación o la fuente es inaccesible, márcalo como `No disponible` y continúa con el documento.
   - **Por qué:** la UI es la referencia del diseño real, y las acciones con efecto pueden alterar datos del entorno.
5. **Contrastar.** Para cada requisito, compara: (a) lo que pide el documento, (b) si el documento es completo y consistente consigo mismo, (c) si es coherente con el contexto del proyecto, y (d) si la UI observada coincide. Registra cada discrepancia con cita textual o sección del documento y, si aplica, lo observado en la UI o en el contexto.
6. **Clasificar.** Asigna tipo, severidad, probabilidad, impacto y nivel con `references/taxonomia.md`.
7. **Determinar el veredicto.** Aplica la regla de precedencia de `references/taxonomia.md`. Solo existen tres dictámenes.
8. **Redactar el informe.** Usa `assets/report-template.md` para el `.md` y `assets/report-schema.json` como contrato del `.json`. Conserva exactamente sus secciones y campos. En "Contexto del proyecto" registra la ruta de `context.md` leído, o `No declarado`.
9. **Verificar.** Recorre la lista de la sección 5. Si algún punto falla, corrige todos los que fallan y vuelve a verificar la lista completa. Máximo 2 ciclos de corrección. Si tras el segundo sigue fallando algo, no guardes nada e informa qué puntos fallan.
10. **Guardar.** Aplica la sección 4.

## 4. Salida y nomenclatura

Se generan dos archivos en el directorio de salida:

- `analisis_requerimientos_<nombre>_<AAAA-MM-DD>.md`
- `analisis_requerimientos_<nombre>_<AAAA-MM-DD>.json`

`<nombre>` es el nombre del archivo analizado sin extensión, sin normalizar.

**Si alguno de los dos ya existe:** no sobrescribas nada. Informa al usuario y espera su confirmación explícita para guardar una versión con sufijo `_v2`, `_v3`, etc. (el menor número libre para ambos archivos). Sin confirmación, no guardes nada.
- **Por qué:** cada informe es evidencia de una revisión concreta. Sobrescribirlo borra el historial.

**Tras guardar:** comprueba que ambos archivos existen, que se pueden leer y que el `.json` es JSON válido. Si uno falla, informa cuál se guardó y cuál no, sin borrar ni modificar nada.

## 5. Lista de verificación antes de guardar

- [ ] Las secciones del informe están presentes y en el orden de la plantilla.
- [ ] Cada matriz tiene su encabezado. Si no tiene hallazgos, muestra una fila con `Sin hallazgos`.
- [ ] Cada gap, riesgo y ambigüedad está en la matriz que le corresponde según `references/taxonomia.md`.
- [ ] Todo hallazgo tiene evidencia: cita o sección del documento, observación de UI leída, cita de `context.md`, o referencia a un ID que existe en las matrices.
- [ ] Si existe `context.md`, el informe registra su ruta y los hallazgos que dependen del negocio citan la sección del contexto.
- [ ] Los conteos del resumen coinciden con las filas de las matrices, y el total es la suma de los tres grupos.
- [ ] Ningún dato fue inventado. Lo ausente usa los valores de la sección 6.
- [ ] El veredicto aplica la regla de precedencia y su síntesis indica que es preliminar.
- [ ] Las preguntas cumplen el criterio de generación de `references/taxonomia.md`, con al menos dos opciones A) y B), o figura `Sin preguntas abiertas`.
- [ ] El `.json` es válido y sus métricas, veredicto e IDs coinciden con el `.md`.
- [ ] Ninguna recomendación ni acción del informe quedó como «Documentar el comportamiento observado»: cada una termina en una acción concreta o en una pregunta A)/B). Las matrices de Riesgos y Ambigüedades solo clasifican: sus filas no son salida decisoria; lo que requiere decisión sale como recomendación o como pregunta que califique en `references/taxonomia.md` §7.
- [ ] `context.md` y el documento se leyeron antes que la fuente de UI, y el orden se refleja en las citas del informe.
- [ ] No hay credenciales, tokens ni datos personales reales. Se sustituyen por `[dato omitido]`.
- [ ] Los nombres de archivo siguen la sección 4.

## 6. Vocabulario para datos ausentes

| Situación | Valor |
|---|---|
| Un dato no figura en el documento | `No declarado` |
| Un campo no coincide con los valores permitidos | `No declarado` |
| La fuente de UI no existe o no se pudo abrir | `No disponible` |
| Gap que no se puede contrastar por falta de fuente | `No verificado: sin fuente de UI` |
| Gap observable solo con una interacción prohibida | `No verificado: requiere interacción` |

## 7. Gotchas

- **Documentar no es decidir.** Si una recomendación o una acción termina en «Documentar el comportamiento observado», falta una decisión: conviértela en una acción concreta (corregir el documento, redactar la regla) o en una pregunta A)/B). Las matrices de Riesgos y Ambigüedades solo clasifican: su conclusión pasa por las recomendaciones o por una pregunta que califique en `references/taxonomia.md` §7. **Por qué:** quien recibe el informe no puede actuar sobre «documentar»; tiene que salir con un veredicto y con preguntas que se puedan responder.
- **Ausente frente a ambiguo.** Un requisito que falta o está incompleto es un gap. Una ambigüedad es un texto que existe pero admite varias lecturas, no se puede comprobar o se contradice con otro texto del documento.
- **Exclusiones.** Lo que el documento declara fuera de alcance no es un gap. Si esa misma cosa aparece descrita o exigida en otra sección, es una ambigüedad que cita ambas secciones.
- **No completes valores.** Si el documento no indica formato, límite o mensaje de error, no lo asumas. Eso es un gap.
- **"Listo para Desarrollo" no significa sin hallazgos.** Solo indica que ningún hallazgo alcanza los umbrales de bloqueo o de aclaración.
- **Los hallazgos bajo umbral se informan.** No cambian el veredicto, pero aparecen en las matrices.
- **Aclaración o bloqueo detienen el ciclo.** Si el veredicto es `Requiere Aclaración del Negocio` o `Bloqueado por Gaps Críticos`, el orquestador no despacha Planificación salvo autorización humana con nombre y fecha (`contratos\ciclo.md` §7). Una ambigüedad de impacto Alto exige pregunta con A) y B).
- **Solo observaciones reales.** No describas lo que la pantalla "debería" mostrar. Describe solo lo que leíste.
- **Datos sensibles.** Si el documento contiene credenciales o datos reales, no los copies. Usa `[dato omitido]`. En recomendaciones usa datos sintéticos.
- **Contexto ausente.** Sin `context.md` no se deduce el negocio del documento. Los flujos principales se deciden solo por lo que el documento declare como principal. Si no lo declara, marca la duda como `No declarado` en lugar de suponerla.

## 8. Ejemplos

Casos hipotéticos para calibrar la clasificación. No los copies en informes reales.

| Caso | Registro |
|---|---|
| El documento dice "la sesión caduca a los 30 minutos" en §2 y "la sesión dura 2 horas" en §6. | Ambigüedad, impacto `Alto`, porque impide una aserción determinista. Sin gap `Alta` ni riesgo `Crítico`, el veredicto es `Requiere Aclaración del Negocio`. |
| El documento dice "Teléfono es obligatorio" y la UI leída muestra el campo sin marca de obligatorio. | Gap confirmado, severidad `Alta`. El veredicto es `Bloqueado por Gaps Críticos`. |
| El documento dice "Teléfono es obligatorio" sin formato, y no hay fuente de UI. | Gap pendiente de verificación, severidad `Media`, con `No verificado: sin fuente de UI` y una pregunta. |
| El documento dice "Teléfono es obligatorio" sin formato, y la UI leída muestra el campo sin contradecirlo. | Gap confirmado (requisito incompleto con UI observable), severidad `Media`, con lo observado en la columna de UI. |

## 9. Restricciones

| Debe | Debería | Podría | No hará |
|---|---|---|---|
| Clasificar solo con `references/taxonomia.md`. Dar evidencia a todo hallazgo (cita, sección, observación de UI leída o ID existente). Aplicar la precedencia del veredicto. Terminar cada recomendación en una acción concreta o una pregunta A)/B). Usar el vocabulario de la sección 6 para lo ausente. Verificar la lista de la sección 5 antes de guardar (máx. 2 ciclos). | Leer `context.md` antes de analizar si existe. Contrastar con la UI solo en modo lectura. Mantener cada hallazgo en la matriz que le corresponde. | Contrastar con una fuente de UI si el usuario la aporta. Usar el contexto para decidir qué flujos son principales. | Diseñar casos de prueba ni escribir código de automatización. Ejecutar pruebas. Modificar el documento analizado. Escribir en campos, enviar formularios, crear cuentas o activar acciones con efecto en la UI. Copiar credenciales ni datos personales reales. |

## 10. Definición de terminación (QA gate de la etapa)

El QA gate de Análisis (`C:\Framework-Agnostico-QA\gates\qa-gates.md`, sección 1) es: **informe de Gaps y Riesgos generado y verificado con la lista de verificación de la skill (sección 5)**.

La skill termina cuando:

- el informe `.md` y el `.json` existen, se pueden leer y el `.json` es JSON válido;
- la lista de la sección 5 está completa, sin ningún punto en falso;
- los conteos del resumen coinciden con las filas de las matrices y el total es la suma de los tres grupos;
- el veredicto aplica la precedencia y su síntesis indica que es preliminar;
- los nombres de archivo cumplen la sección 4.

Si algún punto falla tras 2 ciclos de corrección, no se guarda nada.

## Recursos

- `references/taxonomia.md`: definiciones, severidad, matriz de riesgo, veredicto, orden de filas y criterio de preguntas.
- `assets/report-template.md`: estructura del informe `.md`.
- `assets/report-schema.json`: contrato del resumen `.json`.
