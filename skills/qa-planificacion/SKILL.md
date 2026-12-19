---
name: qa-planificacion
description: Genera el plan de pruebas y los casos de prueba a partir del informe de análisis de gaps y riesgos de la etapa anterior, con trazabilidad desde cada caso hasta el requisito o hallazgo de origen. Usar cuando el usuario pida planificar pruebas, crear el plan de pruebas, derivar casos de prueba del análisis o preparar la etapa de planificación del ciclo de QA. Requiere la ruta del informe de análisis (.md o .json); context.md es opcional, pero si existe se lee antes de planificar. No diseña escenarios de automatización, no ejecuta pruebas ni modifica el informe de análisis.
metadata:
  version: "1.1.0"
  stage: "planificacion"
compatibility: Requiere lectura y escritura de archivos locales.
allowed-tools: Read Write Glob Grep
---

# Planificación de pruebas (etapa 02)

Esta skill convierte el informe de la etapa de Análisis en un plan de pruebas con casos de prueba trazables. Produce un plan `.md` y un resumen `.json` con los casos.

## 1. Alcance

**Dentro del alcance**
- Leer el informe de análisis (gaps, riesgos, ambigüedades y veredicto).
- Definir alcance, estrategia y priorización de las pruebas.
- Generar casos de prueba con ID, precondiciones, pasos y resultado esperado.
- Registrar como pendientes los gaps abiertos, sin convertirlos en casos.

**Fuera del alcance.** Si el usuario lo pide, indícalo y continúa solo con la planificación:
- Diseñar los escenarios que se automatizan (etapa de Diseño).
- Escribir código de automatización o ejecutar pruebas.
- Modificar el informe de análisis.

**Por qué:** la trazabilidad desde el caso hasta el hallazgo evita casos sin requisito y requisitos sin caso. Lo que sigue en gap no se convierte en caso: eso inventaría un requisito.

## 2. Entradas

| Entrada | Obligatoria | Si falta o falla |
|---|---|---|
| Informe de análisis `.md` o `.json` | Sí | Si el usuario no indicó ruta, busca `analisis_requerimientos_*.md` y `analisis_requerimientos_*.json` en `directorio_salida` y en el directorio de trabajo, lista los candidatos y pide la ruta exacta. Si no hay, o el archivo no existe o no es un informe de análisis, detén la ejecución e informa qué se esperaba. |
| `context.md` | No | Se busca en `directorio_salida`, en el directorio de trabajo y en la carpeta del informe, en ese orden. Si existe, léelo antes de planificar. Si no, continúa y registra `No declarado`. |
| Directorio de salida | No | Usa el `directorio_salida` de la configuración. Si no hay configuración, usa `qa-outputs/` en el directorio de trabajo y créalo si no existe. |
| Umbrales de release | No | Copia `pass_rate_min`, `flakiness_max` y `defectos_criticos_max` solo si el documento, el usuario o la configuración los declaran. Si no, `No declarado`. |

- La fecha es la fecha actual del entorno. Si no está disponible, pídela.
- Si el informe trae un veredicto `Bloqueado por Gaps Críticos`, el plan se emite igual, marcando los bloqueos en la sección de pendientes. **Por qué:** el plan documenta el estado real; ocultar el bloqueo no lo resuelve.

## 3. Flujo de ejecución

1. **Validar entradas.** Aplica la sección 2.
2. **Leer `context.md` si existe.** Extrae flujos principales y secundarios declarados. Si no los declara, registra `No declarado` y no los supongas.
3. **Leer el informe de análisis completo.** Extrae gaps (con severidad y estado), riesgos (con nivel), ambigüedades, preguntas y veredicto.
4. **Definir el alcance.** Incluye los requisitos y flujos declarados en el documento y en el contexto. Excluye lo declarado fuera de alcance. Registra los excluidos con su motivo.
5. **Priorizar con regla fija.**
   - **Alta:** el caso cubre un flujo principal declarado o deriva de un hallazgo de severidad Alta o riesgo Crítico.
   - **Media:** cubre un flujo secundario declarado o deriva de un hallazgo de severidad Media.
   - **Baja:** cualquier otro caso documentado.
   - Si el documento no declara flujos, la columna de flujo es `No declarado` y la prioridad se decide solo por el hallazgo; sin hallazgo, `Media`.
   - **Motivo:** una prioridad «a criterio» no se puede revisar dos veces con el mismo resultado.
6. **Generar los casos.** Para cada requisito o hallazgo en alcance, crea casos con ID `CP-001`, `CP-002`, … en orden de prioridad y después de aparición en el análisis:
   - precondiciones observables;
   - pasos numerados;
   - resultado esperado determinista y observable;
   - datos de prueba sintéticos, nunca reales.
