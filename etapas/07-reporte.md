# Etapa 07 — Reporte

**Posición en el ciclo:** después de Ejecución, antes de Retro.  
**Contrato operativo:** `contratos\ciclo.md` §11 y `skills\qa-reporte\SKILL.md`.

## Entradas

| Entrada | Obligatoria | Si falta |
|---|---|---|
| Registro de ejecución `.json` | Sí | Etapa BLOQUEADA. |
| Plan, mapeo y análisis | No | Cobertura o hallazgos = `No declarado`. |
| Umbrales de release | No | Dictamen de release = `No declarado`. |

## Salidas

- `reporte_qa_<nombre>_<AAAA-MM-DD>.md` y `.json`
- Recomendación técnica y dictamen de release, por separado.

## Reglas específicas

- Las métricas salen del registro de ejecución.
- `pass + fail + error + blocked = alcance_total`.
- Un conflicto de oráculos no elige fuente.
- `Apto para continuar` no equivale a `GO`.
- Sin umbral declarado, el dictamen de release es `No declarado`.

## QA gate (criterio de salida)

- [ ] Reporte `.md` y `.json` con métricas trazadas al registro.
- [ ] Recomendación según la precedencia de la skill.
- [ ] Dictamen de release según `contratos\ciclo.md` §11.
- [ ] Lo no proporcionado figura `No declarado`.
