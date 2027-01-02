---
title: "Lección 1: Hermes Agent para seguridad y automatización: perfiles, habilidades y bots explicados"
date: 2026-10-21
lastmod: 2026-12-31
toc: true
draft: false
description: "Entiende Hermes Agent y sus partes, perfiles, habilidades, memoria, bots, la pasarela y el tablero kanban, y aprende cuándo el modelo persistente supera a un agente de programación CLI por proyecto."
genre: ["Inteligencia artificial", "Automatización", "Autohospedado", "Seguridad de IA"]
tags: ["hermes agent", "perfiles de hermes", "bots de hermes", "modo bot", "orquestación de agentes de ia", "multiagente", "despachador kanban", "habilidades de agentes", "revelación progresiva", "memoria persistente", "agentes de ia locales", "endpoint compatible con openai", "ollama", "vllm", "llama.cpp", "tailscale", "borde privado", "broker de ia", "agente de programación cli", "automatización de seguridad", "perfiles de agentes", "pasarela de agentes", "agentes programados", "agentes cron", "delegar tareas", "subagentes", "ia autohospedada", "agentskills.io", "model context protocol", "ia para laboratorio casero"]
cover: "/img/cover/hermes-agent-overview-security-automation.webp"
coverAlt: "Ilustración de varios perfiles de agentes etiquetados, vinculados a un tablero de coordinación compartido y a un endpoint de modelo local sobre un fondo oscuro"
coverCaption: ""
---
[Volver al curso de Hermes Agent e IA local (en inglés)](https://simeononsecurity.com/hermes-local-ai-broker-course-start/)

**Hermes Agent es una plataforma de agentes persistente, no una única ventana de chat.** Da a cada asistente su propio directorio de inicio con configuración, memoria, habilidades, credenciales y trabajo programado separados. Una sola instalación ejecuta varios agentes con nombre a la vez y los coordina mediante un tablero compartido.

**Un agente de programación CLI por proyecto vive dentro de un repositorio para una sesión.** Hermes conserva el estado entre sesiones y entre proyectos, entrega mensajes en plataformas de chat y ejecuta trabajos programados por su cuenta. Esta página define las partes, relaciona los términos y muestra cuándo el modelo persistente justifica su configuración adicional. Las afirmaciones aquí provienen de la documentación de Hermes revisada el **21 de octubre de 2026**.

<!--more-->

## Puntos clave

- **Un perfil es un hogar de agente separado**, con su propia configuración, claves, memoria, habilidades, trabajos cron y base de datos.
- **Las habilidades se cargan bajo demanda**, así que el conocimiento procedimental entra en el prompt solo cuando el trabajo lo necesita.
- **La memoria se mantiene pequeña y siempre presente**, mientras que la búsqueda de sesiones se encarga del recuerdo ilimitado.
- **La pasarela aloja un único despachador**, que enruta las tarjetas del tablero al perfil indicado en cada tarjeta.
- **Elige Hermes en lugar de un agente CLI por proyecto** cuando el trabajo abarca sesiones, proyectos, horarios o varios agentes coordinados.

## Antes de empezar

**Requisitos previos:** una instalación de Hermes en funcionamiento y soltura con la línea de comandos. Necesitas un proveedor de modelos, local o alojado, accesible mediante un endpoint compatible con OpenAI. No se requiere experiencia con kanban ni con multiagentes.

**Tiempo estimado:** unos 15 minutos de lectura y cerca de una hora para levantar un segundo perfil y una primera tarjeta del tablero. **Dificultad:** de principiante a intermedio.

**Alcance:** esta es la primera página de la serie **Hermes Agent e IA local: un flujo de trabajo con broker**. Cubre la capa de agentes. Las páginas posteriores cubren el borde privado, el broker y los backends.

## ¿Qué es Hermes Agent?

**Hermes Agent** es el producto. **El agente** es el asistente en ejecución que te responde. **Un perfil** es el hogar persistente que el agente lee y escribe. Mantener separados estos tres términos elimina la mayor parte de la confusión en torno a las configuraciones multiagente.

Un perfil es un directorio de inicio de Hermes separado bajo **`~/.hermes/profiles/<name>/`**. Cada uno contiene su propio **`config.yaml`**, **`.env`**, **`SOUL.md`**, memorias, sesiones, habilidades, trabajos cron y base de datos de estado. Hermes trata un directorio como perfil solo cuando incluye un archivo de identidad como `config.yaml`, `.env`, `SOUL.md`, `profile.yaml`, `auth.json` o `state.db`. Una carpeta vacía dejada por el registro se ignora.

Las palabras que rodean a los perfiles tienen significados precisos. Usa la tabla siguiente como glosario para el resto de la página.

| Término | Significado |
|---|---|
| **perfil** | Un hogar persistente de Hermes con su propia configuración, claves, memoria, sesiones, habilidades, cron y estado |
| **agente** | El asistente en vivo que usa un perfil. El nombre del producto es Hermes Agent |
| **Bot** | Un perfil que aparece en la lista del modo Bot con un avatar y un chat fijado |
| **bot de mensajería** | Una cuenta de Telegram, Discord o Slack conectada a la pasarela mediante su token de bot |
| **subagente** | Un hijo de `delegate_task` con una conversación nueva, creado para una subtarea de razonamiento |

*Todo Bot es un perfil. No todo perfil es un Bot.* La [documentación oficial de perfiles](https://hermes-agent.nousresearch.com/docs/user-guide/profiles) expone cada una de estas definiciones directamente.

## Perfiles: un hogar por agente

**Crea un perfil y se convierte en su propio alias de comando.** Un perfil llamado `coder` te da `coder chat`, `coder setup` y `coder gateway start` de inmediato. El alias mantiene a los agentes separados fuera del estado de los demás.

Los siguientes comandos levantan un segundo perfil. No están probados, son ejemplos ilustrativos tomados del inicio rápido documentado.

```bash
hermes profile create researcher
researcher setup
researcher chat
```

**Mantén un agente por hogar.** Apuntar dos procesos de agente al mismo perfil hace que ambos escriban memoria automáticamente, y cada uno carga las escrituras del otro en su prompt de sistema al iniciar la sesión. Dos escritores en un solo hogar acumulan las entradas del otro hasta formar un estado que nadie redactó. La solución es un perfil por agente, con un proveedor de memoria externo cuando los agentes necesitan compartir.

**Por qué le importa a un lector de seguridad o automatización:** los perfiles separados dan credenciales separadas y rastros de auditoría separados. Un agente de investigación con claves de solo lectura y un agente de despliegue con claves de escritura nunca comparten un `.env`, así que un error en uno no llega al otro.

## Habilidades: conocimiento bajo demanda

**Las habilidades son documentos de conocimiento bajo demanda que se cargan con revelación progresiva.** El agente primero las enumera, abre una cuando una tarea coincide y lee un archivo vinculado solo cuando necesita el detalle. El contenido completo entra en el prompt solo en el último paso, lo que mantiene bajo el uso de tokens.

El patrón de carga tiene tres niveles:

- **`skills_list()`** devuelve el catálogo de nombres y disparadores de una línea, unos 3000 tokens.
- **`skill_view(name)`** carga el cuerpo completo del `SKILL.md` de una skill cuando el trabajo lo requiere.
- **`skill_view(name, path)`** abre una referencia, plantilla o script vinculado dentro de la skill.

Las habilidades viven en **`~/.hermes/skills/`**, la fuente de verdad. Las habilidades incluidas se siembran en la instalación y en cada `hermes update`. Las habilidades instaladas desde el hub y las creadas por agentes llegan al mismo lugar, y un perfil puede excluirlas con un marcador `.no-bundled-skills`. El formato sigue el [estándar abierto agentskills.io](https://hermes-agent.nousresearch.com/docs/user-guide/features/skills), así que una habilidad escrita para un host se lee en otro.

> **Punto clave:** las habilidades escalan el conocimiento sin inflar cada prompt. El agente paga el costo en tokens de un procedimiento solo cuando ejecuta el procedimiento.

## Memoria frente a habilidades

**La memoria es un almacén de hechos pequeño y siempre presente. Las habilidades son procedimientos bajo demanda.** Mezclar ambos es un error común, así que la separación de abajo importa. La memoria viaja en el prompt de sistema en cada turno, así que se mantiene diminuta. Las habilidades se cargan solo cuando son relevantes, así que contienen el material largo.

| Almacén | Qué contiene | Tamaño y carga |
|---|---|---|
| **`MEMORY.md`** | Hechos del entorno, convenciones, lecciones | 2200 caracteres (~800 tokens), siempre en el prompt |
| **`USER.md`** | Identidad y preferencias del usuario | 1375 caracteres (~500 tokens), siempre en el prompt |
| **habilidades** | Conocimiento procedimental | Cargadas bajo demanda, sin costo de prompt hasta que se abren |
| **búsqueda de sesiones** | Recuerdo tipo "¿hablamos de X?" | Ilimitada, búsqueda de texto completo en sesiones pasadas |

Ambos archivos de memoria están en **`~/.hermes/memories/`** y se inyectan como una instantánea congelada al iniciar la sesión. **La memoria no se compacta automáticamente.** Una escritura que supera el límite de caracteres devuelve un error en lugar de descartar entradas en silencio, así que el agente consolida o elimina entradas en el mismo turno y reintenta. La búsqueda de sesiones, respaldada por una búsqueda de texto completo sobre la base de datos de estado, es la herramienta separada para el recuerdo sin límites. La [documentación de memoria persistente](https://hermes-agent.nousresearch.com/docs/user-guide/features/memory) describe ambos comportamientos.

## Perfiles de Hermes Agent y cuentas de mensajería {#bots-y-bots-de-mensajería}

**Un Bot es un perfil, sin ninguna primitiva nueva que aprender.** El modo Bot es una interfaz de escritorio sobre el perfil, así que un Bot tiene su propio rol, modelo, memoria, habilidades y avatar, todos almacenados en `~/.hermes/profiles/<name>/`. La CLI alcanza al mismo agente con `hermes -p <bot> chat`, y las rutinas de un Bot aparecen en `hermes cron list`.

La palabra "bot" tiene dos significados, así que mantenlos separados:

- Un **Bot** es un perfil que se muestra en la lista del modo Bot. Construyes un especialista una vez y permanece disponible.
- Un **bot de mensajería** es una cuenta de plataforma, como una cuenta de Telegram o Discord, conectada a través de la pasarela e identificada por su token de bot.

Un **subagente** no es ninguna de las dos cosas. Es un hijo de `delegate_task` con una conversación nueva, creado para una subtarea de razonamiento y que desaparece cuando la subtarea termina. La [documentación del modo Bot](https://hermes-agent.nousresearch.com/docs/user-guide/bot-mode) confirma la equivalencia entre un Bot y el perfil que lo sustenta.

## La pasarela y el despachador

**La pasarela es el proceso anfitrión de larga duración.** Entrega mensajes de plataformas, ejecuta cron y rutinas, y aloja el **despachador** de kanban de forma predeterminada. Solo una pasarela posee el despachador, así que las pasarelas nunca compiten por lanzar el mismo trabajo. Las demás pasarelas por perfil desactivan el despachador y mantienen la entrega de mensajes a cargo del perfil.

El despachador es un bucle, de 60 segundos por defecto, con un conjunto constante de tareas:

- **Promueve** las tareas listas y reclama las reservas obsoletas o bloqueadas.
- **Reclama** una tarea de forma atómica para que dos trabajadores nunca tomen la misma tarjeta.
- **Lanza** el perfil indicado en la tarjeta como su propio proceso del sistema operativo.

**Un asignado desconocido equivale a un descarte silencioso.** Una tarjeta cuyo asignado no es un nombre de perfil real nunca se despacha y espera sin ningún error. Basa cada tarjeta en un perfil de `hermes profile list` antes de crearla. Este único modo de fallo causa más tableros atascados que cualquier otro.

## Coordinar tareas con un tablero Kanban {#el-tablero-kanban-trabajo-coordinado}

**El tablero convierte varios perfiles en una canalización de trabajo.** Cada unidad de trabajo es una **tarjeta**, con un asignado, un estado, padres, hijos, comentarios y un traspaso. El despachador hace coincidir el asignado de una tarjeta con un perfil y ejecuta el perfil correspondiente en el espacio de trabajo fijado de la tarjeta, con la identidad de la tarea definida en su entorno y un bloque de orientación añadido a su prompt de sistema.

Las dependencias condicionan el flujo. Una tarjeta hija espera en la lista de pendientes hasta que cada padre llega a **done**, y entonces se promueve a **ready**. La tarea descompuesta original sigue viva como padre para que su orquestador se despierte y juzgue el resultado cuando los hijos terminen.

El ciclo de vida documentado mueve una reserva por un conjunto fijo de estados:

| Etapa | Significado |
|---|---|
| **ready** | Promovida y a la espera de un trabajador libre |
| **running** | Reclamada, un proceso de trabajador está activo |
| **review** | Entregada para una segunda comprobación antes de done |
| **blocked** | A la espera de información humana o de una dependencia externa |
| **done / archived** | Terminal, resultado registrado |

Los trabajadores dirigen el tablero mediante un **conjunto de herramientas `kanban_*`** dedicado, no invocando `hermes kanban` desde la shell. El resumen de finalización de un trabajador es una autodeclaración, no un hecho verificado. Para cualquier cosa con efectos secundarios, como archivos escritos o cargas, el orquestador o un carril de revisión vuelven a comprobar la salida de forma independiente antes de dar el trabajo por definitivo. La [referencia de Kanban](https://hermes-agent.nousresearch.com/docs/user-guide/features/kanban) documenta el tablero, el ciclo de vida y el conjunto de herramientas.

## Cuándo Hermes Agent supera a un agente CLI por proyecto {#cuándo-hermes-supera-a-un-agente-cli-por-proyecto}

**Un agente de programación CLI por proyecto está limitado a un repositorio para una sesión.** Es la herramienta adecuada para ediciones concretas dentro de una copia de trabajo. Hermes añade persistencia, programación, mensajería y coordinación multiagente, a cambio de más configuración. Elige según la forma del trabajo, no según la marca.

| Carga de trabajo | Mejor opción | Por qué |
|---|---|---|
| **Ediciones puntuales en un solo repositorio** | Agente CLI por proyecto | Limitado a la sesión, sin infraestructura permanente |
| **Trabajo retomado entre sesiones** | Perfil de Hermes | La memoria y las habilidades persisten en el hogar del perfil |
| **Varios agentes en una tarea compartida** | Tablero kanban de Hermes | Tarjetas duraderas, padres y despacho con un solo propietario |
| **Trabajos programados o recurrentes** | Cron y rutinas de Hermes | Los trabajos se ejecutan bajo la pasarela sin una persona presente |
| **Entrega en plataformas de chat** | Bot de mensajería de Hermes | La pasarela enruta Telegram, Discord o Slack |
| **Credenciales separadas por rol** | Perfiles de Hermes | Cada hogar tiene su propio `.env` y rastro de auditoría |

*Para una visión centrada en el modelo del software que rodea a una llamada al modelo, consulta la guía complementaria sobre arneses de agentes en [Próximos pasos](#próximos-pasos).* La regla breve: recurre a Hermes cuando el estado, el horario, el aislamiento o la coordinación duran más que una sola sesión. Mantén un agente CLI por proyecto para tareas acotadas dentro del repositorio.

## Dónde encajan los modelos locales

**Un perfil resuelve su modelo desde `config.yaml`, así que el endpoint es configuración, no código.** Hermes habla con cualquier endpoint compatible con OpenAI mediante `provider: "custom"`, y los alias `ollama`, `vllm` y `llamacpp` se asignan a la misma ruta personalizada con una `base_url`. Una sola URL base sirve a todos los modelos que enumera el endpoint.

La serie apila cuatro capas. El agente está arriba, y cada capa inferior oculta una preocupación a la de arriba:

- **Agentes** son los perfiles y Bots de Hermes descritos en esta página.
- **Borde privado** es **Tailscale Aperture**, una pasarela con identidad de tailnet y sin puertos públicos, así que solo los dispositivos de tu tailnet llegan a ella.
- **Broker** es un único endpoint compatible con OpenAI e independiente del backend delante de varios servidores de modelos.
- **Backends** son los procesos de servicio, como Ollama, vLLM, llama.cpp o Strata, uno por endpoint.

Un borde público como LiteLLM queda fuera del alcance de esta serie, que usa en su lugar la ruta privada, solo de tailnet. El siguiente fragmento de perfil apunta un agente a un borde privado. Es un ejemplo ilustrativo no probado, y cada valor entre corchetes angulares es un marcador de posición.

```yaml
model:
  default: "<MODEL_ID>"
  provider: "custom"
  base_url: "https://<APERTURE_HOST>/v1"
  api_mode: chat_completions

model_overrides:
  custom:
    "<MODEL_ID>":
      context_window: 131072
```

**Fija los valores reales cuando el endpoint los notifica mal.** Un borde compatible con OpenAI a veces anuncia una ventana de contexto incorrecta o espera `/v1/chat/completions` mientras un perfil usa por defecto una API de mensajes. Define `model_overrides.<provider>.<model>.context_window` y `model.api_mode: chat_completions` para eliminar las conjeturas. Una tarjeta kanban que pasa `model=` o `provider=` anula el perfil para esa sola tarjeta.

## Ejemplo práctico: repartir trabajo entre dos perfiles

**El patrón es una tarjeta padre y una tarjeta hija condicionada.** Un perfil de investigación reúne fuentes, y luego un perfil de redacción redacta a partir de la investigación terminada. La hija permanece en la lista de pendientes hasta que el padre llega a done.

Estos comandos son ejemplos ilustrativos no probados. Sustituye cada marcador de posición y nunca pegues un host, una clave o una ruta de usuario reales en una tarjeta.

```bash
hermes kanban create "Research: retrieval corpus sources" \
  --assignee researcher

hermes kanban create "Draft: corpus ingestion guide" \
  --assignee writer \
  --parents <PARENT_TASK_ID>
```

Dentro de un agente orquestador, el mismo flujo se ejecuta como llamadas a herramientas en lugar de verbos de la CLI. El agente llama a `kanban_create` para el padre, captura el id devuelto y luego llama a `kanban_create` para la hija con el id capturado en `parents`. El redactor lee la investigación mediante su propio `kanban_show`, que devuelve el traspaso del padre como verdad de referencia.

Inicia el host que ejecuta el tablero con los siguientes comandos. Son ejemplos ilustrativos no probados.

```bash
hermes kanban init
hermes gateway start
hermes kanban watch
```

> **Resultado esperado:** la tarjeta del redactor permanece en la lista de pendientes, y luego se promueve a ready en el momento en que la tarjeta del investigador llega a done, y el despachador lanza el perfil del redactor en el espacio de trabajo de la tarjeta.

### Comprueba la primera entrega

Las tarjetas de investigación y redacción anteriores forman una **secuencia**. Al principio, solo una tarjeta está lista. Para ver en papel cómo se distribuye el trabajo en paralelo, dibuja junto a la revisión de la fuente una segunda tarjeta de investigación independiente sobre las condiciones de la licencia. Quien redacte debe esperar ambos resultados. Si la revisión de la fuente acaba primero, aún le faltarán los detalles de los permisos.

Antes de redactar, relaciona cada entrega con un pasaje de la fuente. Si una tarjeta figura como completada pero el documento no está accesible, la afirmación correspondiente sigue sin verificar.

## Solución de problemas

Modos de fallo comunes, cada uno formulado para que los reconozcas antes de que te cueste una hora.

- **Asignado desconocido, tarjeta atascada.** Una tarjeta cuyo asignado no es un perfil real nunca se despacha y no muestra ningún error. Comprueba el nombre contra `hermes profile list` antes de crear la tarjeta.
- **La línea de estado va por detrás de la realidad.** Una pasarela informa inactividad mientras un trabajador termina su último turno, y el despachador recoge un trabajador terminado solo tras un breve retraso. Lee el evento terminal de la tarea, no la línea de estado, para confirmar que una ejecución terminó.
- **La finalización autodeclarada no es verificación.** Un resumen de `kanban_complete` es una afirmación. Para efectos secundarios externos, exige una ruta, una URL o un id e inspecciónalo antes de dar el trabajo por terminado.
- **Avisos de aprobación en archivos protegidos.** Escribir en `.env` o en la configuración del proveedor activa un aviso de aprobación de comando, y un trabajador sin interfaz se bloquea en él. Mantén a los trabajadores fuera de los archivos protegidos a menos que la tarea los requiera, y nunca dejes que un trabajador escriba un secreto.
- **Dos agentes, un hogar.** Compartir un perfil entre procesos acumula la memoria escrita automáticamente en un estado que nadie redactó. Da a cada agente su propio perfil.
- **El endpoint notifica mal el contexto o el modo de API.** Un borde compatible con OpenAI anuncia una ventana incorrecta o espera una ruta distinta, lo que produce una reserva silenciosa o errores 404. Fija `context_window` y `api_mode` de forma explícita.
- **Escritura de memoria rechazada.** Una escritura de memoria por encima del límite devuelve un error en lugar de descartar entradas. Consolida o elimina entradas en el mismo turno y luego reintenta.

## Próximos pasos

Ya conoces las partes de Hermes Agent y el punto en el que el modelo persistente justifica su configuración. Continúa con el resto de la serie y las guías relacionadas de abajo.

- Crea una lista de bots y reparte trabajo en [Bots y perfiles de Hermes: un flujo de trabajo de reparto (en inglés)](https://simeononsecurity.com/hermes-local-ai-broker-course/07-bot-profiles-fan-out/).
- Coloca un endpoint delante de varios servidores de modelos en [El broker de IA compatible con OpenAI (en inglés)](https://simeononsecurity.com/hermes-local-ai-broker-course/03-openai-compatible-broker/).
- Añade el borde privado solo de tailnet en [Tailscale Aperture como pasarela de IA local (en inglés)](https://simeononsecurity.com/hermes-local-ai-broker-course/05-tailscale-aperture-private-edge/).
- Lee la arquitectura completa en [Hermes Agent e IA local: un flujo de trabajo con broker (en inglés)](https://simeononsecurity.com/hermes-local-ai-broker-course-start/).
- Compara el software que rodea a una llamada al modelo en [Los mejores arneses de agentes de IA](/articles/best-ai-agent-harnesses/).
- Escribe las reglas del repositorio que leen tus agentes en [Escribe AGENTS.md y CLAUDE.md para agentes de programación](/articles/effective-ai-agents-md-context/).
- Empieza por lo básico en el [curso práctico de flujos de trabajo de IA](/effective-ai-course-start/).

Continúa con [Lección 2: elegir un backend](/hermes-local-ai-broker-course/02-choose-a-backend/).
