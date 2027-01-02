---
title: "Curso práctico de flujos con IA: programación, pruebas y traspaso"
date: 2026-10-10
lastmod: 2027-01-02
toc: true
draft: false
description: "Usa ChatGPT y agentes de programación para delimitar una tarea, probar un cambio en un laboratorio local y verificar el traspaso a una nueva sesión con el código fuente y la salida."
educationallevel: "Principiante"
genre: ["Inteligencia artificial", "Ingeniería de software", "Productividad"]
tags: ["curso de flujo de trabajo con IA", "cómo usar la IA de forma eficaz", "curso de ChatGPT", "curso de Claude", "Codex CLI", "Claude Code", "OpenCode", "servidor MCP", "agentes de IA", "gestión de la ventana de contexto"]
course_landing: true
course_keywords: ["flujo de trabajo con IA", "ChatGPT", "Claude Code", "servidor MCP", "gestión de la ventana de contexto"]
cover: "/img/cover/effective-ai-course-start.webp"
coverAlt: "Una ruta práctica de curso de IA que conecta un proyecto de chat, un repositorio de código, una herramienta, una revisión y un resultado final"
coverCaption: ""
---

**Aprende un flujo de trabajo fiable para el trabajo asistido por IA.** Empieza con una tarea de chat inofensiva. Después usa el mismo proyecto de taller ficticio para configurar el contexto, editar un programa pequeño, comprobar información externa, delegar una revisión y verificar un resultado terminado.

## A quién sirve este curso

**Empieza aquí si usas ChatGPT o Claude y quieres trabajar con más fiabilidad.** Las lecciones 1 y 2 no requieren código ni terminal. Un agente de programación es un asistente de IA con acceso a archivos y herramientas del proyecto. La lección 0 prepara el laboratorio local antes de las lecciones del repositorio. La [lección de configuración](/articles/effective-ai-course-setup/) incluye comandos y una ruta de reinicio.

**Calcula de siete a diez horas** para todas las lecciones y la práctica, más 90 a 120 minutos para el proyecto final. Usa datos sintéticos. Una cuenta de chat y un agente de programación disponible bastan para la ruta práctica. No necesitas cuentas de todos los productos que se nombran en el curso.

**La ruta de estudio** usa una cuenta de chat, Python y Git locales, fuentes del navegador y chats separados en lugar de subagentes nativos. Marca los pasos de MCP y de agentes de programación que no se ejecutaron cuando el acceso no está disponible. Esta ruta enseña el método y las comprobaciones locales sin afirmar un uso práctico de herramientas que no figura en el registro.

| Ruta | Dónde empezar | Registro de finalización |
|---|---|---|
| **Introducción en el navegador** | Lecciones 1 y 2 | Solo artefactos de chat, no la finalización completa del curso |
| **Curso de estudio** | Lección 0, después las lecciones 1 a 10 y 12 | Comprobaciones manuales del laboratorio, fuente del navegador, trabajador simulado, herramientas no disponibles marcadas como no ejecutadas |
| **Curso conectado** | Lección 0, después las lecciones 1 a 10 y 12 | Edición observada del agente de programación, lectura de MCP, sesión de trabajador y comprobaciones locales |

**La lección 11 es opcional en ambas rutas completas.** Completa la lección 0 antes de la lección 3 aunque hayas empezado en el navegador. Un registro de estudio y un registro conectado describen pruebas distintas, no puntuaciones de aprobado distintas.

## Qué vas a construir

**El proyecto de práctica compartido** es un taller ficticio. Un proyecto de chat mantiene su calendario aprobado. Un laboratorio Python descargable informa el recuento de tareas del taller. La lección 5 añade un filtro de estado. El proyecto final parte de un laboratorio nuevo y añade un informe JSON para que otro programa lo lea. Python 3.10 o posterior admite la solución de referencia de la lección 5. El [archivo del laboratorio inicial](/downloads/effective-ai-course-lab.zip) contiene archivos de código, pruebas, dos requisitos separados e instrucciones de reinicio.

