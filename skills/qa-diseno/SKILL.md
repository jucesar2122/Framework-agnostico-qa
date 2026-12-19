---
name: qa-diseno
description: Define los escenarios de automatización a partir de los casos refinados, aplicando criterios fijos de selección y sometiendo cada escenario a la decisión humana (human in the loop) antes de darlo por aprobado. Usar cuando el usuario pida decidir qué se automatiza, definir los escenarios de automatización, priorizar la automatización o pasar el gate humano de diseño. Requiere la ruta de los casos refinados (.md o .json); el informe de análisis es opcional. La skill propone: nunca marca un escenario como aprobado sin la decisión explícita del usuario con nombre y fecha.
metadata:
  version: "1.2.0"
  stage: "diseno"
compatibility: Requiere lectura y escritura de archivos locales. No requiere herramienta de navegación.
allowed-tools: Read Write Glob Grep
---

# Diseño de escenarios de automatización (etapa 04 — Gate humano)

Esta skill selecciona, de los casos refinados, los escenarios que se van a automatizar y registra la decisión humana sobre cada uno. Produce un `.md` y un `.json` con los escenarios y su estado de aprobación.

Es la etapa donde se cumple el **human in the loop** exigido por la instrucción del ciclo: el Gate humano entre Refinamiento y Diseño.

## 1. Alcance

**Dentro del alcance**
- Aplicar los criterios fijos de selección a los casos refinados.
- Proponer escenarios con su ID, casos de origen y criterio cumplido.
- Registrar la decisión humana (aprobado / rechazado) con decisor y fecha.
- Motivar cada rechazo.

**Fuera del alcance.** Si el usuario lo pide, indícalo y continúa solo con la propuesta:
- Escribir código de automatización (etapa de Implementación).
- Ejecutar pruebas.
- Aprobar escenarios sin decisión humana explícita.
- Modificar los casos de origen.

**Por qué:** la instrucción exige human in the loop para definir los escenarios. Un escenario aprobado por la herramienta en lugar de por una persona rompe la trazabilidad de la decisión.

## 2. Entradas

| Entrada | Obligatoria | Si falta o falla |
|---|---|---|
| Casos refinados `.md` o `.json` | Sí | Si el usuario no indicó ruta, busca `refinamiento_casos_*.md` y `refinamiento_casos_*.json` en `directorio_salida` y en el directorio de trabajo, lista los candidatos y pide la ruta exacta. Si no hay, o el archivo no existe o no contiene casos, detén la ejecución e informa qué se esperaba. |
| Informe de análisis `.md` o `.json` | No | Si se aporta, se usa para consultar severidad y prioridad. Si no, la prioridad sale de los casos. |
| Decisión humana por escenario | Sí, para aprobar | Mientras no se reciba, el escenario queda en estado `pendiente`. La skill no la sustituye. |
| Directorio de salida | No | Usa el `directorio_salida` de la configuración. Si no hay configuración, usa `qa-outputs/` en el directorio de trabajo y créalo si no existe. |

- La fecha es la fecha actual del entorno. Si no está disponible, pídela.
- La fecha de la decisión es la fecha en que el usuario la da, no la fecha de la skill.

## 3. Flujo de ejecución

1. **Validar entradas.** Aplica la sección 2.
2. **Leer los casos refinados.** Carga ID, origen, prioridad, flujo y estado (`activo`, `fusionado`, `bloqueado`).
3. **Filtrar candidatos.** Solo entran los casos con estado `activo`. Los `bloqueados` se listan aparte como «no elegibles» con su hallazgo origen. **Por qué:** automatizar un caso bloqueado por una ambigüedad convertiría la ambigüedad en supuesto.
4. **Aplicar criterios fijos.** Un caso es elegible si cumple los cuatro:
   - su resultado esperado es observable y determinista;
   - no requiere datos reales ni credenciales;
   - no depende de un hallazgo abierto (`GAP-xxx`, `AMB-xxx`);
   - pertenece a un flujo declarado, o el usuario lo declara explícitamente al responder. Si ni el documento ni `context.md` declaran flujos, el caso no entra solo: queda no elegible hasta esa declaración (`contratos\ciclo.md` §8).
   Cada escenario propuesto registra el criterio cumplido. Los casos que no cumplen se listan con el criterio incumplido.
5. **Proponer los escenarios.** Asigna IDs `ESC-001`, `ESC-002`, … en orden de prioridad y después de ID de caso. Cada escenario cita los IDs `CP-xxx` de origen.
   - **Origen trazable del resultado esperado.** Cada aserción y cada valor esperado cita la regla o el criterio del que sale. Si esa cita no está, el valor se escribe `No declarado`, el escenario permanece en `pendiente` y no pasa a `aprobado`. No se inventa el valor.
   - **Juicio mixto.** Si una parte del resultado se verifica sin interpretación y otra exige juicio humano, se anota ese juicio en el escenario. No se crea un valor nuevo de `estado`. Permanece en `pendiente` hasta la decisión humana. La skill no escribe `aprobado` ni `rechazado` por su cuenta ni parte el caso en un `ESC-nnn` nuevo.
6. **Detenerse para el Gate humano.** Presenta la lista de escenarios propuestos con su justificación y espera la decisión. La skill **no** continúa aprobando por su cuenta.
   - **Motivo:** el human in the loop es una condición de la etapa, no un paso opcional.
