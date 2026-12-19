---
name: qa-retro
description: Prepara la retrospectiva del ciclo de QA a partir del reporte y la evidencia de ejecución: qué funcionó, qué no, causas respaldadas por evidencia y acciones medibles con responsable y fecha, o No declarado si no se informan. Usar cuando el usuario pida hacer la retrospectiva, el retro, la lección aprendida o el cierre del ciclo de QA. Requiere la ruta del reporte de QA (.md o .json); el registro de ejecución y los comentarios del equipo son opcionales. No modifica el reporte ni asigna responsables que el usuario no haya dado.
metadata:
  version: "1.1.0"
  stage: "retro"
compatibility: Requiere lectura y escritura de archivos locales.
allowed-tools: Read Write Glob Grep
---

# Retrospectiva del ciclo (etapa 08)

Esta skill consolida la evidencia del ciclo en una retrospectiva: puntos que funcionaron, puntos que no, causas con evidencia y acciones de mejora. Produce un `.md` y un `.json`.

## 1. Alcance

**Dentro del alcance**
- Leer el reporte de QA y, si se aporta, el registro de ejecución.
- Registrar qué funcionó y qué no, cada punto con su evidencia.
- Proponer causas solo cuando hay evidencia que las respalde.
- Generar acciones medibles, con responsable y fecha si el usuario los informa.

**Fuera del alcance.** Si el usuario lo pide, indícalo y continúa solo con la retrospectiva:
- Modificar el reporte o los resultados de ejecución.
- Asignar culpables o valorar personas.
- Ejecutar las acciones propuestas (eso es mantenimiento).

**Por qué:** una retrospectiva sin evidencia se convierte en opinión, y una acción sin responsable no se ejecuta.

## 2. Entradas

| Entrada | Obligatoria | Si falta o falla |
|---|---|---|
| Reporte de QA `.md` o `.json` | Sí | Si el usuario no indicó ruta, busca `reporte_qa_*.md` y `reporte_qa_*.json` en `directorio_salida` y en el directorio de trabajo, lista los candidatos y pide la ruta exacta. Si no hay, o el archivo no existe o no contiene métricas, detén la ejecución e informa qué se esperaba. |
| Registro de ejecución `.json` | No | Si se aporta, aporta detalle por escenario. Si no, se usa solo el reporte. |
| Comentarios del equipo (archivo `.md` o `.txt`) | No | Si se aporta, se leen y se citan. Si no, se registra `No declarado`. |
| Responsable y fecha de las acciones | No | Si el usuario no los informa, se registran `No declarado`. No se asignan. |
| Directorio de salida | No | Usa el `directorio_salida` de la configuración. Si no hay configuración, usa `qa-outputs/` en el directorio de trabajo y créalo si no existe. |

- La fecha es la fecha actual del entorno. Si no está disponible, pídela.

## 3. Flujo de ejecución

1. **Validar entradas.** Aplica la sección 2.
2. **Leer el reporte.** Extrae métricas, recomendación, hallazgos abiertos y origen de cada cifra.
3. **Leer el registro de ejecución si existe.** Identifica escenarios con más de un intento, concentración de `FAIL`/`ERROR` y bloqueos. Si no se aporta, `escenarios_reintentados` es `No declarado`: no se estima ni se pone en cero.
4. **Registrar qué funcionó.** Cada punto cita su evidencia (métrica, ID de escenario o hallazgo).
5. **Registrar qué no funcionó.** Igual: sin evidencia, no entra.
6. **Proponer causas.** Solo se registra una causa si hay evidencia que la respalde; si no, la causa queda `No declarado`. **Por qué:** una causa sin evidencia lleva a acciones sobre el síntoma.
7. **Generar acciones.** Cada acción lleva ID `ACC-001`, …, descripción medible (qué cambia y cómo se comprobará), el `evidencia_id` que la origina, responsable y fecha. Si no se informan, responsable o fecha quedan `No declarado`.
8. **Leer comentarios del equipo si existen.** Cítalos como evidencia; no los reformules.
9. **Redactar la retrospectiva.** Usa `assets/retro-template.md` y `assets/retro-schema.json`. Conserva sus secciones y campos.
10. **Verificar.** Recorre la sección 5. Corrige todo lo que falle y vuelve a verificar la lista completa. Máximo 2 ciclos de corrección. Si tras el segundo sigue fallando algo, no guardes nada e informa qué puntos fallan.
11. **Guardar.** Aplica la sección 4.

