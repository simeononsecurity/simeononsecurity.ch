---
title: "Cómo descargar una ISO limpia de Windows e instalarla desde cero"
date: 2023-02-20
lastmod: 2027-01-01
toc: true
draft: false
description: "Aprenda a descargar un archivo ISO de Windows limpio y a instalar Windows desde cero con esta guía paso a paso."
tags: ["Windows 10", "Windows 11", "Archivo ISO", "Instalación limpia", "Herramienta de creación de medios", "USB de arranque", "Soportes de instalación", "BIOS", "Firmware UEFI", "Instalación personalizada", "Clave del producto", "Sistema de 64 bits", "Sistema de 32 bits", "Rufus", "ImgBurn", "CDBurnerXP", "HashCalc", "Utilidad de sumas de comprobación MD5 y SHA", "Tipo de sistema"]
cover: "/img/cover/A_cartoon_image_of_a_person_holding_a_USB_stick.webp"
coverAlt: "Imagen de dibujos animados de una persona que sostiene una memoria USB con el logotipo de Windows y una marca de verificación, de pie frente a una pantalla de ordenador con el logotipo de Windows."
coverCaption: ""
---

**Cómo descargar una ISO limpia de Windows 10 u 11 e instalar Windows desde cero**

Si estás planeando instalar Windows en un ordenador nuevo o quieres hacer una instalación limpia para deshacerte de cualquier problema que estés experimentando, entonces descargar un archivo ISO limpio de Windows es un primer paso esencial. En este artículo, vamos a cubrir los pasos para descargar una ISO limpia de Windows 10 o 11 y le guiará a través del proceso de instalación.

## Parte 1: Descarga de un archivo ISO de Windows limpio

### Paso 1: Compruebe su tipo de sistema

El primer paso para descargar una ISO limpia de Windows es comprobar el tipo de sistema. Debe saber si tiene un sistema de 32 o 64 bits, ya que esto determinará qué archivo ISO debe descargar.

Para comprobar su tipo de sistema en Windows 10, siga estos pasos:

1. Abre el menú Inicio y haz clic en "Configuración".
2. Haz clic en "Sistema".
3. Pulsa en "Acerca de".
4. En "Especificaciones del dispositivo", marque la entrada "Tipo de sistema".

Si tienes un sistema de 32 bits, tendrás que descargar la versión de 32 bits de Windows. Si tienes un sistema de 64 bits, puedes descargar tanto la versión de 32 bits como la de 64 bits, pero te recomendamos la de 64 bits para obtener un mejor rendimiento.

### Paso 2: Descarga la herramienta de creación multimedia

Para descargar una ISO limpia de Windows, utilizaremos la herramienta de creación de medios de Microsoft. Puede descargarla directamente desde el sitio web de Microsoft siguiendo estos pasos:

