# Etapa 00 — QA-Discover (Discovery)

**Posición en el ciclo:** primera etapa, antes de Análisis.  
**Contrato operativo:** `contratos\ciclo.md` y `skills\qa-discovery\SKILL.md`.  
**Fuente de origen:** la captura nombra el nodo Discovery. El detalle operativo está en la skill.

## Entradas

| Entrada | Obligatoria | Si falta |
|---|---|---|
| Directorio de trabajo (ruta absoluta) | Sí | Se detiene y se solicita. |
| `context.md` | No | Se busca según `contratos\ciclo.md` §4. Si no existe, `No declarado`. |
| Directorio de salida | No | El declarado en la configuración; si no hay, `<directorio_trabajo>\qa-outputs`. |

## Salidas

- `descubrimiento_<nombre>_<AAAA-MM-DD>.md`
- `descubrimiento_<nombre>_<AAAA-MM-DD>.json`

## Reglas específicas

- Solo lectura. No analiza requisitos ni diseña casos.
- Inventaría archivos `.md` y los artefactos de QA que existan en el directorio.
- Cada hallazgo cita la ruta leída.

## QA gate (criterio de salida)

- [ ] Informe `.md` y `.json` generados; el `.json` es válido.
- [ ] Cada elemento tiene ruta como evidencia.
- [ ] Los conteos coinciden con el inventario.
- [ ] Los nombres de archivo cumplen la skill.
