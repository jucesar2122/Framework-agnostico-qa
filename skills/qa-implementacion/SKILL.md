---
name: qa-implementacion
description: Implementa la automatización de los escenarios aprobados en el Gate humano, sin nombrar herramientas: el framework de automatización, el lenguaje y la ruta de la suite se reciben como entrada, y la skill produce el código, el mapeo escenario-archivo y el registro de datos sintéticos. Usar cuando el usuario pida automatizar los escenarios aprobados, crear la suite de automatización, implementar los casos automatizados o escribir las pruebas de la etapa de implementación. Requiere la ruta de los escenarios aprobados (.json), el nombre de la herramienta de automatización y la ruta absoluta de la suite. No ejecuta pruebas ni aprueba escenarios.
metadata:
  version: "1.4.0"
  stage: "implementacion"
compatibility: Requiere lectura y escritura de archivos locales y ejecución del agente en la ruta de la suite.
allowed-tools: Read Write Glob Grep
---

# Implementación de la automatización (etapa 05)

Esta skill convierte los escenarios aprobados en pruebas automatizadas dentro de la suite indicada. Produce el código de las pruebas, un mapeo `.md` y un `.json` que vincula cada escenario con su archivo e identificador.

## 1. Alcance

**Dentro del alcance**
- Recibir como entrada la herramienta de automatización, el lenguaje y la ruta de la suite (agnóstico: la skill no elige ni nombra herramientas).
- Escribir una prueba por escenario aprobado, con identificador estable.
- Definir datos de prueba sintéticos.
- Registrar el mapeo escenario → archivo → identificador.

**Fuera del alcance.** Si el usuario lo pide, indícalo y continúa solo con la implementación:
- Ejecutar la suite (etapa de Ejecución).
- Aprobar o rechazar escenarios (etapa de Diseño).
- Automatizar escenarios no aprobados.
- Usar credenciales o datos personales reales.

**Por qué:** recibir la herramienta como entrada mantiene el framework agnóstico (Estándar común, sección 7): el mismo proceso sirve con cualquier herramienta.

## 2. Entradas

| Entrada | Obligatoria | Si falta o falla |
|---|---|---|
| Escenarios aprobados `.json` | Sí | Si el usuario no indicó ruta, busca `escenarios_automatizar_*.json` en `directorio_salida` y en el directorio de trabajo, lista los candidatos y pide la ruta exacta. Si no hay, o el archivo no existe o no contiene escenarios con `estado: aprobado`, detén la ejecución e informa qué se esperaba. |
| Herramienta de automatización (nombre y versión) | Sí | Si no se declara, pídela. No la infieras de los archivos del proyecto. Si el usuario no la declara tras el aviso, la etapa queda **BLOQUEADA** (sección 9): no se guarda nada. |
| Ruta absoluta de la suite o del proyecto | Sí | Si no se declara o la ruta no existe, detén la ejecución e informa qué se esperaba. |
| Lenguaje y convenciones | No | Si no se declara, se deduce solo de los archivos existentes en la ruta de la suite; si no hay, `No declarado` y se pregunta una sola vez. |
| Datos de prueba | No | Si no se aportan, se generan sintéticos. Nunca se usan datos reales. |
| Directorio de salida del registro | No | Usa el `directorio_salida` de la configuración. Si no hay configuración, usa `qa-outputs/` en el directorio de trabajo y créalo si no existe. |

- La fecha es la fecha actual del entorno. Si no está disponible, pídela.

## 3. Flujo de ejecución

1. **Validar entradas.** Aplica la sección 2. No inicies sin las tres entradas obligatorias.
2. **Leer los escenarios aprobados, antes que la suite.** Descarta los estados `pendiente`, `propuesto` y `rechazado`. Si no queda ninguno aprobado, informa y detente. **Por qué (orden Planner):** primero las reglas de negocio, después el código; si se lee la suite antes, lo que ella no cubre se vuelve el comportamiento esperado y el hueco desaparece del mapeo.
3. **Inventariar la suite.** Lee la ruta indicada y registra la estructura existente para seguir sus convenciones (carpetas, patrones de nombre, formas de aserción). Deja constancia de cada convención observada en la sección «Convenciones observadas en la suite» / el campo `convenciones` de la salida, con el archivo que la evidencia; si no se pudo observar ninguna, registra `No disponible`. **Por qué:** pruebas que no siguen la convención del repo no se mantienen.
4. **Implementar un escenario = una prueba.** Para cada escenario `ESC-nnn`:
   - identificador estable y único que incluya el ID del escenario;
   - precondiciones y pasos del caso de origen `CP-xxx`;
   - resultado esperado observable, tal como lo define el escenario;
   - datos sintéticos, declarados en la propia prueba;
   - independiente: no depende del resultado de otra prueba;
   - sincronización por condición observable: sin pausa fija, sin acción forzada y sin reintento no declarado;
   - si el proyecto declara más de un navegador y la herramienta permite interceptar red, el fixture o setup base aborta peticiones de anuncios y rastreadores de terceros;
   - la navegación espera el contenido del documento observable, no la carga completa ni la red inactiva, cuando la herramienta permite elegir esa espera.
   - **Por qué:** un anuncio o rastreador de terceros puede retrasar la estabilidad en un navegador aunque el elemento exista y otro navegador ya haya pasado. Una pausa fija, un `force` o un reintento ocultan ese retraso y no lo corrigen.
