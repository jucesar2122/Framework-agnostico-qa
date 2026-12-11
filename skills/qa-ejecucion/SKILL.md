---
name: qa-ejecucion
description: Ejecuta la suite de automatización implementada en la etapa anterior y registra el resultado real de cada escenario con su evidencia, distinguiendo PASS, FAIL, ERROR y BLOCKED, e incrementando el número de intento en cada repetición. Usar cuando el usuario pida ejecutar la suite, correr las pruebas automatizadas, obtener resultados de la etapa de ejecución o repetir una ejecución. Requiere la ruta de la suite, el comando o ejecutor declarado por el usuario y el entorno; el alcance es opcional. No modifica código, no interpreta el significado de negocio de un fallo ni registra resultados que no provengan de una ejecución real.
metadata:
  version: "1.0.0"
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

**Fuera del alcance.** Si el usuario lo pide, indícalo y continúa solo con la ejecución:
- Modificar pruebas o código para que pasen.
- Decidir si un fallo es aceptable.
- Inventar resultados, duraciones o evidencias.

**Por qué:** separar la ejecución del análisis evita que el mismo paso reescriba la evidencia para cuadrar con lo esperado.

## 2. Entradas

| Entrada | Obligatoria | Si falta o falla |
|---|---|---|
| Ruta de la suite implementada | Sí | Si no se declara o la ruta no existe, detén la ejecución e informa qué se esperaba. **Excepción:** si la Implementación no produjo ninguna prueba (etapa bloqueada por 0 escenarios aprobados, o completada con todos los escenarios en `no implementado`; acreditado por el usuario), puedes registrar la ejecución como `BLOCKED` usando `suite` = `No disponible: sin implementación`, sin lanzar comando. |
| Comando o ejecutor de la suite | Sí | Si no se declara, pídelo. No lo infieras ni lo inventes: un comando equivocado invalida la ejecución. No aplica en la excepción `BLOCKED` de la fila anterior. |
| Entorno (nombre y URL o ruta, si aplica) | Sí | Si no se declara, pídelo. Si el usuario lo deja sin declarar, registra `No declarado` en el campo: no infieras URL ni ruta. Si el entorno declarado no responde, registra `ERROR` de entorno y detén la ejecución. |
| Alcance (todos los escenarios o lista `ESC-nnn`) | No | Si no se declara, se ejecuta todo. |
| Directorio de salida | No | Usa `qa-ejecucion/` en el directorio de trabajo y créalo si no existe. |

- La fecha y las horas son las del entorno. Si no están disponibles, pídelas.
- El número de intento es el contador de ejecuciones previas registradas para el mismo alcance más uno; si no hay registro previo, `1`.

## 3. Flujo de ejecución

1. **Validar entradas.** Aplica la sección 2. No ejecutes sin las tres entradas obligatorias: si falta alguna, termina **BLOQUEADA** (sección 9), salvo la excepción `BLOCKED` de la ruta de suite, que permite registrar el bloqueo sin lanzar comando.
2. **Resolver el alcance.** Lista los escenarios a ejecutar. Si un `ESC-nnn` del alcance no tiene prueba en el mapeo de implementación, regístralo como `BLOCKED` con motivo `No disponible: sin implementación`.
3. **Ejecutar.** Lanza el comando declarado y captura la salida completa en un archivo de evidencia dentro del directorio de salida.
4. **Clasificar cada escenario** con estas definiciones fijas:
   - **PASS:** la prueba terminó y la aserción se cumplió.
   - **FAIL:** la prueba terminó y la aserción no se cumplió.
   - **ERROR:** la prueba no pudo ejecutarse (entorno, dependencia, excepción previa a la aserción).
   - **BLOCKED:** no se ejecutó por precondición faltante (sin implementación, sin datos, sin entorno).
   - **Motivo de las cuatro:** sin estas categorías fijas, el mismo resultado se clasifica distinto según quién lo lea.