| Etapa | Artefacto del lector |
|---|---|
| **Chat** | Calendario sintético, instrucciones del proyecto, recordatorio corregido |
| **Repositorio** | `AGENTS.md` breve, puntero `CLAUDE.md` opcional, paquete de tareas |
| **Herramientas** | Registro de lectura de MCP o comprobación de fuente del navegador etiquetada |
| **Agentes** | Informe breve del trabajador y decisión de integración |
| **Entrega** | Diff del informe JSON, pruebas, registro de uso, traspaso a una sesión nueva |

## Lecciones del curso

| # | Lección | Terminas con |
|---|---|---|
| **0** | [Prepara el laboratorio del curso](/articles/effective-ai-course-setup/) | Carpeta de práctica segura y línea base que pasa |
| **1** | [Usa la IA con un flujo de trabajo fiable](/articles/effective-ai-workflow-foundations/) | Correo corregido y registro de revisión |
| **2** | [Proyectos de ChatGPT y Claude: prueba el contexto y el acceso](/articles/effective-ai-chat-projects/) | Fuentes del proyecto, prueba en un chat nuevo y comprobación del acceso |
| **3** | [Escribe el contexto del repositorio con AGENTS.md](/articles/effective-ai-agents-md-context/) | Mapa del proyecto y límite de fuentes |
| **4** | [Escribe paquetes de tareas](/articles/effective-ai-task-packets/) | Solicitud de tarea de código acotada |
| **5** | [Ejecuta tu primera tarea de agente de programación](/articles/effective-ai-coding-agent-first-task/) | Edición acotada, diff y resultado de pruebas |
| **6** | [Controla las ventanas de contexto](/articles/effective-ai-context-window-management/) | Traspaso compacto probado en una sesión nueva |
| **7** | [Conecta y prueba MCP](/articles/effective-ai-mcp-server-setup/) | Registro de lectura y retirada de la herramienta |
| **8** | [Verifica la salida de la IA](/articles/effective-ai-output-verification/) | Registro de fuentes, diff, pruebas, privacidad y coste |
| **9** | [Delega en agentes](/articles/effective-ai-agent-delegation/) | Un informe de trabajador independiente y una nota de integración |
| **10** | [Ejecuta bucles de objetivos acotados](/articles/effective-ai-bounded-agent-loops/) | Contrato de reintento y traspaso de fallos · [Comprueba qué comando terminó correctamente](/articles/effective-ai-bounded-agent-loops/#check-the-program-exit-status) |
| **11** | [Evalúa agentes especializados](/articles/effective-ai-specialized-agent-evaluation/) | Hoja de acceso opcional y decisión del piloto |
| **12** | [Completa el proyecto final](/articles/effective-ai-capstone/) | Informe JSON verificado y traspaso nuevo · [Prueba un estado que no aparezca en los datos iniciales](/articles/effective-ai-capstone/#verify-unfamiliar-status-counts) · [Verifica los tipos de los recuentos JSON](/articles/effective-ai-capstone/#verify-json-count-types) |

**Sigue el orden en tu primera pasada.** La lección opcional sobre agentes especializados te ayuda a evaluar herramientas persistentes como OpenClaw y Hermes Agent. No es necesaria para ejecutar el proyecto final.

## Herramientas incluidas

**ChatGPT y Claude** aparecen en las lecciones de proyecto y de fuentes. **Codex en la aplicación de escritorio de ChatGPT, Codex CLI, Claude Code CLI y OpenCode** aparecen en la primera tarea de código. Las lecciones posteriores cubren `AGENTS.md`, `CLAUDE.md`, servidores MCP, agentes trabajadores, ventanas de contexto, bucles de objetivos y plataformas de agentes especializados.

| Superficie | Ejecuta la tarea de práctica | Mejor uso en este curso |
|---|---|---|
| **Proyecto de chat de ChatGPT o Claude** | Chat con fuentes del proyecto cargadas | Borrador del taller y comprobaciones de fuentes |
| **Codex de escritorio o CLI** | Tarea de agente en un espacio de trabajo local o alojado seleccionado | Edición del repositorio, diff y pruebas |
| **Claude Code CLI** | Sesión de agente abierta desde la carpeta del laboratorio | Edición del repositorio y revisión del trabajador |
| **OpenCode TUI** | Sesión de agente con un proveedor elegido y un proyecto local | Edición del repositorio con elección de proveedor |
| **OpenClaw o Hermes Agent** | Entorno de ejecución de agente persistente separado, según su host configurado | Evaluación opcional de activadores, memoria y acceso |

**Elige una superficie de código para el laboratorio.** Revisa su espacio de trabajo activo, proveedor, ajustes de permisos y ejecución local o remota antes de compartir archivos. La [primera tarea de código](/articles/effective-ai-coding-agent-first-task/) indica la ruta de inicio. La [lección sobre agentes especializados](/articles/effective-ai-specialized-agent-evaluation/) aborda los entornos persistentes.

**La selección detallada de productos ya tiene sus propias guías.** Usa la [comparación de agentes de código CLI](/articles/cli-coding-agents-comparison/) y la [comparación de agentes de código GUI](/articles/gui-coding-agents-comparison/) del sitio si necesitas una elección de producto más amplia. Este curso mantiene la ruta principal centrada en un proyecto pequeño.

## Criterio de finalización

**Termina el artefacto de cada lección y compruébalo.** El proyecto final pide siete puntos de control: resumen del proyecto, mapa del repositorio, fuente externa, revisión del trabajador, edición acotada, pruebas independientes y traspaso nuevo. Registra los resultados observados por separado de los ejemplos esperados. Marca un paso como no ejecutado cuando uses una ruta alternativa.

**Un resultado conectado completo** incluye un diff de código limitado a los archivos permitidos, pruebas que pasan, un recuento predeterminado de 4, JSON válido con dos tareas abiertas y dos terminadas, un error para un formato no válido y una sesión nueva que nombra la fuente y el resultado. Una herramienta configurada o un mensaje de agente por sí solo no supera un punto de control.

Al pasar el trabajo a una sesión nueva, pídele que identifique el archivo del laboratorio y el requisito antes de abrir el cambio. Compara su respuesta con el requisito registrado y coteja los tres resultados del proyecto final con la salida guardada de los comandos. Si alguna función no estaba disponible, muestra las pruebas alternativas e indica qué punto de la ruta conectada falta verificar.

**Vuelve a comprobar el traspaso después de un cambio.** El registro de traspaso indica que la comprobación de JSON pasó, pero el registro de comandos es anterior a la edición final. Deja abierta la comprobación. Repítela sobre la revisión definitiva, registra el comando y el código de salida y actualiza el traspaso. Así, la siguiente sesión sabrá qué revisión superó la prueba.

## Continúa después de este curso

**Este curso enseña el manejo inicial en un repositorio pequeño.** El [Curso de implementación de colaboración con IA](/ai-collaboration-course-start/) cubre la autoridad del equipo y la publicación en GitHub, Confluence y Jira. Su laboratorio de retención, permisos y trabajo de recuperación empieza después de que conozcas el flujo de trabajo de aquí. El [marco de colaboración con IA](/articles/one-source-many-tools-ai-collaboration-framework/) explica la propiedad de fuentes más amplia.

**Empieza con la [configuración del curso](/articles/effective-ai-course-setup/)**. Vuelve a [Cursos y guías prácticas (en inglés)](https://simeononsecurity.com/courses-and-playbooks/) para otras rutas de estudio.

{{< centerbutton href="/articles/effective-ai-course-setup/" >}}
  Empieza la configuración del curso
{{< /centerbutton >}}
