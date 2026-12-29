---
title: "Dominio de la administración de Active Directory con PowerShell: Guía de instalación y uso"
date: 2023-07-25
lastmod: 2026-12-29
toc: true
draft: false
description: "Instala o comprueba RSAT, diagnostica comandos de Active Directory ausentes y fallos de conexión al dominio y confirma el acceso con una consulta de solo lectura."
genre: ["Tecnología", "Windows", "PowerShell", "Directorio Activo", "Administración", "Scripting", "TI", "Automatización", "Servidor Windows", "Microsoft"]
tags: ["módulo de directorio activo para PowerShell", "módulo de importación active directory en PowerShell", "módulo de directorio activo para Windows PowerShell", "instalación de Active Directory PowerShell", "instalar active directory PowerShell", "PowerShell instalar módulo de directorio activo Windows 10", "instalar directorio activo módulo PowerShell Windows 10", "obtener el módulo PowerShell de active directory", "Administración AD", "Directorio Activo de Windows", "Cmdlets de PowerShell", "recuperar información de AD", "crear objetos AD", "modificar objetos AD", "gestionar la seguridad de AD", "Gestión de usuarios AD", "Gestión de grupos AD", "AD O gestión", "Secuencias de comandos PowerShell", "Administración de Windows Server", "Microsoft PowerShell", "automatizar las tareas de AD", "Instalación del módulo PowerShell", "Guía de administración de AD", "Gestión de Active Directory", "Gestión de la seguridad de AD", "Automatización PowerShell", "Comandos PowerShell de Active Directory", "Referencia de cmdlet PowerShell"]
cover: "/img/cover/An_image_depicting_a_network_of_interconnected.webp"
coverAlt: "Imagen que representa una red de servidores interconectados e iconos de usuario, símbolo de la gestión y automatización de Active Directory."
coverCaption: "Libere el poder de la administración de Active Directory con PowerShell."
---

```console
Get-ADUser : The term 'Get-ADUser' is not recognized ...
Import-Module : The specified module 'ActiveDirectory' was not loaded because no valid module file was found ...
```

El primer error indica que PowerShell no encuentra el comando. Comprueba el módulo, la consola y la conexión al dominio, en ese orden. El error de importación indica que la consola actual no encontró un archivo de módulo válido.

## Instalación del módulo Active Directory para PowerShell

Abre Windows PowerShell 5.1 (`powershell.exe`) en el equipo donde usarás los cmdlets. Si la lista está vacía, falta RSAT o el módulo no está en la ruta de búsqueda de esta consola.

```powershell
Get-Module -ListAvailable -Name ActiveDirectory
```

### Windows 10 y Windows 11 - PowerShell

