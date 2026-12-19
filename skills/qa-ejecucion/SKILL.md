---
name: qa-ejecucion
description: Ejecuta la suite de automatización implementada en la etapa anterior y registra el resultado real de cada escenario con su evidencia, distinguiendo PASS, FAIL, ERROR y BLOCKED, e incrementando el número de intento en cada repetición. Usar cuando el usuario pida ejecutar la suite, correr las pruebas automatizadas, obtener resultados de la etapa de ejecución o repetir una ejecución. Requiere la ruta de la suite y el comando o ejecutor declarado por el usuario; el entorno y el alcance son opcionales. No modifica código, no interpreta el significado de negocio de un fallo ni registra resultados que no provengan de una ejecución real.
metadata:
  version: "1.4.0"
  stage: "ejecucion"
compatibility: Requiere lectura y escritura de archivos locales y posibilidad de ejecutar el comando declarado por el usuario.
allowed-tools: Read Write Glob Grep Bash
---

# Ejecución de la suite (etapa 06)

Esta skill ejecuta la suite de automatización y produce un registro `.md` y un `.json` con el resultado de cada escenario, el intento, la duración y la evidencia.

## 1. Alcance

**Dentro del alcance**
- Ejecutar el comando declarado por el usuario sobre la ruta declarada.
- Clasificar cada escenario como `PASS`, `FAIL`, `ERROR` o `BLOCKED`.
- Registrar duración, marcas de tiempo y ruta de la evidencia (log).
- Acumular intentos cuando se repite la ejecución.
- Registrar qué cambió desde la ejecución anterior y reportar las pruebas que la suite omitió o deshabilitó, con su causa raíz.

**Fuera del alcance.** Si el usuario lo pide, indícalo y continúa solo con la ejecución:
- Modificar, deshabilitar o saltar pruebas o código para que pasen (apagar un test no es arreglarlo).
- Decidir si un fallo es aceptable.
- Inventar resultados, duraciones o evidencias.

**Por qué:** separar la ejecución del análisis evita que el mismo paso reescriba la evidencia para cuadrar con lo esperado.

## 2. Entradas

| Entrada | Obligatoria | Si falta o falla |
|---|---|---|
| Ruta de la suite implementada | Sí | Si no se declara o la ruta no existe, detén la ejecución e informa qué se esperaba. **Excepción:** si la Implementación no produjo ninguna prueba (etapa bloqueada por 0 escenarios aprobados, o completada con todos los escenarios en `no implementado`; acreditado por el usuario), puedes registrar la ejecución como `BLOCKED` usando `suite` = `No disponible: sin implementación`, sin lanzar comando. |
| Comando o ejecutor de la suite | Sí | Si no se declara, pídelo. No lo infieras ni lo inventes: un comando equivocado invalida la ejecución. No aplica en la excepción `BLOCKED` de la fila anterior. |
| Entorno (nombre y URL o ruta, si aplica) | No | Si no se declara, registra `No declarado` en el campo: no infieras URL ni ruta. Si el entorno declarado no responde, registra `ERROR` de entorno y detén la ejecución. |
| Alcance (todos los escenarios o lista `ESC-nnn`) | No | Si no se declara, se ejecuta todo. |
| Navegadores | No | Si se declaran, cada `ESC-nnn` deja una fila por navegador. Si no, `navegadores` = `No declarado` y cada fila lleva `navegador` = `No declarado`. |
| Reintentos del runner | No | Si no se declaran, `0`. Un reintento no convierte un `FAIL` en `PASS` de primer intento. |
| Directorio de salida | No | Usa el `directorio_salida` de la configuración. Si no hay configuración, usa `qa-outputs/` en el directorio de trabajo y créalo si no existe. |

- La fecha y las horas son las del entorno. Si no están disponibles, pídelas.
- El número de intento cuenta solo las ejecuciones del mismo alcance que sí lanzaron el navegador del proyecto. Si no hay ninguna, `1`.
- `timeout_ms` declarado se copia de la configuración. Si falta, queda `No declarado`. El timeout que la herramienta aplicó se anota aparte; no se inventa ni se sube.

## 3. Flujo de ejecución