## 4. Salida y nomenclatura

Se generan dos archivos en el directorio de salida:

- `retrospectiva_<nombre>_<AAAA-MM-DD>.md`
- `retrospectiva_<nombre>_<AAAA-MM-DD>.json`

`<nombre>` es el nombre del reporte de QA sin extensión, **sin el sufijo de fecha `_<AAAA-MM-DD>`** (para que la fecha no se acumule entre etapas) y sin normalizar.

**Si alguno de los dos ya existe:** no sobrescribas nada. Informa al usuario y espera confirmación explícita para guardar con sufijo `_v2`, `_v3`. Sin confirmación, no guardes nada.
- **Por qué:** la retrospectiva es evidencia del cierre de un ciclo concreto.

**Tras guardar:** comprueba que ambos archivos existen, que se pueden leer y que el `.json` es JSON válido. Si uno falla, informa cuál se guardó y cuál no, sin borrar ni modificar nada.

## 5. Lista de verificación antes de guardar

- [ ] Las secciones están presentes y en el orden de la plantilla.
- [ ] Todo punto de «funcionó» y «no funcionó» tiene evidencia citada.
- [ ] Toda causa tiene evidencia o figura `No declarado`.
- [ ] Toda acción tiene `ACC-nnn`, descripción medible y `evidencia_id`.
- [ ] Responsable y fecha están informados o figuran `No declarado`: nunca asignados por la skill.
- [ ] Los conteos del resumen coinciden con las listas.
- [ ] El `.json` es válido y coincide con el `.md`.
- [ ] Los nombres de archivo siguen la sección 4.

## 6. Vocabulario para datos ausentes

| Situación | Valor |
|---|---|
| Un dato no está declarado | `No declarado` |
| Un archivo no existe o no se pudo abrir | `No disponible` |
| Comentarios del equipo no aportados | `No declarado` |
| Dato sensible | `[dato omitido]` |

## 7. Restricciones

| Debe | Debería | Podría | No hará |
|---|---|---|---|
| Citar la evidencia de cada punto. Medir las acciones en su descripción. Usar `No declarado` para lo no informado. Verificar la lista de la sección 5 antes de guardar. | Mantener un orden coherente: primero lo que funcionó, después lo que no, después acciones. | Agrupar acciones por área cuando el usuario lo pida. | Asignar responsables o fechas. Modificar el reporte o los resultados. Valorar personas. Ejecutar acciones. Sobrescribir sin confirmación. |

## 8. Gotchas

- **Síntoma frente a causa.** «Falló mucho» es síntoma; la causa necesita evidencia (entorno, cambio, dato).
- **Acción no medible.** «Mejorar las pruebas» no se puede comprobar; la acción dice qué cambia y cómo se verifica.
- **Responsable ausente.** `No declarado` es un dato faltante, no un incumplimiento de la skill.

## 9. Definición de terminación (QA gate de la etapa)

La skill termina cuando:

- la retrospectiva `.md` y el `.json` existen, se leen y el `.json` es válido;
- todo punto tiene evidencia y toda acción traza a un `evidencia_id`;
- los campos no informados figuran `No declarado`;
- los conteos del resumen coinciden con las listas;
- los nombres de archivo cumplen la sección 4.

**Etapa bloqueada:** si falta una entrada obligatoria (sección 2), la skill termina en estado **BLOQUEADA**: no se guarda ningún archivo y se informa qué entrada falta y qué se esperaba. La skill no genera un informe de bloqueo.

Si algún punto falla tras 2 ciclos de corrección, no se guarda nada.

## 10. Recursos

- `assets/retro-template.md`: estructura de la retrospectiva `.md`.
- `assets/retro-schema.json`: contrato del resumen `.json`.