7. **Registrar los pendientes.** Un hallazgo entra en pendientes **solo si impide escribir el caso**: sin requisito declarado (`GAP-xxx`), con ambigüedad abierta (`AMB-xxx`) o sin criterio de aceptación observable (`RSK-xxx`). Cada entrada lleva su ID y el motivo. Si el hallazgo no bloquea el caso, no entra en pendientes: se cita como origen del caso.
   - **Motivo:** los pendientes miden lo que impide escribir un caso; listar aquí todos los hallazgos duplicaría el informe de análisis.
8. **Redactar el plan.** Usa `assets/plan-template.md` y `assets/plan-schema.json`. Conserva sus secciones y campos.
9. **Verificar.** Recorre la sección 5. Corrige todo lo que falle y vuelve a verificar la lista completa. Máximo 2 ciclos de corrección. Si tras el segundo sigue fallando algo, no guardes nada e informa qué puntos fallan.
10. **Guardar.** Aplica la sección 4.

## 4. Salida y nomenclatura

Se generan dos archivos en el directorio de salida:

- `plan_pruebas_<nombre>_<AAAA-MM-DD>.md`
- `plan_pruebas_<nombre>_<AAAA-MM-DD>.json`

`<nombre>` es el nombre del informe de análisis sin extensión, **sin el sufijo de fecha `_<AAAA-MM-DD>`** (para que la fecha no se acumule entre etapas) y sin normalizar.

**Si alguno de los dos ya existe:** no sobrescribas nada. Informa al usuario y espera confirmación explícita para guardar con sufijo `_v2`, `_v3` (el menor número libre para ambos). Sin confirmación, no guardes nada.
- **Por qué:** el plan es evidencia de una planificación concreta; sobrescribirlo borra el historial.

**Tras guardar:** comprueba que ambos archivos existen, que se pueden leer y que el `.json` es JSON válido. Si uno falla, informa cuál se guardó y cuál no, sin borrar ni modificar nada.

## 5. Lista de verificación antes de guardar

- [ ] Las secciones del plan están presentes y en el orden de la plantilla.
- [ ] Todo caso tiene ID `CP-nnn`, precondiciones, pasos y resultado esperado observable.
- [ ] Todo caso cita su origen (ID de requisito, `GAP-xxx`, `RSK-xxx` o sección).
- [ ] Ningún hallazgo bloqueante se convirtió en caso: está en pendientes con su ID y motivo.
- [ ] La sección de estrategia registra el enfoque declarado o `No declarado`: no se aplicó ningún valor por defecto.
- [ ] Los pendientes son solo hallazgos que impiden escribir el caso; el resto se cita como origen.
- [ ] La prioridad sigue la regla de la sección 3.5.
- [ ] Los conteos del resumen coinciden con los casos y pendientes del plan.
- [ ] Ningún dato inventado: los ausentes usan `No declarado`.
- [ ] Los datos de prueba son sintéticos; no hay credenciales ni datos personales reales.
- [ ] El `.json` es válido y coincide con el `.md`.
- [ ] Los nombres de archivo siguen la sección 4.

## 6. Vocabulario para datos ausentes

| Situación | Valor |
|---|---|
| Un dato no está declarado | `No declarado` |
| Una fuente no existe o no se pudo abrir | `No disponible` |
| Un hallazgo sin fuente de UI | `No verificado: sin fuente de UI` |
| Dato sensible | `[dato omitido]` |

## 7. Restricciones

| Debe | Debería | Podría | No hará |
|---|---|---|---|
| Trazar cada caso a su origen. Aplicar la regla de prioridad fija. Verificar la lista de la sección 5 antes de guardar. | Mantener los casos en orden de prioridad. Agrupar casos del mismo flujo. | Reutilizar precondiciones comunes entre casos del mismo flujo. | Inventar requisitos ni casos para gaps abiertos. Modificar el informe de análisis. Ejecutar pruebas. Usar datos reales. Sobrescribir sin confirmación. |

## 8. Gotchas

- **Gap frente a requisito.** Un gap genera pendiente, no caso: el caso describiría un requisito que el documento no declara.
- **Resultado esperado vago.** «Funciona correctamente» no es determinista; el resultado debe decir qué se observa.
- **Veredicto bloqueado.** Un plan con veredicto `Bloqueado por Gaps Críticos` es válido, pero los bloqueos deben aparecer en pendientes.

## 9. Definición de terminación (QA gate de la etapa)

La skill termina cuando:

- el plan `.md` y el `.json` existen, se leen y el `.json` es válido;
- todo requisito en alcance tiene al menos un caso o una entrada de pendiente con motivo;
- todo caso traza a un origen y su prioridad sigue la regla fija;
- los conteos del resumen coinciden con el contenido;
- los nombres de archivo cumplen la sección 4.

Si algún punto falla tras 2 ciclos de corrección, no se guarda nada.

## 10. Recursos

- `assets/plan-template.md`: estructura del plan `.md`.
- `assets/plan-schema.json`: contrato del resumen `.json`.