1. **Validar entradas.** Aplica la sección 2. No ejecutes sin las dos entradas obligatorias (ruta de la suite y comando): si falta alguna, termina **BLOQUEADA** (sección 9), salvo la excepción `BLOCKED` de la ruta de suite, que permite registrar el bloqueo sin lanzar comando. El entorno sin declarar no bloquea: se registra `No declarado`.
2. **Resolver el alcance.** Lista los escenarios a ejecutar. Si hay navegadores declarados, el alcance operativo es cada `ESC-nnn` por cada navegador. `alcance_total` cuenta esas filas. Si un `ESC-nnn` del alcance no tiene prueba en el mapeo de implementación, regístralo como `BLOCKED` con motivo `No disponible: sin implementación`.
3. **Ejecutar.** Lanza el comando declarado y captura la salida completa en un archivo de evidencia dentro del directorio de salida. No subas el timeout para forzar un verde. Anota el timeout que la herramienta aplicó. Si `timeout_ms` está `No declarado`, ese valor aplicado no se copia como si el usuario lo hubiera declarado.
4. **Comparar qué cambió antes de clasificar.** Registra qué cambió desde el intento anterior (código, configuración, datos y entorno); si no cambió nada, decláralo. Si el usuario pide repetir, conserva los intentos anteriores y **respeta el límite de 3 intentos por alcance que sí lanzaron el navegador**. Al llegar a 3, informa que no se repite más y cierra con esos resultados. Un intento que no llega a abrir el ejecutable del navegador del proyecto se guarda con `cuenta_para_cupo` = `false` y no consume el cupo. **Por qué (orden Healer):** mirar primero «si pasó» lleva a parchear el síntoma; el cambio explica la causa antes que el estado final; repetir hasta obtener verde convierte un fallo real en un éxito aparente, y borrar el intento previo oculta la inestabilidad de la prueba.
5. **Clasificar cada escenario** con estas definiciones fijas:
   - **PASS:** la prueba terminó y la aserción se cumplió.
   - **FAIL:** la prueba corrió y la aserción no se cumplió, incluido el timeout de espera de un observable esperado. Un timeout no pasa a `PASS` porque la traza muestre el flujo después del corte. Si el observable se cumplió después del corte, la nota dice `Timeout de presupuesto` y el resultado permanece `FAIL`.
   - **ERROR:** la prueba no pudo ejecutarse: entorno caído, navegador ausente, página de carga o cola llena antes de la aserción, dependencia rota.
   - **BLOCKED:** no se ejecutó por precondición faltante (sin implementación, sin datos, sin entorno) o porque la prueba está deshabilitada o saltada en la suite.
   - **Motivo de las cuatro:** sin estas categorías fijas, el mismo resultado se clasifica distinto según quién lo lea. Detalle: `contratos\ciclo.md` §§9 y 10.
6. **Duración y evidencia.** Registra la duración medida por la ejecución. Si no se puede medir, escribe `No declarado` en el `.md` y `null` en el `.json` (`duracion_seg` no admite texto). Cada escenario referencia la ruta del log o de la evidencia; sin evidencia no hay resultado.
7. **Redactar el registro.** Usa `assets/ejecucion-template.md` y `assets/ejecucion-schema.json`. Conserva sus secciones y campos.
8. **Verificar.** Recorre la sección 5. Corrige todo lo que falle y vuelve a verificar la lista completa. Máximo 2 ciclos de corrección. Si tras el segundo sigue fallando algo, no guardes nada e informa qué puntos fallan.
9. **Guardar.** Aplica la sección 4.

## 4. Salida y nomenclatura

Se generan dos archivos en el directorio de salida:

- `ejecucion_<nombre>_<AAAA-MM-DD>.md`
- `ejecucion_<nombre>_<AAAA-MM-DD>.json`

`<nombre>` es el nombre declarado de la suite o del alcance, sin normalizar.

**Si alguno de los dos ya existe:** no sobrescribas nada. Si el usuario pidió repetir la ejecución, esa petición autoriza guardar con el siguiente sufijo `_v2`, `_v3`. Si no hubo esa petición, informa y espera confirmación. Sin confirmación, no guardes nada.
- **Por qué:** cada ejecución es evidencia de un momento concreto del entorno. El registro anterior se conserva.

**Tras guardar:** comprueba que ambos archivos existen, que se pueden leer y que el `.json` es JSON válido. Si uno falla, informa cuál se guardó y cuál no, sin borrar ni modificar nada.

## 5. Lista de verificación antes de guardar

- [ ] Las secciones están presentes y en el orden de la plantilla.
- [ ] Toda fila del alcance (`ESC-nnn`, y navegador si está declarado) tiene resultado y evidencia.
- [ ] Los resultados usan solo `PASS`, `FAIL`, `ERROR` o `BLOCKED`.
- [ ] `alcance_total` cuenta filas, no escenarios únicos, cuando hay varios navegadores.
- [ ] Ninguna duración fue estimada: las que no se midieron son `No declarado` en el `.md` y `null` en el `.json`.
- [ ] Los intentos previos se conservaron y no se superaron los 3 intentos por alcance que sí lanzaron el navegador.
- [ ] El timeout aplicado por la herramienta quedó anotado, y `timeout_ms` declarado figura `No declarado` si nadie lo declaró.
- [ ] Un timeout de presupuesto, con el observable cumplido después del corte, permanece `FAIL` y la nota lo dice.
- [ ] Los conteos del resumen coinciden con los resultados por categoría.
- [ ] Lo que cambió desde la ejecución anterior está registrado antes de interpretar el resultado: sección 2 del `.md` y campo `cambios` del `.json` (siempre presente).
- [ ] Toda prueba que la suite omitió o deshabilitó quedó en Incidencias con su causa raíz y categoría `BLOCKED`.
- [ ] Ningún dato inventado: los ausentes usan `No declarado`.
- [ ] El `.json` es válido y coincide con el `.md`.
- [ ] Los nombres de archivo siguen la sección 4.