7. **Registrar la decisión.** Para cada respuesta del usuario: `estado` = `aprobado` o `rechazado`, `decisor` = nombre informado, `fecha_decision` = fecha de la respuesta. Si el usuario no da nombre o fecha, registra `No declarado` en ese campo y advierte que el gate queda incompleto.
8. **Rechazos motivados.** Todo rechazo lleva motivo. Sin motivo, se registra `No declarado` y se vuelve a preguntar una sola vez.
9. **Redactar la salida.** Usa `assets/diseno-template.md` y `assets/diseno-schema.json`. Conserva sus secciones y campos.
10. **Verificar.** Recorre la sección 5. Corrige todo lo que falle y vuelve a verificar la lista completa. Máximo 2 ciclos de corrección. Si tras el segundo sigue fallando algo, no guardes nada e informa qué puntos fallan.
11. **Guardar.** Aplica la sección 4.

## 4. Salida y nomenclatura

Se generan dos archivos en el directorio de salida:

- `escenarios_automatizar_<nombre>_<AAAA-MM-DD>.md`
- `escenarios_automatizar_<nombre>_<AAAA-MM-DD>.json`

`<nombre>` es el nombre de los casos de origen sin extensión, **sin el sufijo de fecha `_<AAAA-MM-DD>`** (para que la fecha no se acumule entre etapas) y sin normalizar.

**Si alguno de los dos ya existe:** no sobrescribas nada. Informa al usuario y espera confirmación explícita para guardar con sufijo `_v2`, `_v3`. Sin confirmación, no guardes nada.
- **Por qué:** la decisión humana es evidencia; sobrescribirla borra quién aprobó qué y cuándo.

**Tras guardar:** comprueba que ambos archivos existen, que se pueden leer y que el `.json` es JSON válido. Si uno falla, informa cuál se guardó y cuál no, sin borrar ni modificar nada.

## 5. Lista de verificación antes de guardar

- [ ] Las secciones están presentes y en el orden de la plantilla.
- [ ] Todo escenario cita al menos un `CP-xxx` de origen.
- [ ] Todo escenario elegible aparece, aprobado, rechazado o pendiente.
- [ ] Todo escenario `aprobado` o `rechazado` tiene `decisor` y `fecha_decision`; si alguno es `No declarado`, el gate humano queda `pendiente`.
- [ ] Todo rechazo tiene motivo.
- [ ] Los casos bloqueados aparecen como no elegibles con su hallazgo origen.
- [ ] Los conteos del resumen coinciden con la lista de escenarios.
- [ ] Cada valor esperado cita su regla o criterio; si la cita falta, el valor es `No declarado` y el escenario sigue `pendiente`.
- [ ] Un juicio mixto no crea un `estado` nuevo ni un `ESC-nnn` nuevo.
- [ ] Ningún dato inventado: los ausentes usan `No declarado`.
- [ ] El `.json` es válido y coincide con el `.md`.
- [ ] Los nombres de archivo siguen la sección 4.

## 6. Vocabulario para datos ausentes

| Situación | Valor |
|---|---|
| Un dato no está declarado | `No declarado` |
| Decisión aún no recibida | `pendiente` |
| Falta el nombre o la fecha de la decisión | `No declarado` en ese campo |
| Dato sensible | `[dato omitido]` |

## 7. Restricciones

| Debe | Debería | Podría | No hará |
|---|---|---|---|
| Esperar la decisión humana antes de aprobar. Registrar decisor y fecha. Motivar cada rechazo. Verificar la lista de la sección 5 antes de guardar. | Limitar la propuesta a casos `activos`. Mantener la numeración `ESC-nnn` en orden de prioridad. | Agrupar escenarios del mismo flujo en una sola presentación. | Marcar escenarios como aprobados por su cuenta. Escribir código. Modificar los casos de origen. Inventar decisor, fecha o motivo. |

## 8. Gotchas

- **Propuesta frente a aprobación.** `propuesto` es el estado interno de la propuesta (paso 5) y el valor `propuesto` del esquema queda reservado: en la salida, los escenarios elegibles se registran `pendiente` hasta que el usuario decida; `aprobado` solo llega del usuario. En estado `pendiente`, los campos `decisor`, `fecha_decision` y `motivo_rechazo` se registran `No declarado` (nunca vacíos).
- **Criterio incumplido no es rechazo.** Un caso que no cumple los criterios simplemente no entra en la propuesta; se lista con el criterio incumplido.
- **Gate incompleto.** Si falta decisor o fecha, el gate humano no está cumplido, aunque todos los escenarios estén decididos.

## 9. Definición de terminación (QA gate de la etapa)

La skill termina cuando:

- la salida `.md` y `.json` existen, se leen y el `.json` es válido;
- todo escenario elegible tiene decisión `aprobado` o `rechazado` con decisor y fecha, o queda `pendiente` declarado;
- ningún escenario está aprobado sin decisión humana registrada;
- los conteos del resumen coinciden con la lista;
- los nombres de archivo cumplen la sección 4.

Si queda algún `pendiente` o algún `No declarado` en decisor o fecha, el gate humano **no** se da por cumplido.

## 10. Recursos

- `assets/diseno-template.md`: estructura de la salida `.md`.
- `assets/diseno-schema.json`: contrato de la salida `.json`.
