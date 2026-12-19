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

## 8\. Reglas del taller de automatización

Vienen del taller de automatización y sus roles **Planner**, **Generator** y **Healer**. Aplican a toda skill que diseñe, escriba, repare o ejecute pruebas. En las etapas 05 (implementación) y 06 (ejecución) son criterio de salida (QA gate).

| Regla | Motivo |
| :---- | :---- |
| Primero las reglas de negocio, después la página o la suite. | Si se lee la pantalla o el código primero, lo que ahí falta se vuelve el comportamiento esperado y el hueco desaparece del análisis. |
| Toda salida termina en una decisión. Si la salida es «Documentar el comportamiento observado», falta una decisión. | Documentar no cierra nada: quien recibe el resultado sigue sin saber qué hacer. Ante una salida que no decide, emite una pregunta con opciones A) y B) y espera. |
| Antes de dar por terminado, cuenta lo pedido frente a lo entregado: N pedidos, M entregados, X faltantes, con N = M + X. | Sin conteo, la cobertura se afirma y no se comprueba. Los faltantes entran como hallazgo con causa, no como silencio. |
| Al diagnosticar un fallo, revisa primero todo lo que cambió y después el resultado. | Mirar primero «si pasó» invita a parchear el síntoma. El cambio de código, configuración, datos o entorno explica la causa antes que el estado final. |
| Apagar un test no es arreglarlo. | Una prueba deshabilitada, saltada, sin aserción o con tolerancia ampliada ya no verifica nada, pero sigue reportando como si verificara. |
| Toda prueba silenciada sale con un ticket y su causa raíz. Ese ticket no autoriza a reportar la corrida como verde. | Una prueba silenciada sin causa raíz es deuda invisible: nadie sabe qué quedó sin cubrir ni cuándo volverá a correr. |
| Si dos fuentes completas fijan resultados distintos, se registra el conflicto y no se elige una. Cuál prevalece queda `No declarado` y la etapa se detiene o queda pendiente. | Elegir una fuente por inferencia fabrica un oráculo. |
| Un parche que cierra un fallo se contrasta con los casos vecinos de la misma regla. No se da por bueno si un vecino queda roto o silenciado. Un cambio de localizador o de espera, con la regla igual, se anota como `selector/sincronización`. Un cambio del valor esperado es un defecto, no un arreglo. | Cerrar en verde un silencio o un vecino roto convierte la cobertura en una afirmación. |

## 9. Contrato del ciclo

La configuración, la carpeta de salida, los IDs, el Gate humano, la clasificación de ejecución y el dictamen de release están en `contratos\ciclo.md`. Toda skill del ciclo aplica ese contrato. Si una skill necesita una ruta, la recibe de la configuración del proyecto en curso.

**Motivo:** sin un contrato único, cada etapa elige su carpeta, sus IDs y su criterio de cierre, y el ciclo deja de ser auditable.