5. **Duración y evidencia.** Registra la duración medida por la ejecución. Si no se puede medir, usa `No declarado`. Cada escenario referencia la ruta del log o de la evidencia; sin evidencia no hay resultado.
6. **Reintento.** Si el usuario pide repetir, incrementa `intento` y conserva los intentos anteriores en el registro. **Por qué:** borrar el intento previo oculta la inestabilidad de la prueba.
7. **Redactar el registro.** Usa `assets/ejecucion-template.md` y `assets/ejecucion-schema.json`. Conserva sus secciones y campos.
8. **Verificar.** Recorre la sección 5. Corrige todo lo que falle y vuelve a verificar la lista completa. Máximo 2 ciclos de corrección. Si tras el segundo sigue fallando algo, no guardes nada e informa qué puntos fallan.
9. **Guardar.** Aplica la sección 4.

## 4. Salida y nomenclatura

Se generan dos archivos en el directorio de salida:

- `ejecucion_<nombre>_<AAAA-MM-DD>.md`
- `ejecucion_<nombre>_<AAAA-MM-DD>.json`

`<nombre>` es el nombre declarado de la suite o del alcance, sin normalizar.

**Si alguno de los dos ya existe:** no sobrescribas nada. Informa al usuario y espera confirmación explícita para guardar con sufijo `_v2`, `_v3`. Sin confirmación, no guardes nada.
- **Por qué:** cada ejecución es evidencia de un momento concreto del entorno.

**Tras guardar:** comprueba que ambos archivos existen, que se pueden leer y que el `.json` es JSON válido. Si uno falla, informa cuál se guardó y cuál no, sin borrar ni modificar nada.

## 5. Lista de verificación antes de guardar

- [ ] Las secciones están presentes y en el orden de la plantilla.
- [ ] Todo escenario del alcance tiene resultado y evidencia.
- [ ] Los resultados usan solo `PASS`, `FAIL`, `ERROR` o `BLOCKED`.
- [ ] Ninguna duración fue estimada: las que no se midieron son `No declarado`.
- [ ] Los intentos previos se conservaron.
- [ ] Los conteos del resumen coinciden con los resultados por categoría.
- [ ] Ningún dato inventado: los ausentes usan `No declarado`.
- [ ] El `.json` es válido y coincide con el `.md`.
- [ ] Los nombres de archivo siguen la sección 4.

## 6. Vocabulario para datos ausentes

| Situación | Valor |
|---|---|
| Un dato no está declarado | `No declarado` |
| Sin implementación para el escenario | `No disponible: sin implementación` |
| Duración no medible | `No declarado` |
| Dato sensible | `[dato omitido]` |

## 7. Restricciones

| Debe | Debería | Podría | No hará |
|---|---|---|---|
| Ejecutar solo el comando declarado. Conservar la evidencia de cada resultado. Mantener los intentos previos. Verificar la lista de la sección 5 antes de guardar. | Capturar el log completo de la ejecución. Ordenar resultados por ID de escenario. | Filtrar el reporte por alcance cuando el usuario lo pida. | Modificar pruebas o código. Inventar resultados, duraciones o evidencias. Borrar intentos previos. Sobrescribir sin confirmación. |

## 8. Gotchas

- **FAIL frente a ERROR.** Un fallo de aserción es `FAIL`; un fallo de entorno o dependencia es `ERROR`. Mezclarlos hace que los métricas de calidad mientan.
- **Sin evidencia, sin resultado.** Un escenario sin ruta de log se registra `BLOCKED` con motivo, nunca como `PASS`.
- **Resultado previo no es resultado nuevo.** Los resultados de ejecuciones anteriores no se reutilizan en el registro actual.

## 9. Definición de terminación (QA gate de la etapa)

La skill termina cuando:

- el registro `.md` y el `.json` existen, se leen y el `.json` es válido;
- todo escenario del alcance tiene resultado y evidencia;
- los conteos del resumen coinciden con los resultados por categoría;
- los nombres de archivo cumplen la sección 4.

**Etapa bloqueada:** si falta una entrada obligatoria (sección 2) y no aplica la excepción `BLOCKED`, la skill termina en estado **BLOQUEADA**: no se guarda ningún archivo y se informa qué entrada falta y qué se esperaba. La skill no genera un informe de bloqueo.

Si algún punto falla tras 2 ciclos de corrección, no se guarda nada.

## 10. Recursos

- `assets/ejecucion-template.md`: estructura del registro `.md`.
- `assets/ejecucion-schema.json`: contrato del registro `.json`.
