---
title: "Curso de colaboración con IA: revisión, publicación y recuperación"
date: 2026-10-01
lastmod: 2027-01-01
toc: true
draft: false
description: "Crea flujos de trabajo con IA sujetos a revisión en GitHub, Confluence y Jira. Prueba los permisos, verifica la publicación y resuelve las entregas parciales."
educationalLevel: "Principiante a avanzado"
genre: ["Inteligencia artificial", "Colaboración en equipo", "Ingeniería de software"]
tags: ["curso de colaboración con IA", "GitHub", "Confluence Cloud", "Jira Cloud", "autoridad de fuentes", "aprobación humana", "manifiesto de contexto", "traspaso entre agentes", "laboratorio sintético", "RAG"]
course_landing: true
course_keywords: ["colaboración con IA", "Confluence Cloud", "Jira Cloud", "autoridad de fuentes", "aprobación humana", "traspaso entre agentes", "laboratorio sintético"]
cover: "/img/cover/A_group_of_diverse_professionals_collaborating_on_a_cyberse.webp"
coverAlt: "Ilustración de profesionales revisando trabajo compartido de un proyecto en un espacio de trabajo de ciberseguridad"
coverCaption: ""
---

**Construye dos flujos de trabajo completos de colaboración con IA** para desarrolladores, personal de operaciones y colaboradores sin conocimientos de programación. Lleva un cambio sintético de retención por dos rutas: GitHub primero y GitHub con Confluence Cloud/Jira Cloud. Cada ruta produce registros de fuentes, pruebas de revisión, historial de publicación, registros de recuperación y un traspaso a una sesión nueva.

## Qué vas a construir

**El proyecto ficticio es `export-service-lab`.** La retención aprobada empieza en siete días. Tu propuesta la cambia a treinta días. No hay datos de producción ni tarea de eliminación. El ejercicio pone a prueba la autoridad y la coordinación, no los requisitos de cumplimiento.

| Ruta | Ubicaciones autoritativas | Artefacto final |
|---|---|---|
| **GitHub primero** | Política, requisitos, implementación y runbook del repositorio | PR revisado, registro de consistencia, Issue, traspaso |
| **Entorno mixto** | Implementación en GitHub, requisito y runbook en Confluence, entrega en Jira | Propuesta corregida y libro mayor entre sistemas |

**Este curso implementa el [marco de colaboración con IA](/articles/one-source-many-tools-ai-collaboration-framework/).** El marco explica la propiedad. Estas lecciones aportan procedimientos exactos, políticas copiables, ejemplos resueltos, verificación, pruebas negativas, solución de problemas, reversión y ejercicios. Las decisiones de política del curso no son valores predeterminados de proveedores.

## Antes de empezar

**Quién:** colaborador, propietario de producto, propietario de operaciones, mantenedor y publicador. Asigna personas en privado. Usa personas distintas o identidades de prueba aprobadas por la organización para las pruebas de denegación. No crees cuentas adicionales engañosas para simular una revisión independiente.

**Qué y dónde:** un repositorio de GitHub desechable, una herramienta de código o chat aprobada si lo deseas, y entornos aislados dedicados de Confluence/Jira Cloud para la ruta mixta. Python 3.10 o posterior ejecuta el laboratorio local sin paquetes. Los colaboradores que solo usan el navegador piden al mantenedor que ejecute las comprobaciones.

**Cuándo y por qué:** empieza antes de conectar integraciones con capacidad de escritura. Reserva unas 10 a 14 horas más revisión durante un piloto de una semana. Termina la ruta de GitHub primero antes de repetir el cambio en la mixta. El objetivo es una entrega revisada y reconstruible, no un acuerdo entre dos asistentes.

**Límites del plan:** la protección de GitHub depende del plan y la visibilidad. Confluence Free no tiene restricciones de contenido. Jira Free no tiene esquemas de permisos configurables. Las lecciones de configuración explican los límites y aportan referencias oficiales. No se requiere ningún conector de chat de pago, agente de código alojado, función de Rovo ni aplicación de marketplace en particular.

**Planifica el tiempo.** Las 10–14 horas corresponden al piloto de una semana. Las ocho lecciones llevan entre 9 h 45 min y 11 h 30 min. El proyecto final de retención suma 8–12 h. Calcula unas 17 h 45 min a 23 h 30 min de estudio y ejecución en secuencia, más la revisión. Si necesitas más tiempo, programa el proyecto aparte.

