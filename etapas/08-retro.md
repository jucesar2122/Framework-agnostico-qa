# Etapa 08 — Retrospectiva (Retro)

**Posición en el ciclo:** después de Reporte, antes de Mantenimiento.  
**Contrato operativo:** `contratos\ciclo.md` y `skills\qa-retro\SKILL.md`.

## Entradas

| Entrada | Obligatoria | Si falta |
|---|---|---|
| Reporte de QA | Sí | Etapa BLOQUEADA. |
| Registro de ejecución | No | Se usa solo el reporte. |
| Comentarios del equipo | No | `No declarado`. |
| Responsable y fecha de acciones | No | `No declarado`. La skill no los asigna. |

## Salidas

- `retrospectiva_<nombre>_<AAAA-MM-DD>.md` y `.json`
- Acciones `ACC-nnn`

## Reglas específicas

- Cada punto cita evidencia.
- Una causa sin evidencia queda `No declarado`.
- El dictamen de release del reporte se conserva; la retro no lo cambia a `GO`.

## QA gate (criterio de salida)

- [ ] Retrospectiva `.md` y `.json` válidos.
- [ ] Todo punto tiene evidencia.
- [ ] Toda acción traza a un `evidencia_id`.
- [ ] Responsable y fecha informados o `No declarado`.
