---
title: "Dominio de la administración de Active Directory con PowerShell: Guía de instalación y uso"
date: 2023-07-25
lastmod: 2026-12-29
toc: true
draft: false
description: "Descubra cómo instalar y utilizar eficazmente el módulo Active Directory para PowerShell con el fin de agilizar las tareas de administración de Active Directory de Windows."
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

Abre Windows PowerShell 5.1 (`powershell.exe`) en el equipo donde usarás los cmdlets. Si la lista está vacía, falta RSAT o el módulo no está en la ruta de búsqueda de esta consola.

```powershell
Get-Module -ListAvailable -Name ActiveDirectory
```

Si el módulo falta, sigue los pasos de instalación correspondientes antes de importarlo.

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

## Introducción

En el panorama digital actual, la administración y el mantenimiento de cuentas de usuario, grupos de seguridad y otros recursos en un entorno de Active Directory (AD) de Windows requieren procesos eficientes y optimizados. PowerShell, un potente lenguaje de scripting desarrollado por Microsoft, ofrece el módulo **Active Directory** para facilitar las tareas de administración de AD. Este módulo proporciona una amplia gama de cmdlets que permiten a los administradores automatizar diversas operaciones y gestionar AD de forma eficaz. En este artículo, exploraremos la instalación y el uso del módulo Active Directory para PowerShell.

## Instalación del módulo Active Directory para PowerShell

Para empezar a utilizar el módulo Active Directory para PowerShell, debe asegurarse de que está instalado en su sistema. El proceso de instalación puede variar en función del sistema operativo. Estos son los pasos para instalar el módulo en **Windows 10**, **Windows 11** y **Windows Server**:

### Windows 10 y Windows 11 - PowerShell

