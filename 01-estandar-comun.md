# Estándar común para toda skill

Aplica a todas las etapas. Cada requisito tiene un motivo, para que lo entiendas y no solo lo cumplas.

## 1\. Estructura

| Requisito | Motivo |
| :---- | :---- |
| Carpeta con el nombre de la skill, en minúsculas y con guiones. | Sin esto el agente no la asocia con su nombre. |
| `name` del frontmatter igual al nombre de la carpeta. | Un nombre distinto rompe la activación y el catálogo. (Error real detectado en `qa-skills-analysis`.) |
| Archivo `SKILL.md` en la raíz de la carpeta. | Es el punto de entrada que lee el agente. |
| Referencias solo en `references/` y plantillas o esquemas solo en `assets/`, a un nivel. | Carga progresiva: el agente lee lo necesario, no todo. |
| Scripts en `scripts/`, sin prompts interactivos. | Un script que pide datos por consola bloquea a un agente. |

## 2\. Frontmatter

| Campo | Regla |
| :---- | :---- |
| `name` | Igual a la carpeta. |
| `description` | Máximo 1024 caracteres. Dice qué hace, cuándo usarla y qué entrada requiere. Usa "Usa esta skill cuando..." o tercera persona. Incluye frases que el usuario diría. |
| `metadata.version` | Versión semántica. Sube cuando cambian reglas o contrato de salida. |

**Motivo de la description:** el agente decide si activar la skill solo con ese texto. Una descripción vaga hace que no se active, o que se active cuando no debe.

## 3\. Cuerpo de SKILL.md

- Menos de 500 líneas. Si crece, mueve lo extenso a `references/`.  
- Cada regla importante incluye su motivo en una frase.  
- Define alcance: qué sí hace y qué no hace.  
- Define entradas, con qué hacer si faltan o son inválidas.  
- Define la salida con un contrato verificable: plantilla en `assets/` y, si es JSON, un esquema.  
- Define un límite de intentos para cualquier bucle de corrección.  
- Define qué pasa cuando un archivo ya existe: no sobrescribir sin confirmación.

## 4\. Determinismo

- Clasificaciones y veredictos con reglas de precedencia explícitas. Nada de "según criterio".  
- Términos subjetivos (bloqueante, alto, crítico) con un criterio operativo que se pueda comprobar.  
- Orden de filas e IDs definido.  
- Vocabulario fijo para datos ausentes, por ejemplo `No declarado`.

## 5\. Prevención de invención

- No inventar datos. Si falta un dato, se declara como faltante.  
- Toda observación cita su fuente: sección del documento, elemento leído, o ID existente.  
- Datos sensibles sustituidos por un marcador, por ejemplo `[dato omitido]`.

## 6\. Testabilidad

- Lista de verificación antes de guardar, con puntos binarios.  
- Al menos un caso de referencia con entrada y salida esperada (se define en la etapa 6).  
- Comprobaciones mecánicas (`herramientas/check_skill.py`) para lo que sea binario.

## 7\. Requisitos del proyecto

- La skill es agnóstica: no menciona un proyecto, una herramienta ni una ruta concreta. Si necesita una ruta, la recibe como entrada.  
- La carpeta se guarda en el repositorio del curso.