1. Accede a la página [Microsoft Windows 10 download page](https://www.microsoft.com/en-us/software-download/windows10)
2. Desplázate hasta la sección "Crear medio de instalación de Windows 10" y haz clic en "Descargar herramienta ahora."
3. Guarda el archivo en tu ordenador.

Si desea descargar Windows 11, el proceso es similar. Puede descargar la herramienta de creación de medios desde la página [Microsoft Windows 11 download page](https://www.microsoft.com/en-us/software-download/windows11) y siga los mismos pasos.

### Paso 3: Ejecutar la herramienta de creación de medios.

Una vez que hayas descargado la herramienta de creación de medios, ejecútala en tu ordenador. Se le preguntará si desea actualizar su PC actual o crear medios de instalación. Elige la opción "Crear medios de instalación" y haz clic en "Siguiente".

### Paso 4: Elija su idioma, edición y arquitectura

El siguiente paso es elegir el idioma, la edición y la arquitectura. Puede dejar la opción de idioma establecida en su idioma actual, o elegir un idioma diferente si lo prefiere.

Para la edición, elija la versión de Windows que desea instalar. Podrás elegir entre Windows 10 Home y Windows 10 Pro, o Windows 11 Home y Windows 11 Pro.

Para la arquitectura, seleccione el tipo de sistema que determinó en el paso 1. Si tiene un sistema de 64 bits, le recomendamos que seleccione la versión de 64 bits para obtener un mejor rendimiento.

### Paso 5: Elija su tipo de soporte

El siguiente paso es elegir el tipo de medio. Puede crear una unidad USB de arranque o descargar un archivo ISO.

Si eliges crear una unidad USB de arranque, necesitarás una unidad USB con al menos 8 GB de espacio. La herramienta de creación de medios formateará automáticamente la unidad y copiará los archivos necesarios.

Si decides descargar un archivo ISO, Media Creation Tool descargará el archivo y lo guardará en tu ordenador. A continuación, puedes utilizar una herramienta de terceros para crear una unidad USB de arranque o grabar la ISO en un DVD.

### Paso 6: Descargar el archivo ISO

Si eligió descargar un archivo ISO, Media Creation Tool comenzará a descargar el archivo. Esto puede llevar algún tiempo, dependiendo de la velocidad de su conexión a Internet.

Una vez finalizada la descarga, la herramienta verificará el archivo para asegurarse de que se trata de una ISO limpia.

### Paso 7: Verificar el archivo ISO

Verificar el archivo ISO es un paso esencial para asegurarse de que el archivo descargado está limpio y no ha sido modificado. Para verificar el archivo, puede utilizar una herramienta como [HashCalc](https://www.slavasoft.com/hashcalc/) o [MD5 & SHA Checksum Utility](https://raylin.wordpress.com/downloads/md5-sha-1-checksum-utility/).

Una vez descargada e instalada la herramienta de verificación, ábrala y seleccione el archivo ISO descargado. La herramienta calculará el valor hash del archivo y lo comparará con el valor hash proporcionado por Microsoft en la página de descarga de Windows. Si los valores hash coinciden, el archivo ISO está limpio y puede utilizarse para instalar Windows.

## Parte 2: Instalación de Windows desde una ISO limpia

Una vez que tenga un archivo ISO de Windows limpio, puede utilizarlo para instalar Windows en su ordenador. Estos son los pasos a seguir:

### Paso 1: Crear el medio de instalación

Antes de poder instalar Windows desde el archivo ISO, debe crear un medio de instalación. Puede hacerlo utilizando una unidad USB de arranque o un DVD.

Para crear una unidad USB de arranque, puede utilizar una herramienta como [Rufus](https://rufus.ie/) o [Windows USB/DVD Download Tool](https://www.microsoft.com/en-us/download/windows-usb-dvd-download-tool). Sólo tienes que conectar la unidad USB, abrir la herramienta y seguir las instrucciones para crear la unidad de arranque.

Si prefieres utilizar un DVD, puedes usar una herramienta como [ImgBurn](https://www.imgburn.com/) o [CDBurnerXP](https://cdburnerxp.se/en/home). Inserta el DVD, abre la herramienta y sigue las instrucciones para grabar el archivo ISO en el DVD.

### Paso 2: Arrancar desde el medio de instalación

Una vez creado el medio de instalación, tienes que arrancar el ordenador desde él. Para ello, es posible que tengas que cambiar el orden de arranque en la BIOS de tu ordenador o en el firmware UEFI.

Para entrar en la BIOS o en el firmware UEFI, reinicia el ordenador y pulsa la tecla que aparece en la pantalla. Suele ser F2, F10 o Supr. Una vez que estés en la BIOS o firmware UEFI, busca el menú "Arranque" y cambia el orden de arranque para que tu medio de instalación esté al principio de la lista.

### Paso 3: Instalar Windows

Una vez que tu ordenador haya arrancado desde el medio de instalación, verás la pantalla de instalación de Windows. Sigue las instrucciones para instalar Windows en tu ordenador.

Se le pedirá que seleccione el idioma, la zona horaria y la distribución del teclado. A continuación, se te pedirá que introduzcas la clave de producto. Si no tienes una clave de producto, puedes elegir la opción "No tengo clave de producto" y continuar con la instalación. Puedes activar Windows más tarde, una vez instalado.

A continuación, se te pedirá que selecciones el tipo de instalación. Elige la opción "Personalizada" para realizar una instalación limpia.

A continuación, se le pedirá que seleccione la partición en la que desea instalar Windows. Si está instalando Windows en un equipo nuevo o en un equipo con un disco duro vacío, verá espacio sin asignar. Seleccione el espacio no asignado y haga clic en "Siguiente" para crear una nueva partición e instalar Windows.

Una vez finalizada la instalación, Windows se reiniciará y se le pedirá que configure su cuenta de usuario.

## Comprobaciones actuales para una instalación limpia

Microsoft publica las opciones actuales de descarga de Windows 11 en la [página de descarga de software de Windows 11](https://www.microsoft.com/en-us/software-download/windows11). El 10 de octubre de 2026, la página indica Windows 11 2026 Update, versión 26H2. La [página ISO de Windows 10](https://www.microsoft.com/en-us/software-download/windows10iso) todavía ofrece medios de Windows 10 22H2.

El soporte de Windows 10 terminó el 14 de octubre de 2025. Microsoft ya no ofrece actualizaciones de funciones ni correcciones de seguridad gratuitas para Windows 10. Para una nueva instalación, elige Windows 11 si el equipo cumple sus requisitos. Usa Windows 10 cuando exista una necesidad concreta de compatibilidad y consulta la [guía de fin de soporte de Windows 10](https://support.microsoft.com/en-us/windows/deployment/updates-lifecycle/windows-10-support-has-ended-on-october-14-2025) y la opción Consumer Extended Security Updates (ESU).

| Comprobación | Windows 10 | Windows 11 |
|---|---|---|
| Arquitectura | Medios de 32 o 64 bits, según la CPU | Requiere CPU de 64 bits |
| Firmware | Consulta los requisitos del fabricante del equipo | Compatible con UEFI y Secure Boot |
| Hardware de confianza | Los requisitos de Windows 10 dependen del equipo | Requiere TPM 2.0 |
| Soporte el 10 de octubre de 2026 | Terminado, con opciones ESU limitadas | La página de la versión actual muestra 26H2 |

Antes de borrar el disco, confirma lo siguiente:

1. Haz copias de seguridad de archivos, exportaciones del navegador, claves de recuperación y licencias de aplicaciones. Una instalación personalizada no conserva el Windows anterior cuando eliminas sus particiones.
2. Confirma cuál es el disco de destino y anota su tamaño. Si es posible, desconecta los demás discos para reducir el riesgo de elegir el equivocado.
3. Para Windows 11, confirma firmware UEFI, compatibilidad con Secure Boot, TPM 2.0, al menos 4 GB de memoria y al menos 64 GB de almacenamiento. Consulta los [requisitos de Windows 11](https://learn.microsoft.com/en-us/windows/whats-new/windows-11-requirements).
4. Crea el USB de instalación con medios oficiales de Microsoft. Los sitios de terceros añaden un riesgo para la integridad del origen.
5. Si descargas una ISO directamente, compara su valor SHA-256 con un valor confiable del mismo editor. Ejecuta esto en PowerShell:

```powershell
Get-FileHash .\Win.iso -Algorithm SHA256
```

Las páginas ISO de Microsoft muestran valores SHA-256 después de elegir la edición y el idioma. Compara el valor de la arquitectura, el idioma y la versión exactos que descargaste. El hash demuestra que el archivo coincide con el valor publicado. No demuestra su autenticidad si no existe un valor confiable del editor.

Después de la instalación, instala los controladores de firmware y red del fabricante, ejecuta Windows Update hasta que no aparezcan más actualizaciones, confirma que Microsoft Defender esté activo y habilita BitLocker si la edición y el hardware lo admiten. Guarda la clave de recuperación en otro lugar protegido. Microsoft también explica las opciones de instalación limpia y recuperación en [Reinstalar Windows con medios de instalación](https://support.microsoft.com/en-us/windows/deployment/install-upgrade/reinstall-windows-with-the-installation-media).

### Comprueba UEFI, Secure Boot y TPM

En una instalación existente de Windows, ejecuta `msinfo32`. Comprueba que `BIOS Mode` (modo BIOS) muestre `UEFI` y que `Secure Boot State` (estado de Secure Boot) muestre `On` (activado). Ejecuta `tpm.msc` y confirma que el procesador de seguridad indique la versión 2.0 de la especificación. Microsoft incluye UEFI, capacidad para Secure Boot y TPM 2.0 entre los requisitos mínimos de Windows 11.

Para confirmar por separado la actualización de los certificados, [compruebe los certificados de Arranque seguro de 2023 en Windows 11 (en inglés)](https://simeononsecurity.com/articles/windows-11-secure-boot-2023-certificates/) en Seguridad de Windows o en el Visor de eventos.

Si el firmware usa el modo Legacy o CSM, no cambies esa opción sin una copia de seguridad. El cambio podría impedir que arranque la instalación actual. Para instalar Windows 11 desde cero, elige en el menú de arranque la entrada USB que empieza por `UEFI:`. Si la instalación requiere desactivar Secure Boot temporalmente, sigue las instrucciones del fabricante y vuelve a activarlo al terminar.

### Elige la ruta de instalación

La página de descarga de Windows 11 ofrece Installation Assistant, Media Creation Tool y una ISO x64 con varias ediciones. Elige Media Creation Tool para crear un USB sencillo. Elige la ISO si necesitas guardar el archivo, crear medios con Rufus o conservar una copia para una máquina virtual. La clave de producto o la licencia digital selecciona la edición correspondiente de la ISO con varias ediciones.

La página de Windows 10 ofrece Media Creation Tool y una página de ISO directa. Media Creation Tool de Windows 11 crea medios x64, no Arm64. Usa la opción Arm64 de la página de Windows 11 de Microsoft para un equipo Arm compatible.

Cuando Rufus u otro programa de escritura USB pregunte por el esquema de particiones, elige GPT y UEFI para un sistema Windows 11 moderno. Confirma el USB de destino antes de empezar. El proceso borra la unidad USB seleccionada.

### Activación y edición correspondiente

La activación de Windows requiere una licencia digital o una clave de producto de 25 caracteres. Al reinstalar un equipo con licencia digital, elige `I don't have a product key` (No tengo una clave de producto). Instala la misma edición asociada a la licencia, como Home o Pro. Otra edición requiere su propia licencia válida o clave de producto. Después de la instalación, comprueba la activación en `Settings > System > Activation` en Windows 11 o en `Settings > Update & Security > Activation` en Windows 10. Consulta la guía de Microsoft para [activar Windows](https://support.microsoft.com/en-us/windows/activation/activate-windows).

Windows 11 Home y Windows 11 Pro para uso personal requieren conexión a Internet y una cuenta Microsoft durante la configuración inicial. Prepara el acceso a la cuenta antes de empezar. Un equipo nuevo sin licencia digital necesita una clave de producto válida o la compra de una licencia tras instalarlo.

### Protege el primer arranque

Completa estas comprobaciones antes de instalar las aplicaciones habituales:

1. Ejecuta Windows Update, reinicia y vuelve a comprobar hasta que no aparezcan más actualizaciones.
2. Instala los controladores de firmware, chipset, almacenamiento, gráficos y red del fabricante del equipo o de la placa base.
3. Abre Windows Security. Comprueba Virus & threat protection, Firewall & network protection y App & browser control. Consulta la [guía de seguridad del dispositivo](https://support.microsoft.com/en-us/windows/security/windows-security/device-security-in-the-windows-security-app) de Microsoft.
4. En Device security, confirma el estado de Secure Boot y del procesador de seguridad. Activa Memory integrity después de comprobar si hay controladores incompatibles.
5. Activa Device Encryption o BitLocker cuando la edición y el hardware lo admitan. Device Encryption está disponible en más ediciones, incluidos algunos equipos Windows Home. BitLocker Drive Encryption está disponible en Pro, Enterprise y Education. Guarda la clave de recuperación fuera del equipo y consulta la [guía de claves de recuperación de BitLocker](https://support.microsoft.com/en-us/windows/security/encryption/find-your-bitlocker-recovery-key) para comprobar su ubicación.
6. Usa una cuenta estándar para el trabajo diario si el equipo admite acceso de administrador separado. Reserva el acceso de administrador para instalar software y cambiar el sistema.
7. Instala aplicaciones de fuentes del fabricante o de Microsoft. Quita utilidades del fabricante y extensiones del navegador que no uses. Activa las actualizaciones propias de las aplicaciones cuando estén disponibles.

En equipos administrados, consulta la [documentación de seguridad de Windows](https://learn.microsoft.com/en-us/windows/security/) de Microsoft y aplica la línea base de seguridad adecuada después de probarla con las aplicaciones empresariales.

## Problemas habituales

| Problema | Acción |
|---|---|
| El USB no aparece | Abre el menú de arranque de una sola vez, elige la entrada USB que empieza por `UEFI:` y consulta las instrucciones de firmware del fabricante. |
| Windows 11 rechaza el equipo | Comprueba la CPU, el modo UEFI, Secure Boot, TPM 2.0, la memoria y el almacenamiento. No omitas los requisitos en un equipo que necesite soporte de Microsoft y elegibilidad para actualizaciones. |
| Falla la activación | Conéctate a Internet, inicia sesión con la cuenta vinculada a la licencia digital y confirma que la edición instalada coincida con la licencia. |
| Los valores SHA-256 no coinciden | No uses la ISO. Descárgala otra vez desde la página ISO de Microsoft y compara el valor del idioma, la arquitectura y la versión exactos. |
| Windows no tiene red después de la instalación | Usa otro equipo para descargar el controlador de red del fabricante del equipo o de la placa base e instálalo desde un medio extraíble. |

## Conclusión

Descargar una ISO limpia de Windows e instalarla desde cero puede parecer difícil, pero cualquiera puede hacerlo. Si sigues esta guía, tendrás una instalación limpia de Windows, un sistema activado y un primer arranque más seguro. Usa medios oficiales de Microsoft, comprueba que la licencia coincida con la edición, verifica la ISO y protege la clave de recuperación antes de borrar el disco.