En Windows 10 y 11 Pro o Enterprise compatibles, comprueba el estado desde Windows PowerShell con privilegios elevados. Si aparece `NotPresent`, sigue las [instrucciones de instalación de RSAT de Microsoft](https://learn.microsoft.com/en-us/windows-server/administration/install-remote-server-administration-tools) para las herramientas de AD DS y AD LDS. El estado esperado después es `Installed`.

```powershell
Get-WindowsCapability -Online -Name Rsat.ActiveDirectory.DS-LDS.Tools~~~~0.0.1.0
```

Ejecuta el comando siguiente solo si falta la característica y luego vuelve a comprobar el estado.

1. Abra **Windows PowerShell** con privilegios de administrador.
2. Ejecute el siguiente comando para instalar el módulo:

```powershell
Add-WindowsCapability -Name Rsat.ActiveDirectory.DS-LDS.Tools~~~~0.0.1.0 -Online
```

1. Espere a que finalice la instalación. Una vez finalizada, puede empezar a utilizar el módulo Active Directory.

### Windows Server

En Windows Server, comprueba la característica desde Windows PowerShell con privilegios elevados. Si falta, sigue las [instrucciones de RSAT para Windows Server](https://learn.microsoft.com/en-us/windows-server/administration/install-remote-server-administration-tools) para instalar la característica de PowerShell para AD.

```powershell
Get-WindowsFeature -Name RSAT-AD-PowerShell
```

Ejecuta el comando siguiente solo si falta la característica y luego vuelve a comprobar el estado.

1. Abra **Windows PowerShell** con privilegios de administrador.
2. Ejecute el siguiente comando para instalar el módulo:

```powershell
Install-WindowsFeature -Name "RSAT-AD-PowerShell" -IncludeAllSubFeature
```

3. Espere a que finalice la instalación. Una vez finalizada, puede empezar a utilizar el módulo Active Directory.

### Sistemas desconectados

Para un equipo sin conexión, usa una fuente aprobada de características a petición que coincida con la versión de Windows o una fuente aprobada de características de Windows Server.

Revisa el script opcional de la comunidad y úsalo solo si tu organización lo aprueba:
- [Offine-PS-ActiveDirectory-Install](https://github.com/simeononsecurity/Offine-PS-ActiveDirectory-Install)

## Importar el módulo Active Directory en PowerShell

Antes de poder utilizar el módulo Active Directory en PowerShell, es necesario importarlo a la sesión actual. Siga estos pasos para importar el módulo:

1. Abre una sesión normal de **Windows PowerShell** después de instalar RSAT.
2. Ejecute el siguiente comando para importar el módulo:

```powershell
Import-Module ActiveDirectory
```

3. El módulo Active Directory se importará y ahora podrá acceder a sus cmdlets y funciones.

## Uso del módulo Active Directory para PowerShell

Con el módulo Active Directory importado, puede aprovechar su rico conjunto de cmdlets para realizar varias tareas administrativas. Exploremos algunos cmdlets de uso común y sus funcionalidades:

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

Usa un dominio de laboratorio autorizado y una cuenta delegada con los permisos mínimos necesarios. Usa identidades de prueba existentes y una OU principal de pruebas. Los ejemplos de escritura simulan el cambio con `-WhatIf`. Quita el parámetro de un comando concreto solo tras confirmar el destino y obtener autorización para el cambio. El usuario nuevo se crea deshabilitado. Sustituye los nombres y rutas de ejemplo por valores del laboratorio.

### Creación y gestión de objetos de Active Directory

Al trabajar con Active Directory (AD), el módulo Active Directory en PowerShell ofrece poderosos cmdlets para crear y administrar objetos AD. Exploremos algunos cmdlets esenciales para crear usuarios, grupos y unidades organizativas (OU) de AD.

- [**New-ADUser**](https://learn.microsoft.com/en-us/powershell/module/activedirectory/new-aduser?view=windowsserver2022-ps) Este cmdlet le permite crear un nuevo usuario AD. Puede especificar atributos como el nombre de usuario, la contraseña, la dirección de correo electrónico, etc. Por ejemplo, para crear un nuevo usuario con el nombre de usuario "john.doe" y el nombre para mostrar "John Doe", puede utilizar el siguiente comando:

  ```powershell
  New-ADUser -SamAccountName "john.doe" -Name "John Doe" -Enabled $false -WhatIf
  ```

  Este comando creará un nuevo usuario en el Directorio Activo.

- [**New-ADGroup**](https://learn.microsoft.com/en-us/powershell/module/activedirectory/new-adgroup?view=windowsserver2022-ps) El cmdlet New-ADGroup permite crear un nuevo grupo AD. Puede establecer propiedades como el nombre del grupo, la descripción, el ámbito del grupo, etc. Para crear un nuevo grupo llamado "Marketing" con una descripción, puede ejecutar el siguiente comando:

  ```powershell
  New-ADGroup -Name "Marketing" -GroupScope Global -Description "Marketing Team" -WhatIf
  ```

  Este comando creará un nuevo grupo en el Directorio Activo.

- [**New-ADOrganizationalUnit**](https://learn.microsoft.com/en-us/powershell/module/activedirectory/new-adorganizationalunit?view=windowsserver2022-ps) Con el cmdlet New-ADOrganizationalUnit, puede crear una nueva OU de AD. Puede especificar propiedades como el nombre de la OU, la OU padre y más. Por ejemplo, para crear una nueva OU llamada "Ventas" bajo la OU "Departamentos", puede ejecutar el siguiente comando:

  ```powershell
  New-ADOrganizationalUnit -Name "Sales" -Path "OU=Departments,DC=contoso,DC=com" -WhatIf
  ```

  Este comando creará una nueva OU en la jerarquía de Active Directory.

Aprovechando estos cmdlets, puede crear fácilmente nuevos usuarios, grupos y OUs de AD con las propiedades y configuraciones deseadas, permitiendo una gestión eficiente de su entorno de Active Directory.


### Modificación de objetos de Active Directory

Cuando se trata de modificar las propiedades y atributos de objetos existentes de Active Directory (AD), el módulo de Active Directory en PowerShell proporciona varios cmdlets útiles. Exploremos estos cmdlets para modificar usuarios, grupos y unidades organizativas (OU) de AD.

- [**Set-ADUser**](https://learn.microsoft.com/en-us/powershell/module/activedirectory/set-aduser?view=windowsserver2022-ps) El cmdlet Set-ADUser permite modificar las propiedades de un usuario de AD. Puede actualizar atributos como el nombre para mostrar, la dirección de correo electrónico o el número de teléfono, entre otros. Por ejemplo, para cambiar el número de teléfono de un usuario con el nombre de usuario "john.doe", puede utilizar el siguiente comando:

  ```powershell
  Set-ADUser -Identity "john.doe" -PhoneNumber "123456789" -WhatIf
  ```

  Este comando modificará el número de teléfono del usuario especificado en el Directorio Activo.

- [**Set-ADGroup**](https://learn.microsoft.com/en-us/powershell/module/activedirectory/set-adgroup?view=windowsserver2022-ps) Con el cmdlet Set-ADGroup, puede modificar las propiedades de un grupo de AD. Puede actualizar atributos como la descripción del grupo, la pertenencia, el ámbito del grupo, etc. Para cambiar la descripción de un grupo denominado "Marketing" a "Equipo de Marketing", puede ejecutar el siguiente comando:

  ```powershell
  Set-ADGroup -Identity "Marketing" -Description "Marketing Team" -WhatIf
  ```

  Este comando actualizará la descripción del grupo especificado en el Directorio Activo.

- [**Set-ADOrganizationalUnit**](https://learn.microsoft.com/en-us/powershell/module/activedirectory/set-adorganizationalunit?view=windowsserver2022-ps) El cmdlet Set-ADOrganizationalUnit permite modificar las propiedades de una OU de AD. Puede cambiar atributos como el nombre de la OU, la descripción, etc. Por ejemplo, para modificar la descripción de una OU llamada "Ventas" a "Departamento de Ventas", puede ejecutar el siguiente comando:

  ```powershell
  Set-ADOrganizationalUnit -Identity "OU=Sales,OU=Departments,DC=contoso,DC=com" -Description "Sales Department" -WhatIf
  ```

  Este comando actualizará la descripción de la OU especificada en la jerarquía de Active Directory.

Utilizando estos cmdlets, puede modificar fácilmente las propiedades y atributos de los objetos de AD, realizando las actualizaciones y ajustes necesarios para satisfacer los requisitos de su organización.


### Gestión de la seguridad de Active Directory

Además de gestionar y administrar objetos de Active Directory (AD), el módulo Active Directory de PowerShell proporciona cmdlets específicamente diseñados para gestionar aspectos de AD relacionados con la seguridad. Estos cmdlets permiten a los administradores gestionar eficazmente el acceso de usuarios, la pertenencia a grupos y las tareas relacionadas con contraseñas dentro del entorno AD.

Éstos son algunos de los cmdlets relacionados con la seguridad más utilizados:

- [**Add-ADGroupMember**](https://learn.microsoft.com/en-us/powershell/module/activedirectory/add-adgroupmember?view=windowsserver2022-ps) Este cmdlet le permite añadir miembros a un grupo AD. Especificando el grupo AD y las cuentas de usuario o grupos que desea añadir, puede gestionar fácilmente el control de acceso. Por ejemplo, para añadir un usuario llamado "JohnDoe" al grupo "Managers", puede utilizar el siguiente comando:

  ```powershell
  Add-ADGroupMember -Identity "Managers" -Members "JohnDoe" -WhatIf
  ```

- [**Remove-ADGroupMember**](https://learn.microsoft.com/en-us/powershell/module/activedirectory/remove-adgroupmember?view=windowsserver2022-ps) Con este cmdlet, puede eliminar miembros de un grupo de AD. Especificando el grupo de AD y las cuentas de usuario o grupos que desea eliminar, puede gestionar eficazmente la pertenencia a grupos. Por ejemplo, para eliminar un usuario llamado "JaneSmith" del grupo "Desarrolladores", puede utilizar el siguiente comando:

  ```powershell
  Remove-ADGroupMember -Identity "Developers" -Members "JaneSmith" -WhatIf
  ```

- [**Set-ADAccountPassword**](https://learn.microsoft.com/en-us/powershell/module/activedirectory/set-adaccountpassword?view=windowsserver2022-ps) Este cmdlet le permite establecer la contraseña de un usuario de AD. Al especificar la cuenta de usuario y proporcionar una nueva contraseña, puede aplicar políticas de contraseñas y garantizar una autenticación de usuario segura. A continuación se muestra un ejemplo de configuración de una nueva contraseña para un usuario llamado "AmyJohnson":

  ```powershell
  Set-ADAccountPassword -Identity "AmyJohnson" -Reset -NewPassword (Read-Host -AsSecureString) -WhatIf
  ```

Utilizando estos cmdlets relacionados con la seguridad, los administradores pueden gestionar eficazmente el acceso de los usuarios, la pertenencia a grupos y las políticas de contraseñas en el entorno de Active Directory.

## Ejemplo de script de módulo de Active Directory para PowerShell

El script simula cada ejemplo por separado. Los ejemplos posteriores necesitan objetos de prueba existentes porque la simulación no crea objetos. Prueba un comando cada vez.

```powershell
# Importar el módulo Active Directory
Import-Module ActiveDirectory

# Obtener información de Active Directory
Get-ADUser -Filter 'SamAccountName -like "johndoe*"'
Get-ADGroup -Filter 'GroupCategory -eq "Security"'
Get-ADOrganizationalUnit -Filter *

# Crear un usuario nuevo de Active Directory
New-ADUser -SamAccountName "john.doe" -Name "John Doe" -Enabled $false -WhatIf

# Crear un grupo nuevo de Active Directory
New-ADGroup -Name "Marketing" -GroupScope Global -Description "Marketing Team" -WhatIf

# Crear una unidad organizativa nueva de Active Directory
New-ADOrganizationalUnit -Name "Sales" -Path "OU=Departments,DC=contoso,DC=com" -WhatIf

# Modificar objetos de Active Directory
Set-ADUser -Identity "john.doe" -PhoneNumber "123456789" -WhatIf
Set-ADGroup -Identity "Marketing" -Description "Marketing Team" -WhatIf
Set-ADOrganizationalUnit -Identity "OU=Sales,OU=Departments,DC=contoso,DC=com" -Description "Sales Department" -WhatIf

# Administrar la seguridad de Active Directory
Add-ADGroupMember -Identity "Managers" -Members "JohnDoe" -WhatIf
Remove-ADGroupMember -Identity "Developers" -Members "JaneSmith" -WhatIf
Set-ADAccountPassword -Identity "AmyJohnson" -Reset -NewPassword (Read-Host -AsSecureString) -WhatIf
```

## Comprobaciones actuales de RSAT y PowerShell

Microsoft distribuye ahora el módulo de Active Directory mediante las herramientas de administración remota del servidor (RSAT). En las ediciones cliente de Windows compatibles, instale la característica a petición desde una sesión de PowerShell con privilegios elevados:

```powershell
Get-WindowsCapability -Online | Where-Object Name -like 'Rsat.ActiveDirectory.DS-LDS.Tools*'
Add-WindowsCapability -Online -Name Rsat.ActiveDirectory.DS-LDS.Tools~~~~0.0.1.0
```

En Windows Server, utilice el flujo de instalación de características de servidor documentado por Microsoft:

```powershell
Install-WindowsFeature -Name RSAT-AD-PowerShell
```

Compruebe el módulo antes de ejecutar comandos administrativos:

```powershell
Get-Module -ListAvailable -Name ActiveDirectory
Import-Module ActiveDirectory
Get-Command -Module ActiveDirectory
```

La [referencia del módulo ActiveDirectory](https://learn.microsoft.com/en-us/powershell/module/activedirectory/) indica que RSAT proporciona el módulo y enumera los cmdlets disponibles. Utilice la versión que corresponda al sistema operativo del host. PowerShell 7 requiere tener en cuenta la compatibilidad, así que pruebe el módulo en una estación de trabajo que no sea de producción antes de cambiar un flujo administrativo establecido.

Como recomendación operativa, use `-WhatIf` cuando el cmdlet lo admita, limite las consultas con `-Server` cuando importe un controlador de dominio concreto y solicite solo los permisos necesarios para la tarea. PowerShell documenta `-WhatIf` en sus [parámetros comunes](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_commonparameters). Evite guardar contraseñas en el historial de comandos o en scripts. Prefiera el aviso seguro de [Get-Credential](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.security/get-credential), un almacén de secretos protegido o una cuenta de servicio delegada con un proceso de rotación documentado.

## Conclusión

En conclusión, el módulo **Active Directory para PowerShell** es una potente herramienta que permite una gestión eficaz y cómoda de Windows Active Directory. Al instalar e importar el módulo, tendrá acceso a un completo conjunto de **cmdlets** que simplifican diversas tareas relacionadas con AD.

Con el módulo Active Directory, puede realizar una amplia gama de operaciones, como recuperar información sobre objetos AD, crear nuevos objetos, modificar propiedades y gestionar la seguridad. Este módulo permite a los administradores automatizar las tareas administrativas, agilizar los flujos de trabajo y garantizar el buen funcionamiento de los entornos de Active Directory.

Al aprovechar **PowerShell** y el módulo **Active Directory**, puede mejorar sus capacidades de administración de AD y mejorar la eficiencia de los procesos de administración de AD. Tanto si es administrador de sistemas, profesional de TI o gestor de Active Directory, el módulo Active Directory le proporciona las herramientas necesarias para gestionar eficazmente su infraestructura de AD.

Aproveche la potencia de **PowerShell** y el **módulo Active Directory** para agilizar sus tareas de administración de AD, aumentar la productividad y mantener un entorno Active Directory seguro y bien organizado.

## Referencias

- [Install-WindowsFeature cmdlet - Microsoft Docs](https://docs.microsoft.com/en-us/powershell/module/servermanager/install-windowsfeature)
- [Import-Module cmdlet - Microsoft Docs](https://docs.microsoft.com/en-us/powershell/module/microsoft.powershell.core/import-module)
- [Active Directory cmdlets in PowerShell - Microsoft Docs](https://docs.microsoft.com/en-us/powershell/module/activedirectory)

## Confirma el acceso con una consulta de solo lectura

Ejecuta [Get-ADDomain](https://learn.microsoft.com/en-us/powershell/module/activedirectory/get-addomain) con una cuenta que pueda leer el dominio. Sustituye `example.com` por el nombre DNS del dominio y `dc01.example.com` por el de tu controlador de dominio. Los dos valores de ejemplo reflejarán tu dominio. Esta consulta comprueba el acceso al directorio mediante el propio dominio.

```powershell
Get-ADDomain -Identity 'example.com' -Server 'dc01.example.com' | Select-Object DNSRoot, NetBIOSName
```

```console
DNSRoot      NetBIOSName
-------      -----------
example.com  EXAMPLE
```
