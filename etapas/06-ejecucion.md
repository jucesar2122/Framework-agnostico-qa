# Etapa 06 — Ejecución

**Posición en el ciclo:** después de Implementación, antes de Reporte. Contrato: `contratos\ciclo.md` §§9 y 10.
**Fuente:** `fuente\instruccion-crear-un-framework.txt` («seguido de la etapa de ejecución»).
**Reglas del taller:** `01-estandar-comun.md`, sección 8 (rol Healer).
**Definición operativa:** `skills\qa-ejecucion\SKILL.md`.

## Entradas

- Suite implementada en la etapa 05, con su mapeo de escenarios.
- Comando o ejecutor de la suite y entorno (nombre y URL o ruta), declarados por el usuario. Si no se declaran: `No declarado`, no se infieren.
- Alcance (todos los escenarios o lista `ESC-nnn`); si no se declara, se ejecuta todo.
- Ejecuciones previas del mismo alcance, si existen: son la línea de base contra la que se compara qué cambió.

## Salidas

- Registro `.md` y `.json` con el resultado de cada escenario (`PASS`, `FAIL`, `ERROR`, `BLOCKED`), intento, duración y ruta de la evidencia.
- Evidencia completa de la ejecución (log) capturada en el directorio de salida.
- Incidencias de ejecución, incluida **toda prueba que la suite omitió, deshabilitó o saltó**, con su causa raíz.
- Intentos anteriores conservados (nunca se borran).

## Reglas específicas

- **Antes de mirar si pasó, revisa todo lo que cambió:** código, configuración, datos y entorno desde la ejecución anterior. Por qué: mirar primero el estado final lleva a parchear el síntoma y a declarar arreglo lo que fue coincidencia.
- **Apagar un test no es arreglarlo.** La skill no modifica pruebas ni código; si la suite llega con una prueba deshabilitada o saltada, se reporta con causa raíz, no se ignora ni se cuenta como PASS. Por qué: una prueba que no corre sigue ocupando lugar en el reporte sin aportar cobertura.
- **Toda prueba silenciada sale con su causa raíz en Incidencias**, y su conteo queda en el registro. Por qué: sin causa raíz no se puede decidir si se repara, se rediseña o se acepta el riesgo.
- **Los reintentos se limitan y se cuentan; repetir hasta obtener verde no es recuperación.** Por qué: reintentar hasta que pase convierte un fallo real en un éxito aparente y borra la señal de inestabilidad.
- **Distingue el fallo de infraestructura (`ERROR`) del defecto funcional (`FAIL`).** Un timeout esperando el observable de la regla es `FAIL`. Un entorno caído, un navegador que no lanza o una página de carga o cola antes de la aserción es `ERROR`. Por qué: mezclarlos destruye la métrica de defectos.
- **Si hay varios navegadores declarados, cada escenario deja una fila por navegador.** `alcance_total` cuenta esas filas. Por qué: un `PASS` en un navegador no cubre el fallo del otro.
- **Sin evidencia, sin resultado.** Un escenario sin ruta de log se registra `BLOCKED` con motivo, nunca como `PASS`.

## QA gate (criterio de salida)

Definido en `gates\qa-gates.md`, sección 1 (etapa 06). La etapa termina cuando:

- [ ] El registro `.md` y `.json` existen, se leen y el `.json` es JSON válido.
- [ ] Todo escenario del alcance tiene resultado y evidencia.
- [ ] Lo que cambió desde la ejecución anterior queda registrado antes de interpretar el resultado.
- [ ] Toda prueba omitida o deshabilitada de la suite está en Incidencias con su causa raíz.
- [ ] Los conteos del resumen coinciden con los resultados por categoría.
- [ ] Los intentos previos se conservaron y cada reintento tiene motivo.
- [ ] Ningún dato inventado: los ausentes usan `No declarado`.