5. **Datos y secretos.** Si aparece una credencial, token o dato personal en cualquier archivo, sustitúyelo por `[dato omitido]` y regístralo como hallazgo. **Por qué:** una suite con secretos reales no se puede compartir ni certificar.
6. **Registrar el mapeo.** Cada escenario aprobado queda con: ID, sus `CP-xxx` de origen, archivo, identificador de la prueba, herramienta declarada y estado (`implementado`, o `no implementado` con motivo).
   - **Registro de causa, sin alterar el conteo.** Cada cambio se anota como `selector/sincronización` si es de localizador o de espera y la regla de negocio queda igual, o como `regla de negocio` si el valor esperado deja de ser el de la regla declarada. Ese rótulo no entra en el conteo. La ecuación sigue siendo aprobados = implementados + no implementados.
   - **Revisión de vecinos.** Para cada cambio, se miran los casos de la misma regla. Si un vecino queda roto o silenciado, se anota en el registro. Esa nota no suma un entero nuevo y no convierte un `skip` en `implementado`. Un ticket no autoriza a dar el escenario por implementado.
7. **Redactar el registro.** Usa `assets/implementacion-template.md` y `assets/implementacion-schema.json`. Conserva sus secciones y campos.
8. **Verificar.** Recorre la sección 5. Corrige todo lo que falle y vuelve a verificar la lista completa. Máximo 2 ciclos de corrección. Si tras el segundo sigue fallando algo, no guardes nada e informa qué puntos fallan.
9. **Guardar.** Aplica la sección 4.

## 4. Salida y nomenclatura

La salida incluye el código escrito en la ruta de la suite y dos archivos de registro en el directorio de salida:

- `implementacion_<nombre>_<AAAA-MM-DD>.md`
- `implementacion_<nombre>_<AAAA-MM-DD>.json`

`<nombre>` es el nombre del archivo de escenarios aprobados sin extensión, **sin el sufijo de fecha `_<AAAA-MM-DD>`** (para que la fecha no se acumule entre etapas) y sin normalizar.

**Si alguno de los dos archivos de registro ya existe:** no sobrescribas nada. Informa al usuario y espera confirmación explícita para guardar con sufijo `_v2`, `_v3`. Sin confirmación, no guardes nada.
- **Por qué:** el mapeo es evidencia de qué versión de la suite corresponde a qué escenarios.

**Tras guardar:** comprueba que ambos archivos existen, que se pueden leer y que el `.json` es JSON válido. Si uno falla, informa cuál se guardó y cuál no, sin borrar ni modificar nada.

## 5. Lista de verificación antes de guardar

- [ ] Las secciones están presentes y en el orden de la plantilla.
- [ ] Todo escenario aprobado tiene entrada en el mapeo.
- [ ] Todo escenario aprobado tiene prueba escrita o un motivo de `no implementado`.
- [ ] Cada prueba tiene identificador estable y referencia al `ESC-nnn` y a sus `CP-xxx` de origen.
- [ ] Todo escenario con estado `no implementado` tiene motivo en el mapeo y aparece en la sección 3.
- [ ] Las convenciones observadas quedaron registradas con su evidencia, o `No disponible`.
- [ ] No hay credenciales, tokens ni datos personales reales: se sustituyeron por `[dato omitido]`.
- [ ] Los datos de prueba son sintéticos.
- [ ] La herramienta declarada en el mapeo es la recibida como entrada.
- [ ] Los conteos del resumen coinciden con el mapeo.
- [ ] El conteo cuadra: escenarios aprobados = implementados + no implementados, y los tres números están en el registro.
- [ ] Cada cambio anota `selector/sincronización` o `regla de negocio`. Ese rótulo no entra en el conteo.
- [ ] Un vecino roto o silenciado queda anotado y no se cuenta como `implementado`.
- [ ] Ninguna prueba quedó deshabilitada, saltada (`skip`/`xfail`) ni sin aserción.
- [ ] No hay pausas fijas, acciones forzadas ni reintentos no declarados.
- [ ] Si hay más de un navegador declarado y la herramienta intercepta red, el setup base aísla anuncios y rastreadores de terceros.
- [ ] Ningún escenario quedó solo documentado: todos terminan en `implementado` o `no implementado` con motivo.
- [ ] El `.json` es válido y coincide con el `.md`.
- [ ] Los nombres de archivo siguen la sección 4.