## 6. Vocabulario para datos ausentes

| Situación | Valor |
|---|---|
| Un dato no está declarado | `No declarado` |
| Sin implementación para el escenario | `No disponible: sin implementación` |
| Duración no medible | `No declarado` en el `.md`; `null` en el `.json` |
| Dato sensible | `[dato omitido]` |

## 7. Restricciones

| Debe | Debería | Podría | No hará |
|---|---|---|---|
| Ejecutar solo el comando declarado. Registrar qué cambió antes de clasificar. Conservar la evidencia de cada resultado. Anotar el timeout aplicado. Mantener los intentos previos y respetar el máximo de 3 intentos por alcance que sí lanzaron el navegador. Verificar la lista de la sección 5 antes de guardar. | Capturar el log completo de la ejecución. Ordenar resultados por ID de escenario. | Filtrar el reporte por alcance cuando el usuario lo pida. | Modificar, deshabilitar o saltar pruebas o código. Subir el timeout para forzar un verde. Reclasificar como `PASS` un timeout cuyo observable apareció después del corte. Ignorar pruebas omitidas o deshabilitadas de la suite. Repetir más de 3 veces por alcance o hasta obtener verde. Inventar resultados, duraciones o evidencias. Borrar intentos previos. Sobrescribir un registro existente. |

## 8. Gotchas

- **FAIL frente a ERROR.** Un fallo de aserción o un timeout esperando el observable es `FAIL`. Un entorno caído, un navegador que no lanza o una página de carga o cola antes de la aserción es `ERROR`. Mezclarlos hace que las métricas de calidad mientan.
- **Timeout de presupuesto.** Si la herramienta corta el caso y la traza muestra después el observable, el resultado sigue `FAIL` y la nota dice `Timeout de presupuesto`. Ese corte no autoriza a subir el timeout ni a cambiar el localizador.
- **Sin evidencia, sin resultado.** Un escenario sin ruta de log se registra `BLOCKED` con motivo, nunca como `PASS`.
- **Resultado previo no es resultado nuevo.** Los resultados de ejecuciones anteriores no se reutilizan en el registro actual.
- **Apagar un test no es arreglarlo.** Una prueba deshabilitada o saltada en la suite se clasifica `BLOCKED` con el motivo en `nota`, se reporta como Incidencia con categoría `BLOCKED` y su causa raíz: no se cuenta como PASS, no se omite del registro y no se edita el código para que pase.
- **Primero qué cambió, después si pasó.** Diagnosticar al revés produce parches sobre el síntoma: clasifica el resultado con el diff de código, configuración, datos y entorno a la vista.
- **Una prueba silenciada sin causa raíz es deuda invisible.** Incidencias debe decir por qué no corrió y qué quedó sin cubrir. Un ticket no autoriza a registrar ese escenario como `PASS`.
- **El exit code no convierte un silencio en verde.** Si el diff introduce skip, fixme o fail, el escenario no es `PASS`. Un cambio de localizador o de espera, con la regla de negocio igual, se anota como `selector/sincronización`. Un cambio del valor esperado es un defecto: no se acepta para forzar el verde.

## 9. Definición de terminación (QA gate de la etapa)

La skill termina cuando:

- el registro `.md` y el `.json` existen, se leen y el `.json` es válido;
- todo escenario del alcance tiene resultado y evidencia;
- lo que cambió desde la ejecución anterior está registrado antes de interpretar el resultado (sección 2 del `.md` y campo `cambios` del `.json`, presente en todo registro);
- toda prueba que la suite omitió o deshabilitó está en Incidencias con su causa raíz;
- los conteos del resumen coinciden con los resultados por categoría;
- el timeout aplicado por la herramienta está anotado;
- los nombres de archivo cumplen la sección 4.

**Etapa bloqueada:** si falta una entrada obligatoria (sección 2) y no aplica la excepción `BLOCKED`, la skill termina en estado **BLOQUEADA**: no se guarda ningún archivo y se informa qué entrada falta y qué se esperaba. La skill no genera un informe de bloqueo.

Si algún punto falla tras 2 ciclos de corrección, no se guarda nada.

## 10. Recursos

- `assets/ejecucion-template.md`: estructura del registro `.md`.
- `assets/ejecucion-schema.json`: contrato del registro `.json`.
