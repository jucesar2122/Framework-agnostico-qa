# Etapa 09 — Mantenimiento

**Posición en el ciclo:** última etapa, después de Retro.  
**Contrato operativo:** `contratos\ciclo.md` §12 y `skills\qa-mantenimiento\SKILL.md`.

## Entradas

| Entrada | Obligatoria | Si falta |
|---|---|---|
| Carpeta con registros de ejecución `.json` | Sí | Se detiene: hace falta historial. |
| Ruta de la suite | Sí | Se detiene y se solicita. |
| Documentos de cambio | No | Ítems de actualización = `No declarado`. |
| Retrospectiva | No | Sin cruce con `ACC-nnn`. |

## Salidas

- `mantenimiento_<nombre>_<AAAA-MM-DD>.md` y `.json`
- Ítems `MNT-nnn`

## Reglas específicas

- La skill propone. No borra ni modifica la suite por su cuenta.
- `flaky` exige 3 o más ejecuciones con `PASS` y `FAIL`, sin cambio declarado.
- Menos de 3 ejecuciones: `No verificado: historial insuficiente`.
- Un cambio de código posterior exige confirmación explícita del usuario.

## QA gate (criterio de salida)

- [ ] Propuesta `.md` y `.json` válidos.
- [ ] Todo ítem tiene evidencia.
- [ ] La regla de inestabilidad se aplicó con su mínimo de 3 ejecuciones.
- [ ] La skill no modificó ni borró la suite.
