---
title: "Fin del soporte de Dev Home y configuración de Dev Drive en Windows 11"
date: 2023-06-15
lastmod: 2026-12-31
toc: true
draft: false
description: "Microsoft dejó de dar soporte a Dev Home en mayo de 2025. Crea una unidad de desarrollo en Configuración de Windows 11."
tags: ["Inicio Dev", "Dev Drive", "Desarrollo Windows", "flujo de trabajo de desarrollo", "widgets personalizables", "configuración de la máquina", "Integración en GitHub", "almacenamiento optimizado", "Desarrolladores de Windows", "flujo de trabajo optimizado", "gestión de códigos", "seguimiento del proyecto", "optimización del almacenamiento", "herramientas de desarrollo", "productividad de los desarrolladores", "Entorno Windows", "Formato de volumen ReFS", "optimización del rendimiento", "rendimiento del sistema de archivos", "Repositorios de GitHub", "solución de almacenamiento", "Windows 11", "gestión del almacenamiento", "colaboración eficaz", "activos de desarrollo", "herramientas de productividad", "Documentos de desarrollo de Windows", "eficacia del desarrollo", "optimización del flujo de trabajo", "Entorno de desarrollo Windows"]
cover: "/img/cover/A_cartoon_illustration_depicting_a_developer_working.webp"
coverAlt: "Ilustración de un desarrollador trabajando frente a un ordenador."
coverCaption: ""
---

Microsoft dejó de dar soporte a Dev Home en mayo de 2025. Dev Drive sigue disponible en Windows 11. Puedes crear una unidad de desarrollo desde **Configuración de Windows** sin instalar Dev Home.

{{< section-alias "dev-drive-almacenamiento-mejorado-para-desarrolladores-de-windows" "características-principales-de-dev-drive" >}}

## Configurar Dev Drive en Windows 11

Dev Drive es un volumen de almacenamiento basado en el sistema de archivos resistente (ReFS), optimizado para tareas de desarrollo. Necesitas Windows 11 con la compilación 22621.2338 o posterior, permisos de administrador local y al menos 50 GB de espacio libre en disco. Microsoft establece un mínimo de 8 GB de memoria y recomienda 16 GB.

1. Abre **Configuración** > **Sistema** > **Almacenamiento** > **Configuración de almacenamiento avanzada** > **Discos y volúmenes**. Selecciona **Crear unidad de desarrollo**.
2. Selecciona **Crear un nuevo VHD** para configurar un disco duro virtual sin cambiar el tamaño de ninguna partición. Escribe un nombre, elige una carpeta dentro de tu perfil de usuario y asigna una capacidad de al menos 50 GB. Microsoft recomienda **VHDX** y **Expansión dinámica**. Sigue los pasos restantes para crear el volumen.
3. Abre **Este equipo** en el Explorador de archivos y comprueba que aparece la unidad nueva. Úsala para repositorios de código, cachés de paquetes y archivos de compilación. Mantén las aplicaciones, como el editor, en su unidad habitual.

Si prefieres usar una partición física, elige **Cambiar el tamaño de un volumen existente** para liberar espacio o elige la opción para usar espacio sin asignar en el disco si aparece. Necesitas al menos 50 GB de espacio sin asignar. Haz una copia de seguridad antes de cambiar el tamaño. Indica la etiqueta, la letra de unidad y el tamaño del volumen nuevo. Windows identifica el volumen como unidad de desarrollo al formatearlo. Windows no admite la conversión directa de un volumen existente. Volver a formatear un volumen borra su contenido.

Si no aparece **Crear unidad de desarrollo**, busca actualizaciones de Windows y reinicia el equipo. Si tu organización administra el equipo, pregunta al administrador si la directiva permite usar Dev Drive.

{{< section-alias "dev-home-el-centro-de-control-para-desarrolladores-de-windows" "características-principales-de-dev-home" >}}

## Para qué servía Dev Home

Dev Home era un panel para desarrolladores de Windows. Sus widgets mostraban datos de CPU, GPU, memoria y red, además de actividad de GitHub. Sus herramientas de configuración permitían instalar aplicaciones, clonar repositorios, aplicar una configuración de WinGet y crear una unidad de desarrollo. El [vídeo de lanzamiento de 2023](https://www.youtube.com/watch?v=bC-60KNgLuE) presenta la antigua aplicación Dev Home.

{{< youtube id="bC-60KNgLuE" >}}

{{< section-alias "conclusión" >}}

## Referencias

- [Microsoft Learn: documentación archivada de Dev Home](https://learn.microsoft.com/en-us/previous-versions/windows/dev-home/setup)
- [Microsoft Learn: configurar una unidad de desarrollo en Windows 11](https://learn.microsoft.com/en-us/windows/dev-drive/)
