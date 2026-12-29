---
title: "Windows Server 2019 frente a 2022 y cuándo evaluar 2025"
date: 2023-02-08
lastmod: 2026-12-29
toc: true
draft: false
description: "Compare Windows Server 2022 y Server 2019 en materia de seguridad, administración, automatización, rendimiento y planificación de la actualización."
tags: ["Windows Server 2022", "Actualización", "Empresas", "Seguridad", "Gestión", "Automatización", "Rendimiento", "Escalabilidad", "Windows Server 2019"]
cover: "/img/cover/An_image_of_a_server_room_with_rows_of_servers_running.webp"
coverAlt: "Imagen de una sala de servidores con filas de servidores con Windows Server 2022. Los servidores deben estar ordenados y bien iluminados, lo que sugiere una infraestructura de TI bien mantenida y eficiente."
coverCaption: ""
---
## Introducción

A medida que la tecnología evoluciona, también lo hace el software que utilizamos para dirigir nuestras empresas. Microsoft Windows Server mantiene cargas empresariales en varias versiones con soporte. Compara 2019 y 2022 en seguridad, administración y capacidad antes de elegir 2022 o 2025 para la actualización.

## Elige entre 2019, 2022 y 2025

| Decisión | Cuándo conviene | Fin del soporte extendido de Microsoft |
| --- | --- | --- |
| Mantener [2019](https://learn.microsoft.com/en-us/lifecycle/products/windows-server-2019) | Una aplicación o un controlador imprescindible impide cambiar. Sigue aplicando parches y fija una fecha de migración. | 9 de enero de 2029 |
| Pasar a [2022](https://learn.microsoft.com/en-us/lifecycle/products/windows-server-2022) | El proveedor admite 2022 y aún no certifica 2025. | 14 de octubre de 2031 |
| Evaluar [2025](https://learn.microsoft.com/en-us/lifecycle/products/windows-server-2025) | La carga, el hardware y el proveedor son compatibles o planeas un despliegue nuevo. | 14 de noviembre de 2034 |

[Fechas de mantenimiento de Windows Server publicadas por Microsoft](https://learn.microsoft.com/en-us/windows/release-health/windows-server-release-info#windows-server-major-versions-by-servicing-option)

__________________________________________________________________________________

### Funciones de seguridad mejoradas

Una de las razones clave para actualizar a Windows Server 2022 son sus características de seguridad mejoradas. Las [máquinas virtuales blindadas](https://learn.microsoft.com/en-us/windows-server/security/guarded-fabric-shielded-vm/guarded-fabric-and-shielded-vms) ya existen en Server 2019. Para contenedores Windows, Server 2022 añade autenticación con cuentas de servicio administradas de grupo (gMSA) en hosts ajenos al dominio mediante una identidad portátil.

Windows Server 2022 habilita TLS 1.3 por defecto en la capa de protocolo. Las aplicaciones también deben admitirlo. La protección de núcleo seguro depende del hardware, firmware, controladores y configuración compatibles. Consulta [las novedades de Windows Server 2022](https://learn.microsoft.com/en-us/windows-server/get-started/whats-new-in-windows-server-2022).

[Microsoft Defender para punto de conexión](https://learn.microsoft.com/en-us/defender-endpoint/onboard-server), antes Defender ATP, ofrece detección y respuesta a amenazas tanto en 2019 como en 2022. Incorpora al servicio los servidores aptos.

__________________________________________________________________________________

### Gestión y automatización mejoradas

La consola central [Windows Admin Center](https://learn.microsoft.com/en-us/windows-server/manage/windows-admin-center/plan/installation-options) también administra Server 2019. Esta plataforma facilita a los administradores la gestión y supervisión de sus servidores, así como la realización de tareas comunes como la creación y despliegue de máquinas virtuales. En Server 2022 muestra el estado del núcleo seguro y permite habilitar las funciones compatibles.

Automatiza las actualizaciones y las copias de seguridad en cualquiera de las versiones para reducir el trabajo manual y mantener la coherencia. Esta automatización mejorada puede ahorrar tiempo y dinero a las empresas, ya que reduce la necesidad de intervención manual y garantiza que las tareas críticas se realicen de forma coherente y eficiente. Ensaya las tareas de actualización, copia y restauración en la versión de destino.

__________________________________________________________________________________

### Rendimiento y escalabilidad mejorados

Microsoft indica un máximo de 48 TB de memoria y 2048 núcleos lógicos en hardware compatible con Server 2022. Son límites del servidor físico. Mide el rendimiento y la latencia de tu carga antes de dar por hecha una mejora.

Para VM grandes, Microsoft indica hasta 240 procesadores virtuales por VM de generación 2 en Hyper-V con Server 2019 y hasta 1024 en Server 2022. Ambos admiten hasta 1024 VM en ejecución por servidor. Revisa los [límites de Hyper-V](https://learn.microsoft.com/en-us/windows-server/virtualization/hyper-v/maximum-scale-limits) y del sistema invitado antes de dimensionar el host.

__________________________________________________________________________________

## Comprueba la ruta según el rol y el despliegue

En un servidor sin clúster, Microsoft admite actualizaciones directas in situ de 2019 a 2022 o 2025 con medios de instalación. Comprueba el rol, la edición, el tipo de instalación y el idioma en la [matriz de actualización](https://learn.microsoft.com/en-us/windows-server/get-started/install-upgrade-migrate).

Un clúster de conmutación por error solo avanza una versión en cada actualización gradual del sistema: de 2019 a 2022 y después a 2025. Busca el procedimiento aplicable en la [matriz de roles y características](https://learn.microsoft.com/en-us/windows-server/get-started/upgrade-migrate-roles-features). Usa la actualización gradual solo para cargas aptas, como Hyper-V en clúster o el servidor de archivos de escalabilidad horizontal. Para clústeres de conmutación por error en Azure Local, usa Lifecycle Manager.

La matriz de roles admite tanto la actualización in situ como la migración para el servidor DNS, el servidor DHCP y el servidor web (IIS). Elige la migración si necesitas mover el rol a otro host.

En Active Directory Domain Services, Microsoft prefiere [agregar un controlador de dominio nuevo y degradar el anterior](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/deploy/upgrade-domain-controllers). Para una VM de Azure, sigue el [procedimiento de actualización de VM de Azure](https://learn.microsoft.com/en-us/azure/virtual-machines/windows-in-place-upgrade) y comprueba el requisito de discos administrados.

## Conclusión

Server 2022 incorpora funciones de seguridad, administración y capacidad para las cargas que las necesitan. Compáralas con el soporte de tus aplicaciones y prepara la recuperación.

Evalúa primero 2025 si tu carga es compatible. Usa 2022 si la compatibilidad lo exige y asigna una fecha límite a cada excepción de 2019. Antes de programar el cambio, verifica la ruta, prueba una restauración y documenta los criterios de reversión.
