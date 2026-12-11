---
name: <igual-al-nombre-de-la-carpeta>
description: <Qué hace, cuándo usarla y qué entrada requiere. Máximo 1024 caracteres. Usa "Usa esta skill cuando..." o tercera persona. Incluye frases que el usuario diría.>
metadata:
  version: "1.0.0"
  stage: <etapa del ciclo: discovery, analisis, planificacion, refinamiento, diseno, implementacion, ejecucion, reporte, retro, mantenimiento>
compatibility: <Qué necesita para funcionar. Si no está declarado: No declarado>
allowed-tools: <No declarado>
---

# <Título de la etapa>

<En una frase: qué produce esta skill y para qué sirve en el ciclo.>

## 1. Alcance

**Dentro del alcance**

- <No declarado>

**Fuera del alcance.** Si el usuario lo pide, indícalo y continúa solo con lo declarado:

- <No declarado>

**Por qué:** <motivo de separar el alcance. No declarado.>

## 2. Entradas

| Entrada | Obligatoria | Si falta o falla |
|---|---|---|
| <No declarado> | | |

- <Reglas sobre entradas opcionales, si las hay: No declarado>

## 3. Flujo de ejecución

1. **Validar entradas.** No inicies si falta la entrada obligatoria.
2. <No declarado>
3. **Verificar.** Recorre la lista de la sección 5. Máximo 2 ciclos de corrección; si tras el segundo sigue fallando algo, no guardes nada e informa qué puntos fallan.
4. **Guardar.** Aplica la sección 4.

## 4. Salida y nomenclatura

<No declarado>

**Si un archivo de salida ya existe:** no sobrescribas nada. Informa al usuario y espera confirmación explícita para guardar con sufijo `_v2`, `_v3` (el menor número libre).
- **Por qué:** cada salida es evidencia de una revisión concreta. Sobrescribirla borra el historial.

**Tras guardar:** comprueba que los archivos existen, se pueden leer y que el `.json`, si aplica, es JSON válido.

## 5. Lista de verificación antes de guardar

- [ ] <No declarado>
- [ ] Ningún dato fue inventado. Lo ausente usa la sección 6.
- [ ] Toda observación cita su fuente (sección del documento, elemento leído o ID existente).
- [ ] No hay credenciales, tokens ni datos personales reales: se sustituyen por `[dato omitido]`.

## 6. Vocabulario para datos ausentes

| Situación | Valor |
|---|---|
| Un dato no está declarado | `No declarado` |
| Una fuente no existe o no se pudo abrir | `No disponible` |
| Un dato sensible | `[dato omitido]` |

## 7. Gotchas

- <No declarado. Cada regla importante debe llevar su motivo.>

## 8. Ejemplos

Casos hipotéticos para calibrar. No los copies en salidas reales.

- <No declarado>

## 9. Restricciones

| Debe | Debería | Podría | No hará |
|---|---|---|---|
| <No declarado> | <No declarado> | <No declarado> | <No declarado> |

Cada regla importante lleva su motivo. La columna «No hará» debe listar todo lo declarado en «Fuera del alcance» de la sección 1.

## 10. Definición de terminación (QA gate de la etapa)

<Extraer el criterio de salida de esta etapa de `C:\Framework-Agnostico-QA\gates\qa-gates.md`, sección 1. Si figura `No declarado`, escríbelo así: no lo inventes.>

La skill termina cuando:

- <condición 1>
- La lista de la sección 5 está completa, sin ningún punto en falso.
- El `.json`, si aplica, es válido y coincide con el `.md`.
- Los nombres de archivo cumplen la sección 4.

Si algún punto falla tras 2 ciclos de corrección, no se guarda nada.

## Recursos

- `references/`: <No declarado>
- `assets/`: plantilla de la salida y, si la salida es JSON, su esquema. <No declarado>

---

## Requisitos al completar esta plantilla (de `01-estandar-comun.md`)

- Carpeta en minúsculas y con guiones; `name` igual al nombre de la carpeta.
- `description` máximo 1024 caracteres.
- Cuerpo de `SKILL.md` con menos de 500 líneas; lo extenso va a `references/`.
- Cada regla importante con su motivo.
- Clasificaciones y veredictos con reglas de precedencia explícitas; nada de «según criterio».
- Términos subjetivos con criterio operativo comprobable.
- Orden de filas e IDs definidos.
- Límite de intentos para cualquier bucle de corrección.
- Referencias solo en `references/`, plantillas y esquemas solo en `assets/`, scripts en `scripts/` sin prompts interactivos.
- La skill es agnóstica: no menciona un proyecto, una herramienta ni una ruta concreta. Si necesita una ruta, la recibe como entrada.
