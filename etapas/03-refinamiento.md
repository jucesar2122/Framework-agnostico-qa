# Etapa 03 — Refinamiento

**Posición en el ciclo:** después de Planificación, antes de Diseño.  
**Contrato operativo:** `contratos\ciclo.md` y `skills\qa-refinamiento\SKILL.md`.

## Entradas

| Entrada | Obligatoria | Si falta |
|---|---|---|
| Plan de pruebas con casos `CP-nnn` | Sí | Se detiene y se solicita. |
| Informe de análisis | No | El origen es el propio plan. |
| Directorio de salida | No | El de la configuración del ciclo. |

## Salidas

- `refinamiento_casos_<nombre>_<AAAA-MM-DD>.md` y `.json`
- Casos con estado `activo`, `fusionado` o `bloqueado`

## Reglas específicas

- No se crean casos nuevos ni se reasignan IDs.
- Cada cambio lleva acción, motivo y origen.
- Un resultado no observable se ajusta solo si el dato ya está declarado; si no, el caso queda `bloqueado`.

## QA gate (criterio de salida)

- [ ] Todo caso de entrada tiene estado.
- [ ] Todo cambio tiene acción, motivo y origen.
- [ ] No hay IDs nuevos ni reasignados.
- [ ] Los conteos coinciden con el registro de cambios.
