# Etapa 02 — Planificación

**Posición en el ciclo:** después de Análisis, antes de Refinamiento.  
**Contrato operativo:** `contratos\ciclo.md` y `skills\qa-planificacion\SKILL.md`.

## Entradas

| Entrada | Obligatoria | Si falta |
|---|---|---|
| Informe de análisis `.md` o `.json` | Sí | Se detiene y se solicita. |
| `context.md` | No | `No declarado` si no existe. |
| Directorio de salida | No | El de la configuración del ciclo. |

## Salidas

- Plan de pruebas y casos `CP-nnn`.
- `plan_pruebas_<nombre>_<AAAA-MM-DD>.md` y `.json`.

## Reglas específicas

- Un gap abierto no se convierte en caso.
- Prioridad fija: Alta, Media, Baja, según la skill.
- Estrategia no declarada: `No declarado`. No se aplica un valor por defecto.
- Umbrales de release (`pass_rate_min`, `flakiness_max`, `defectos_criticos_max`): se copian solo si el usuario o el documento los declaran. Si no, `No declarado`.

## QA gate (criterio de salida)

- [ ] Plan de pruebas generado.
- [ ] Casos de prueba generados con ID `CP-nnn`, origen y resultado esperado observable.
- [ ] Todo requisito en alcance tiene caso o pendiente con motivo.
