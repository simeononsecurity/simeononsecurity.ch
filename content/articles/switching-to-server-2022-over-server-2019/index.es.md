---
title: "Windows Server 2019 frente a 2022 y cuándo evaluar 2025"
date: 2023-02-08
lastmod: 2026-12-29
toc: true
draft: false
description: "Compara Windows Server 2019 y 2022, revisa las fechas de soporte y elige una actualización o migración compatible con tu carga de trabajo."
tags: ["Windows Server 2022", "Actualización", "Empresas", "Seguridad", "Gestión", "Automatización", "Rendimiento", "Escalabilidad", "Windows Server 2019"]
cover: "/img/cover/An_image_of_a_server_room_with_rows_of_servers_running.webp"
coverAlt: "Imagen de una sala de servidores con filas de servidores con Windows Server 2022. Los servidores deben estar ordenados y bien iluminados, lo que sugiere una infraestructura de TI bien mantenida y eficiente."
coverCaption: ""
---

## Introducción

Elige una versión para cada carga de trabajo. Conserva Windows Server 2019 temporalmente si una dependencia documentada impide actualizar. Pasa a 2022 si tu proveedor lo admite y aún no certifica 2025. Evalúa primero 2025 en despliegues nuevos o cargas con compatibilidad confirmada.

## Elige entre 2019, 2022 y 2025

| Decisión | Cuándo conviene | Fin del soporte extendido de Microsoft |
| --- | --- | --- |
| Mantener [2019](https://learn.microsoft.com/en-us/lifecycle/products/windows-server-2019) | Una aplicación o un controlador imprescindible impide cambiar. Sigue aplicando parches y fija una fecha de migración. | 9 de enero de 2029 |
| Pasar a [2022](https://learn.microsoft.com/en-us/lifecycle/products/windows-server-2022) | El proveedor admite 2022 y aún no certifica 2025. | 14 de octubre de 2031 |
| Evaluar [2025](https://learn.microsoft.com/en-us/lifecycle/products/windows-server-2025) | La carga, el hardware y el proveedor son compatibles o planeas un despliegue nuevo. | 14 de noviembre de 2034 |

[Fechas de mantenimiento de Windows Server publicadas por Microsoft](https://learn.microsoft.com/en-us/windows/release-health/windows-server-release-info#windows-server-major-versions-by-servicing-option)

## Funciones de seguridad mejoradas

Windows Server 2022 habilita TLS 1.3 por defecto en la capa de protocolo. Las aplicaciones también deben admitirlo. La protección de núcleo seguro depende del hardware, firmware, controladores y configuración compatibles. Consulta [las novedades de Windows Server 2022](https://learn.microsoft.com/en-us/windows-server/get-started/whats-new-in-windows-server-2022).

## Gestión y automatización mejoradas

Windows Admin Center también administra Server 2019. Para Server 2022, Microsoft agregó controles para revisar y activar las funciones de núcleo seguro disponibles. Prueba en la versión de destino la automatización de actualizaciones, copias y restauración.

## Rendimiento y escalabilidad mejorados

Microsoft indica un máximo de 48 TB de memoria y 2048 núcleos lógicos en hardware compatible con Server 2022. Son límites del servidor físico. Mide el rendimiento y la latencia de tu carga antes de dar por hecha una mejora.

## Comprueba la ruta según el rol y el despliegue

En un servidor sin clúster, Microsoft admite actualizaciones directas in situ de 2019 a 2022 o 2025 con medios de instalación. Comprueba el rol, la edición, el tipo de instalación y el idioma en la [matriz de actualización](https://learn.microsoft.com/en-us/windows-server/get-started/install-upgrade-migrate).

Un clúster de conmutación por error solo avanza una versión en cada actualización gradual del sistema: de 2019 a 2022 y después a 2025. Busca el procedimiento aplicable en la [matriz de roles y características](https://learn.microsoft.com/en-us/windows-server/get-started/upgrade-migrate-roles-features). Usa la actualización gradual solo para cargas aptas, como Hyper-V en clúster o el servidor de archivos de escalabilidad horizontal. Para clústeres de conmutación por error en Azure Local, usa Lifecycle Manager.

La matriz de roles admite tanto la actualización in situ como la migración para el servidor DNS, el servidor DHCP y el servidor web (IIS). Elige la migración si necesitas mover el rol a otro host.

En Active Directory Domain Services, Microsoft prefiere [agregar un controlador de dominio nuevo y degradar el anterior](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/deploy/upgrade-domain-controllers). Para una VM de Azure, sigue el [procedimiento de actualización de VM de Azure](https://learn.microsoft.com/en-us/azure/virtual-machines/windows-in-place-upgrade) y comprueba el requisito de discos administrados.

## Conclusión

Evalúa primero 2025 si tu carga es compatible. Usa 2022 si la compatibilidad lo exige y asigna una fecha límite a cada excepción de 2019. Antes de programar el cambio, verifica la ruta, prueba una restauración y documenta los criterios de reversión.