En Windows 10 y 11 Pro o Enterprise compatibles, comprueba el estado desde Windows PowerShell con privilegios elevados. Si aparece `NotPresent`, sigue las [instrucciones de instalación de RSAT de Microsoft](https://learn.microsoft.com/en-us/windows-server/administration/install-remote-server-administration-tools) para las herramientas de AD DS y AD LDS. El estado esperado después es `Installed`.

```powershell
Get-WindowsCapability -Online -Name Rsat.ActiveDirectory.DS-LDS.Tools~~~~0.0.1.0
```

Ejecuta el comando siguiente solo si falta la característica y luego vuelve a comprobar el estado.

```powershell
Add-WindowsCapability -Online -Name Rsat.ActiveDirectory.DS-LDS.Tools~~~~0.0.1.0
```

### Windows Server

En Windows Server, comprueba la característica desde Windows PowerShell con privilegios elevados. Si falta, sigue las [instrucciones de RSAT para Windows Server](https://learn.microsoft.com/en-us/windows-server/administration/install-remote-server-administration-tools) para instalar la característica de PowerShell para AD.

```powershell
Get-WindowsFeature -Name RSAT-AD-PowerShell
```

Ejecuta el comando siguiente solo si falta la característica y luego vuelve a comprobar el estado.

```powershell
Install-WindowsFeature -Name RSAT-AD-PowerShell
```

### Sistemas desconectados

Para un equipo sin conexión, usa una fuente aprobada de características a petición que coincida con la versión de Windows o una fuente aprobada de características de Windows Server.

## Importar el módulo Active Directory en PowerShell

Importa el módulo y comprueba el comando en la misma consola. Debe aparecer `Get-ADDomain` con origen `ActiveDirectory`. La importación no requiere permisos de administrador local.

```powershell
Import-Module ActiveDirectory
Get-Command Get-ADDomain | Select-Object Name, Source
```

Si funciona en Windows PowerShell 5.1 pero falla en PowerShell 7 (`pwsh.exe`), revisa la [tabla de compatibilidad de módulos de Microsoft](https://learn.microsoft.com/en-us/powershell/windows/module-compatibility) para tu versión de Windows y RSAT. Usa la sesión 5.1 mientras resuelves la diferencia de consola o de ruta del módulo.

## Comprueba la conexión al controlador de dominio

Si el comando existe pero no encuentra un servidor predeterminado con Active Directory Web Services (ADWS), comprueba la red corporativa o VPN, el DNS de AD y TCP 9389 hacia un controlador conocido. Sustituye el nombre de ejemplo. `TcpTestSucceeded : True` confirma la conexión TCP. La consulta aún requiere credenciales válidas y acceso de lectura.

```powershell
Test-NetConnection -ComputerName dc01.example.com -Port 9389
```

## Uso del módulo Active Directory para PowerShell

Usa una cuenta de dominio con los permisos necesarios. La referencia de Microsoft también cubre la creación y modificación de objetos y la pertenencia a grupos.

### Recuperación de información de Active Directory

Para administrar eficazmente un entorno de Active Directory (AD), es crucial recuperar información sobre varios objetos de AD, como usuarios, grupos y unidades organizativas (OU). PowerShell proporciona potentes cmdlets que simplifican el proceso de recuperación.

- [**Get-ADUser**](https://learn.microsoft.com/en-us/powershell/module/activedirectory/get-aduser?view=windowsserver2022-ps) Este cmdlet le permite recuperar información detallada sobre los usuarios de AD. Puede obtener atributos como nombre de usuario, nombre para mostrar, dirección de correo electrónico y más. Por ejemplo, para recuperar todos los usuarios cuyos nombres de usuario empiecen por "johndoe", puede ejecutar el siguiente comando:

  ```powershell
  Get-ADUser -Filter 'SamAccountName -like "johndoe*"'
  ```

  Este comando devolverá una lista de objetos de usuario que coincidan con el filtro especificado.

- [**Get-ADGroup**](https://learn.microsoft.com/en-us/powershell/module/activedirectory/get-adgroup?view=windowsserver2022-ps) Con el cmdlet Get-ADGroup, puede obtener información sobre los grupos de AD. Proporciona acceso a detalles como el nombre del grupo, miembros, descripción y más. Por ejemplo, para recuperar todos los grupos de seguridad en el entorno de AD, puede ejecutar el siguiente comando:

  ```powershell
  Get-ADGroup -Filter 'GroupCategory -eq "Security"'
  ```

  Esto proporcionará una lista de grupos de seguridad en el Directorio Activo.

- [**Get-ADOrganizationalUnit**](https://learn.microsoft.com/en-us/powershell/module/activedirectory/get-adorganizationalunit?view=windowsserver2022-ps) El cmdlet Get-ADOrganizationalUnit se utiliza para recuperar información sobre las OU de AD. Permite acceder a propiedades como el nombre de la OU, la descripción, la OU padre, etc. Para obtener todas las OUs del dominio, puede utilizar el siguiente comando:

  ```powershell
  Get-ADOrganizationalUnit -Filter *
  ```

  Ejecutando este comando se mostrará una lista de todas las OUs en el Directorio Activo.

Utilizando estos potentes cmdlets, puede recuperar fácilmente información específica sobre usuarios, grupos y OUs de AD, permitiendo una administración y gestión eficientes de su entorno de Active Directory.


Estos cmdlets permiten recuperar atributos específicos, filtrar resultados y realizar consultas avanzadas para obtener la información deseada.

## Referencias

- [ActiveDirectory](https://learn.microsoft.com/en-us/powershell/module/activedirectory/)

## Confirma el acceso con una consulta de solo lectura

Ejecuta [Get-ADDomain](https://learn.microsoft.com/en-us/powershell/module/activedirectory/get-addomain) con una cuenta que pueda leer el dominio. Sustituye `example.com` por el nombre DNS del dominio y `dc01.example.com` por el de tu controlador de dominio. Los dos valores de ejemplo reflejarán tu dominio. Esta consulta comprueba el acceso al directorio mediante el propio dominio.

```powershell
Get-ADDomain -Identity 'example.com' -Server 'dc01.example.com' | Select-Object DNSRoot, NetBIOSName
```

```text
DNSRoot      NetBIOSName
-------      -----------
example.com  EXAMPLE
```