## 6. Vocabulario para datos ausentes

| Situación | Valor |
|---|---|
| Un dato no está declarado | `No declarado` |
| Convención no encontrada en la suite | `No disponible` |
| Escenario sin implementar | `no implementado` + motivo |
| Dato sensible | `[dato omitido]` |

## 7. Restricciones

| Debe | Debería | Podría | No hará |
|---|---|---|---|
| Recibir la herramienta como entrada. Usar solo datos sintéticos. Toda prueba referencia `ESC-nnn` y `CP-xxx`. Contar aprobados = implementados + no implementados antes de guardar. Verificar la lista de la sección 5 antes de guardar. Sincronizar por condición observable. | Seguir las convenciones existentes de la suite. Mantener las pruebas independientes. Aislar anuncios y rastreadores de terceros cuando hay más de un navegador y la herramienta intercepta red. | Reutilizar utilidades comunes ya existentes en la suite. | Nombrar o elegir una herramienta de automatización. Implementar escenarios no aprobados. Dejar pruebas deshabilitadas, saltadas o sin aserción. Usar credenciales o datos reales. Ejecutar la suite. Sobrescribir sin confirmación. Usar pausa fija, acción forzada o reintento no declarado. Subir el timeout para forzar un verde. |

## 8. Gotchas

- **Aprobado antes que implementado.** Solo se implementa `estado: aprobado`; el resto se ignora y se informa.
- **Identificador estable.** Si el identificador cambia entre ejecuciones, la trazabilidad del mapeo se rompe.
- **No implementado no es fallo.** Un escenario sin implementar se declara con motivo; no se simula como prueba pasada.
- **Apagar un test no es arreglarlo.** Una prueba deshabilitada, saltada o sin aserción no verifica nada y aun así reporta cobertura. Lo que no se puede automatizar va como `no implementado` con motivo.
- **Documentar no es decidir.** Si el mapeo o una recomendación terminan en «Documentar el comportamiento observado», falta una decisión: `implementado`, `no implementado` con motivo, o una pregunta A)/B).
- **Cuenta antes de cerrar.** Aprobados = implementados + no implementados; sin esos tres números, la cobertura es una afirmación sin evidencia.
- **Timeout en un solo navegador.** Si otro navegador pasa y el localizador resolvió, el fallo no se trata como selector roto. Aislar anuncios y rastreadores de terceros es la acción de sincronización. Subir el timeout, pausar o forzar el click no lo es.

## 9. Definición de terminación (QA gate de la etapa)

La skill termina cuando:

- el registro `.md` y el `.json` existen, se leen y el `.json` es válido;
- todo escenario aprobado tiene prueba escrita o motivo de no implementación;
- el mapeo referencia `ESC-nnn`, `CP-xxx`, archivo e identificador;
- el conteo de escenarios aprobados cuadra (implementados + no implementados = aprobados);
- ninguna prueba quedó deshabilitada, saltada ni sin aserción;
- no hay pausas fijas, acciones forzadas ni reintentos no declarados;
- no queda ningún secreto o dato real en la salida;
- los nombres de archivo cumplen la sección 4.

**Etapa bloqueada:** si falta una entrada obligatoria (sección 2), la skill termina en estado **BLOQUEADA**: no se guarda ningún archivo y se informa qué entrada falta y qué se esperaba. La skill no genera un informe de bloqueo.

Si algún punto falla tras 2 ciclos de corrección, no se guarda nada.

## 10. Recursos

- `assets/implementacion-template.md`: estructura del registro `.md`.
- `assets/implementacion-schema.json`: contrato del registro `.json`.
