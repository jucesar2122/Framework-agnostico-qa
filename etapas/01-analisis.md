# Etapa 01 — Análisis

**Posición en el ciclo:** después de Discovery, antes de Planificación.  
**Contrato operativo:** `contratos\ciclo.md` y `skills\qa-analisis-requerimientos\SKILL.md`.  
**Fuente:** instrucción del ciclo, skill de análisis y estándar común.

## Entradas

| Entrada | Obligatoria | Si falta o falla |
|---|---|---|
| Documento funcional `.md` | Sí | Se listan candidatos `.md` y se pide la ruta exacta. Si no hay, se detiene. |
| Fuente de UI | No | Continúa solo con el documento. |
| `context.md` | No | Se busca según `contratos\ciclo.md` §4. Si no existe, `No declarado`. |
| Directorio de salida | No | El declarado en la configuración; si no hay, `<directorio_trabajo>\qa-outputs`. |

## Salidas

- `analisis_requerimientos_<nombre>_<AAAA-MM-DD>.md`
- `analisis_requerimientos_<nombre>_<AAAA-MM-DD>.json`

## Reglas específicas

- Shift-Left: gaps, ambigüedades y riesgos con evidencia.
- Clasificación solo con `skills\qa-analisis-requerimientos\references\taxonomia.md`.
- Veredicto: `Bloqueado por Gaps Críticos`, `Requiere Aclaración del Negocio` o `Listo para Desarrollo`.
- Si el veredicto no es `Listo para Desarrollo`, el ciclo se detiene salvo autorización humana con nombre y fecha (`contratos\ciclo.md` §7).
- No se inventan datos. Lo ausente es `No declarado`.

## QA gate (criterio de salida)

- [ ] Informe de Gaps y Riesgos en `.md` y `.json`.
- [ ] Lista de verificación de la skill cumplida.
- [ ] Conteos iguales a las matrices.
- [ ] Preguntas con A) y B), o `Sin preguntas abiertas` solo si ningún hallazgo las exige.
- [ ] Ningún dato inventado.
