# Etapa 01 — Análisis

**Posición en el ciclo:** después de Discovery, antes de Refinamiento.
**Fuente:** `fuente\instruccion-crear-un-framework.txt`; `ejemplos\qa-analisis-requerimientos\SKILL.md`; `01-estandar-comun.md`.
**Definición operativa:** `C:\Framework-Agnostico-QA\skills\qa-analisis-requerimientos\SKILL.md` (con `references\taxonomia.md` y sus `assets\`).

## Entradas

| Entrada | Obligatoria | Si falta o falla |
|---|---|---|
| Documento funcional (input del ciclo) | Sí | La instrucción no lo declara; la skill de ejemplo busca candidatos `.md` en el directorio de trabajo, lista los candidatos y pide la ruta exacta. Si no hay, detiene la ejecución. |
| Fuente de UI (URL, capturas, wireframes) | No | Si no se aporta o no se puede abrir, continúa solo con el documento. |
| `context.md` del proyecto | No | La skill de ejemplo lo busca; si no existe, continúa y registra `No declarado`. |
| Directorio de salida | No | La skill de ejemplo usa `qa-analysis/` y lo crea si no existe. |

## Salidas

- Reporte de **Gaps y Riesgos** (instrucción).
- Según la skill de ejemplo: `analisis_requerimientos_<nombre>_<AAAA-MM-DD>.md` y `analisis_requerimientos_<nombre>_<AAAA-MM-DD>.json`.

## Reglas específicas

- Garantizar **Shift-Left Testing** (instrucción).
- Alcance, clasificación, severidad, riesgo y veredicto: según `references\taxonomia.md` de la skill de ejemplo → **archivo no disponible en el material** (`No declarado`).
- Aplicar `01-estandar-comun.md`: no inventar datos, citar la fuente de cada observación, vocabulario fijo para datos ausentes (`No declarado`, `No disponible`, `[dato omitido]`).
- No sobrescribir un informe ya existente sin confirmación del usuario.

## QA gate (criterio de salida)

- [ ] Informe de Gaps y Riesgos generado en `.md` y `.json`.
- [ ] Lista de verificación de la sección 5 de la skill de ejemplo cumplida.
- [ ] Los conteos del resumen coinciden con las filas de las matrices.
- [ ] Ningún dato inventado; lo ausente usa el vocabulario de la sección 6 de la skill de ejemplo.
- [ ] El `.json` es válido y coincide con el `.md`.
