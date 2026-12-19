# Etapa 04 — Diseño (con Gate humano)

**Posición en el ciclo:** después de Refinamiento, antes de Implementación.  
**Contrato operativo:** `contratos\ciclo.md` §§2, 5 y 8, y `skills\qa-diseno\SKILL.md`.

## Entradas

| Entrada | Obligatoria | Si falta |
|---|---|---|
| Casos refinados | Sí | Se detiene y se solicita. |
| Decisión humana por escenario | Sí, para aprobar | El escenario queda `pendiente`. |
| Directorio de salida | No | El de la configuración del ciclo. |

## Salidas

- Escenarios `ESC-nnn` con casos `CP-nnn` de origen.
- `escenarios_automatizar_<nombre>_<AAAA-MM-DD>.md` y `.json`

## Reglas específicas

- La skill propone y se detiene. No aprueba por su cuenta.
- Cada valor esperado cita su regla. Si la cita falta, el valor es `No declarado` y el escenario sigue `pendiente`.
- Si no hay flujos declarados, el caso no entra solo a la propuesta (`contratos\ciclo.md` §8).

## Gate humano

- Decide una persona, con nombre y fecha `AAAA-MM-DD`.
- Cada escenario elegible queda `aprobado` o `rechazado`.
- Falta de nombre o fecha: `No declarado` y gate `pendiente`.
- Implementación no arranca con el gate `pendiente`.

## QA gate (criterio de salida)

- [ ] Escenarios a automatizar definidos.
- [ ] Gate humano `completado`, o escenarios declarados `pendiente` y ciclo detenido.
- [ ] Ningún escenario `aprobado` sin decisor y fecha reales.
