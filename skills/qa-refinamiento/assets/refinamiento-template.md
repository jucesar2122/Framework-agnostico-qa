# Refinamiento de casos de prueba

- **Origen:** `<plan de pruebas>`
- **Fecha:** `<AAAA-MM-DD>`
- **Referencia de análisis:** `<informe>` | `No disponible`

## 1. Resumen

| Métrica | Valor |
|---|---|
| Casos de entrada | `<n>` |
| Casos activos tras el refinamiento | `<n>` |
| Fusionados | `<n>` |
| Ajustados | `<n>` |
| Bloqueados | `<n>` |
| Sin cambios | `<n>` |

## 2. Casos refinados

| ID | Origen | Flujo | Prioridad | Estado | Resultado esperado | Nota |
|---|---|---|---|---|---|---|
| `CP-001` | | | | `activo` | | |

Estados válidos del caso: `activo`, `fusionado`, `bloqueado`. La **acción** registrada (`mantener`, `fusionar`, `ajustar`, `bloquear`) está en la sección 3: son campos distintos y no se intercambian.

Si no hay: `Sin casos`.

## 3. Registro de cambios

| ID | Acción | Motivo | Origen | IDs afectados |
|---|---|---|---|---|
| `CP-001` | `mantener` | | | |

Acciones válidas: `mantener`, `fusionar`, `ajustar`, `bloquear`.

## 4. Casos bloqueados (dependen de un hallazgo abierto)

| ID | Hallazgo origen | Qué falta |
|---|---|---|
| | `AMB-xxx` / `GAP-xxx` | |

Si no hay: `Sin casos bloqueados`.

## 5. Datos ausentes

| Dato | Valor |
|---|---|
| `<dato>` | `No declarado` |
