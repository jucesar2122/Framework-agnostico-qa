# Etapa 05 — Implementación

**Posición en el ciclo:** después de Diseño y del Gate humano, antes de Ejecución. Contrato: `contratos/ciclo.md`.
**Fuente:** `fuente\instruccion-crear-un-framework.txt` («los escenarios que se van a automatizar en la etapa de implementación»).
**Reglas del taller:** `01-estandar-comun.md`, sección 8 (roles Planner y Generator).
**Definición operativa:** `skills\qa-implementacion\SKILL.md`.

## Entradas

- **Escenarios aprobados** en la etapa de Diseño, con los casos `CP-xxx` de origen.
- **Reglas de negocio** que definen esos escenarios (documento funcional, criterios de aceptación, `context.md` si existe). Se leen **antes** que la suite. Por qué: si se lee el código primero, lo que la suite no cubre se convierte en el comportamiento esperado y el hueco desaparece del mapeo.
- Herramienta de automatización, lenguaje y ruta absoluta de la suite, recibidos como entrada (la skill no elige ni nombra herramientas: Estándar común, sección 7).
- Convenciones observadas en la suite (carpetas, patrones de nombre, formas de aserción) con el archivo que las evidencia; si no se pudieron observar, `No disponible`.

## Salidas

- Código de las pruebas en la ruta de la suite, con identificador estable por escenario.
- Registro `.md` y `.json` del mapeo `ESC-nnn` → `CP-xxx` → archivo → identificador.
- Conteo de trazabilidad: **aprobados N = implementados M + no implementados X**, y cada `no implementado` con motivo.
- Decisiones pendientes como preguntas con opciones A) y B), o `Sin preguntas abiertas`.
- Datos de prueba sintéticos, declarados en la propia prueba. Nunca datos reales.

## Reglas específicas

- **Primero las reglas de negocio, después la suite o la página.** Por qué: el orden de lectura decide qué se toma como comportamiento esperado; al revés, la pantalla manda sobre el negocio.
- **Toda salida termina en una decisión: `implementado` o `no implementado` con motivo.** «Documentar el comportamiento observado» no es una salida válida. Por qué: si la etapa solo documenta, la Ejecución no sabe qué correr ni contra qué criterio.
- **Cuenta lo pedido frente a lo entregado antes de cerrar:** N aprobados, M implementados, X faltantes, con N = M + X. Por qué: sin conteo, la cobertura se afirma y no se comprueba.
- **Ninguna prueba se escribe deshabilitada, saltada (`skip`/`xfail`), sin aserción ni con tolerancia más amplia que la que pide el negocio.** Apagar un test no es arreglarlo. Por qué: en esa condición pasa igual cuando el producto está roto y reporta cobertura que no existe.
- **Un escenario que no se puede automatizar se declara `no implementado` con motivo**, nunca se simula como prueba pasada. Por qué: simularlo produce un falso verde en el mapeo.
- **La sincronización espera una condición observable.** No se usa pausa fija, acción forzada ni reintento no declarado. Si hay más de un navegador declarado y la herramienta intercepta red, el setup base aísla anuncios y rastreadores de terceros. La navegación espera el contenido del documento cuando la herramienta permite elegir esa espera. Por qué: un recurso de terceros puede retrasar un navegador aunque el elemento exista y otro navegador ya haya pasado.

## QA gate (criterio de salida)

Definido en `gates\qa-gates.md`, sección 1 (etapa 05). La etapa termina cuando:

- [ ] Los escenarios aprobados y sus reglas de negocio se leyeron antes que la suite, y eso queda registrado.
- [ ] Todo escenario aprobado tiene prueba escrita o `no implementado` con motivo.
- [ ] El conteo cuadra (N = M + X) y los tres números están en el registro.
- [ ] Ninguna prueba quedó deshabilitada, saltada o sin aserción.
- [ ] No hay pausas fijas, acciones forzadas ni reintentos no declarados.
- [ ] El mapeo referencia `ESC-nnn`, `CP-xxx`, archivo e identificador.
- [ ] No quedan credenciales ni datos reales; los datos de prueba son sintéticos.
- [ ] Toda decisión pendiente figura como pregunta A)/B), o el registro dice `Sin preguntas abiertas`.