**Comprobación de preparación:** abre un repositorio de GitHub, identifica su rama predeterminada, explica qué cambia un PR y lee un registro JSON pequeño como `{"retention_days": 7}`. Para las comprobaciones locales, confirma que Python y Git se ejecutan en tu terminal. Para el trabajo solo con navegador, completa las lecciones de fundamentos, repositorio y navegador con un mantenedor. No necesitas ejecutar la lección de agentes y Actions para enviar un Issue.

**Puente para la primera configuración:** crea una cuenta de GitHub según la política de tu organización y pide a un mantenedor que cree un repositorio desechable. Instala Git desde [Instaladores de Git](https://git-scm.com/downloads) y Python 3.10 o posterior desde [Instaladores de Python](https://www.python.org/downloads/). Abre Terminal en macOS o Linux, o PowerShell en Windows. Ejecuta `git --version` y `python3 --version` en macOS o Linux, o `git --version` y `py -3 --version` en Windows. Cada comando debe imprimir una versión. Si falta un comando, instala la herramienta antes de la ruta local. La [guía de autenticación](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/about-authentication-to-github) de GitHub explica las rutas de inicio de sesión admitidas. No coloques contraseñas ni tokens en un repositorio.

**Comprobación del entorno para principiantes:** usa una computadora personal desechable o una estación de trabajo de laboratorio proporcionada por el curso, no un servidor de producción. Guarda el ZIP en una carpeta propia y extráelo en una carpeta nueva y vacía con el gestor de archivos. Abre la carpeta extraída y confirma que `check.py`, `test_check.py` y `baseline/` aparecen juntos. En la Terminal de macOS o Linux, cambia a esa carpeta con `cd` y verifica `pwd` y `python3 --version`. En PowerShell de Windows, usa `Set-Location` para entrar en la carpeta y verifica `Get-Location` y `py -3 --version`. Copia la ruta de la carpeta desde el gestor de archivos cuando escribirla a mano sea propenso a errores. Si falta Python, instálalo desde el instalador oficial enlazado y vuelve a abrir la terminal. Si falta Git, instálalo desde la descarga oficial enlazada y vuelve a abrir la terminal. Si los archivos extraídos quedan anidados una carpeta más abajo de lo esperado, entra en la carpeta que contiene `check.py` antes de ejecutar un comando de la lección. No ejecutes el laboratorio desde la vista previa del ZIP ni desde un directorio protegido del sistema. Un alumno sin permiso para instalar herramientas usa la ruta del Issue en el navegador con un mantenedor y registra las comprobaciones locales como Bloqueadas.

**Ensayo inocuo con Git:** crea una carpeta desechable en tu gestor de archivos y abre una terminal allí. Ejecuta `git init`. Guarda un archivo `practice.txt` de una línea con un editor de texto. Ejecuta `git add practice.txt` y luego `git commit -m "Practice commit"`. Si Git pide una identidad de autor, ejecuta `git config user.name "Tu nombre aprobado"` y `git config user.email "tu-correo-aprobado@example.com"` dentro de este repositorio de ensayo. Sustituye ambos ejemplos por los datos de tu cuenta aprobada y vuelve a intentar el commit. Estos comandos fijan la identidad solo para este repositorio. `git status` debe informar un árbol de trabajo limpio. Este ensayo local no publica nada. La lección del repositorio cubre la ruta remota y su verificación.

## Términos que necesitas primero

| Término | Significado en este curso |
|---|---|
| **Autoridad** | El registro nombrado cuyo propietario decide un hecho específico, como la retención aprobada |
| **Rama protegida** | Una rama de GitHub con reglas que rigen los cambios directos y las fusiones |
| **Solicitud de extracción (PR)** | Un cambio de rama propuesto para revisión antes de la fusión |
| **Copia local** | Los archivos del repositorio en tu computadora |
| **Remoto** | La ubicación alojada del repositorio conectada a una copia local |
| **Rama** | Una línea nombrada de commits usada para aislar cambios propuestos |
| **Commit** | Una instantánea registrada de los cambios seleccionados con un identificador |
| **Manifiesto** | Un archivo que registra revisiones y hashes de fuentes usados para una comprobación |
| **Revisión vinculada a la versión** | Aprobación de una versión específica de la propuesta y de las versiones de las fuentes que la respaldan |
| **Relectura** | Abrir de nuevo los registros publicados para confirmar sus valores finales |
| **Generación aumentada por recuperación (RAG)** | Proporcionar texto de fuentes seleccionadas a una respuesta de IA en el momento de la solicitud |
| **Incrustación y base de datos vectorial** | Una representación numérica del texto y un almacén usado para encontrar texto similar. Ambos son opcionales aquí |

**Usa la ruta de GitHub primero cuando no tengas acceso al entorno laboral.** Terminar los módulos 1 a 4 y el proyecto final de GitHub primero produce un resultado parcial del curso. El criterio de finalización completo de dos rutas requiere los ejercicios del entorno mixto.

| Ruta | Acceso que preparar antes de empezar |
|---|---|
| **GitHub primero** | Un repositorio desechable, un mantenedor, cuentas separadas de colaborador y revisor, y protección de ramas disponible para su plan y visibilidad |
| **Entorno mixto** | Acceso de GitHub primero más entornos aislados de Confluence y Jira Cloud gestionados por la empresa, derechos de administrador de configuración, cuentas separadas de colaborador y propietario, y planes que admitan los controles de permisos de los módulos 5 y 6 |

**Revisa los controles del plan en las lecciones de configuración antes de invitar a alumnos.** Si un control no está disponible, etiqueta su prueba en vivo como Bloqueada y completa la ruta de GitHub primero. Una denegación simulada no sustituye a una denegación de la plataforma.

## Módulos del curso

| # | Lección | Artefacto del lector |
|---|---|---|
| **1** | [Fundamentos del piloto](/articles/ai-collaboration-pilot-foundation/) | Carta, registro de autoridad, política, matriz de pruebas |
| **2** | [Configuración del repositorio de GitHub](/articles/ai-collaboration-github-repository/) | Mapa de fuentes, propietarios, límite protegido · [Identificar al propietario en la rama base](/articles/ai-collaboration-github-repository/#find-code-owner-from-base-branch) |
| **3** | [Adaptadores y Actions para agentes](/articles/ai-collaboration-github-agents-actions/) | Adaptadores, manifiesto, comprobación de base confiable · [Comprueba qué revisión validó CI](/articles/ai-collaboration-github-agents-actions/#match-ci-to-current-pr-revision) |
| **4** | [Contribuciones desde el navegador](/articles/ai-collaboration-github-browser-workflow/) | Issue, PR revisado, traspaso sin código |
| **5** | [Configuración de Confluence y Jira](/articles/ai-collaboration-confluence-jira-setup/) | Páginas de autoridad y pruebas de permisos · [Localizar la restricción en la página superior](/articles/ai-collaboration-confluence-jira-setup/#locate-parent-page-restriction) · [Verifica permisos de rol superpuestos en Jira](/articles/ai-collaboration-confluence-jira-setup/#check-overlapping-jira-role-grants) |
| **6** | [Publicación entre sistemas](/articles/ai-collaboration-confluence-jira-publication/) | Propuesta corregida y libro de publicación · [Evalúa un tiempo de espera agotado con la página intacta](/articles/ai-collaboration-confluence-jira-publication/#hold-an-unresolved-write) |
| **7** | [Recuperación con mapa primero](/articles/ai-collaboration-map-first-retrieval/) | Procedimiento de búsqueda y evaluación opcional de RAG · [Vincula la denegación con su registro de recuperación](/articles/ai-collaboration-map-first-retrieval/#grade-retrieval-with-missing-context-evidence) |
| **8** | [Desvíos, recuperación y traspasos](/articles/ai-collaboration-drift-recovery-handoffs/) | Decisión de recuperación y verificación nueva · [Evaluar un traspaso con la recuperación en pausa](/articles/ai-collaboration-drift-recovery-handoffs/#review-handoff-while-recovery-held) |
| **9** | [Proyecto final de retención](/articles/ai-collaboration-retention-capstone/) | Dos ejecuciones y aceptación independiente · [Evalúa una denegación con pruebas incompletas](/articles/ai-collaboration-retention-capstone/#grade-access-without-retrieval-evidence) · [Verifica qué revisión aprobaron los responsables](/articles/ai-collaboration-retention-capstone/#grade-approvals-after-scope-change) · [Verifica que los revisores sean distintos](/articles/ai-collaboration-retention-capstone/#check-that-approvals-come-from-separate-reviewers) |

## Cómo usarlo

1. **Aprueba los fundamentos** antes de conectar herramientas.
2. **Completa los módulos 2 a 4** para la contribución a GitHub con agentes de código y con navegador/chat.
3. **Completa los módulos 5 y 6** para preservar la autoridad del entorno laboral entre sistemas.
4. **Ejecuta los módulos 7 y 8** para descubrimiento, desvíos, denegación, recuperación y traspaso.
5. **Entrega el proyecto final** en ambas rutas y obtén una revisión independiente.

**Guarda cada artefacto para el módulo siguiente.** Las lecciones explican quién actúa, qué cambia, cuándo continuar, dónde viven las pruebas, por qué importa el control y cómo verificarlo. Los ejemplos resueltos son ilustrativos. Los resultados esperados pasan a ser observaciones solo después de que tu entorno aislado produzca pruebas.

## Descarga el laboratorio

**El [archivo del laboratorio sintético](/downloads/ai-collaboration-lab.zip)** contiene registros de línea base, un validador en Python, un runbook y diez pruebas unitarias. Extráelo en un directorio vacío y sigue el módulo 1. No hace llamadas de red ni requiere credenciales.

**El validador no es un servicio de aprobación.** Detecta desvíos en los bytes de las fuentes y registros inconsistentes de requisitos, configuración, propuestas y runbooks. Los permisos en vivo, la identidad, la aprobación del propietario y la publicación externa requieren pruebas del curso por separado.

## Criterio de finalización

| Caso | Demostración requerida |
|---|---|
| **Cambio aprobado** | Revisión y relectura de publicación consistente |
| **Contexto obsoleto** | Base cambiada rechazada |
| **Escritura no autorizada** | Colaborador denegado por los controles de la plataforma |
| **Conflicto** | El propietario de la autoridad concilia las fuentes |
| **Publicación parcial** | La entrega incompleta permanece visible |
| **Denegación de acceso** | Texto protegido ausente de una tarea no autorizada |
| **Recuperación** | Finalización revisada o compensación |
| **Traspaso** | Una sesión nueva lee las fuentes de forma independiente |

**La finalización requiere pruebas observadas.** Marca los controles ausentes como Bloqueados. Un éxito sintético respalda otro piloto acotado, no una autorización automática para producción.

**Fila de prueba de ejemplo, solo ilustrativa:** prueba de escritura no autorizada de GitHub primero. Rol del actor: colaborador. Revisión inicial de `main`: registra el commit del entorno aislado. Intento: push directo con una edición sintética inofensiva. Esperado: rechazo del servidor. Observado: escribe la respuesta real de la terminal o marca No ejecutado. Revisión final: lee `main` otra vez y registra su commit. Prueba: `github-first/03-unauthorized-write.md`. Revisor: mantenedor independiente. No etiquetes esta fila como Aprobada hasta que el entorno aislado aporte la respuesta y la revisión sin cambios.

**Concilia las comprobaciones posteriores a la publicación.** En el itinerario combinado, supón que la fuente de GitHub y la página de Confluence reflejan el cambio aprobado en la política de retención, pero Jira aún apunta a la revisión anterior. Marca la publicación como parcial y anota la revisión observada en cada destino. Pide a la persona responsable que apruebe completar la publicación o aplicar una medida compensatoria. Revisa los tres destinos antes de cambiar el estado.

## Próximos pasos

**Empieza con [Fundamentos del piloto](/articles/ai-collaboration-pilot-foundation/)**. Después del proyecto final, revisa el manejo de proveedores, las pruebas de ejecución, los secretos, el despliegue y el acceso de producción antes de elegir otro piloto. Vuelve a [Cursos y guías prácticas (en inglés)](https://simeononsecurity.com/courses-and-playbooks/) para estudios relacionados.

{{< centerbutton href="/articles/ai-collaboration-pilot-foundation/" >}}
  Empieza los fundamentos del piloto
{{< /centerbutton >}}
