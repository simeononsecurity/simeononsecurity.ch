---
title: "PowerShell DSC: Guía de inicio"
date: 2023-04-02
lastmod: 2026-12-31
toc: true
draft: false
description: "Explore el poder de PowerShell Desired State Configuration (DSC) para automatizar y gestionar las configuraciones del sistema para un entorno seguro y conforme."
tags: ["PowerShell", "DSC", "Gestión de la configuración", "Automatización", "Windows", "Administración del sistema", "Buenas prácticas", "Conformidad", "Seguridad", "Infraestructura", "DevOps", "Configuración del servidor", "Pruebas", "Git", "Control de versiones", "Normativa gubernamental", "NIST", "CIS", "Deriva de configuración", "Recursos personalizados"]
cover: "/img/cover/a-guide-to-using-powershell-desired-state-configuration-dsc-for-configuration-management.webp"
coverAlt: "Una imagen de dibujos animados de un administrador de sistemas seguro de sí mismo con una capa de superhéroe, de pie junto a un bastidor de servidores bien organizado, sosteniendo un script DSC de PowerShell en una mano y un escudo con el logotipo de Windows en la otra, protegiendo los servidores de la deriva de la configuración y de las amenazas a la seguridad."
coverCaption: ""
---

**Guía de uso de la configuración de estados deseados (DSC) de PowerShell para la gestión de configuraciones**

______

## Introducción

PowerShell Desired State Configuration (**DSC**) es una herramienta potente y **esencial** para administradores de TI y profesionales de DevOps, que les permite automatizar el despliegue y la configuración de sistemas Windows y Linux. Este artículo proporciona una guía completa sobre el uso de PowerShell DSC para la gestión de la configuración, incluyendo las mejores prácticas, normas gubernamentales y referencias útiles.

______

## Primeros pasos con PowerShell Desired State Configuration

### ¿Qué es la configuración de estados deseados de PowerShell?

PowerShell Desired State Configuration (**DSC**) es un **lenguaje declarativo** integrado en PowerShell que permite a los administradores automatizar la configuración de sistemas, aplicaciones y servicios. Proporciona una forma **estandarizada y coherente** de gestionar las configuraciones y garantizar que los sistemas permanezcan en el estado deseado.

### Instalación de PowerShell DSC

Usa **Windows PowerShell 5.1 y DSC 1.1** para el ejemplo de IIS que aparece más abajo. DSC viene incluido con Windows PowerShell. En versiones antiguas de Windows, usa [Windows Management Framework 5.1](https://www.microsoft.com/en-us/download/details.aspx?id=54616) solo si la descarga enumera tu sistema operativo y necesitas actualizar Windows PowerShell a la versión 5.1.

Para configuraciones nuevas en Windows, Linux o macOS, evalúa **Microsoft DSC v3**. La herramienta `dsc` lee JSON o YAML y se ejecuta bajo demanda sin un administrador de configuración local. El ejemplo de IIS usa PowerShell y MOF. Consulta la [guía de recursos y adaptadores de DSC v3](https://learn.microsoft.com/en-us/powershell/dsc/overview?view=dsc-3.0) antes de migrarlo.

______

## Creación y aplicación de configuraciones DSC

### Escribir Configuraciones DSC

Una configuración DSC es un **script PowerShell** que describe el estado deseado de un sistema. Consiste en uno o más **recursos DSC** que definen los ajustes y propiedades requeridos para los componentes del sistema. A continuación se muestra un ejemplo de una configuración DSC sencilla que instala el rol Servidor Web (IIS) en un servidor Windows:

```powershell
Configuration InstallIIS {
    Import-DscResource -ModuleName PSDesiredStateConfiguration

    Node 'localhost' {
        WindowsFeature IIS {
            Ensure = 'Present'
            Name   = 'Web-Server'
        }
    }
}
```
### Aplicación de configuraciones DSC
Una vez que haya escrito una configuración DSC, puede aplicarla a un sistema de destino utilizando el cmdlet **Start-DscConfiguration**. En primer lugar, compile el script de configuración ejecutándolo en PowerShell:

```powershell
InstallIIS
```

Esto generará un archivo **MOF** (Managed Object Format) que contiene la configuración compilada. A continuación, aplica la configuración al sistema de destino utilizando el siguiente comando:

```powershell
Start-DscConfiguration -Path .\InstallIIS -Wait -Verbose
```

## Prácticas recomendadas para utilizar PowerShell DSC

### Modularice sus Configuraciones

Cree **configuraciones modulares y reutilizables** separando los distintos componentes de su infraestructura en **recursos DSC individuales**. Este enfoque le permite **mantener y escalar** fácilmente sus configuraciones a medida que crece su entorno.

### Utilice el control de versiones

Almacene siempre sus configuraciones DSC y recursos personalizados en un **sistema de control de versiones** como Git. Esta práctica le permite realizar un seguimiento de los cambios, colaborar con su equipo y volver fácilmente a versiones anteriores de sus configuraciones cuando sea necesario.

### Pruebe sus configuraciones

**Las pruebas** son un aspecto crucial de la gestión de configuraciones. Antes de desplegar una configuración DSC, pruébela en un **entorno de no producción** para asegurarse de que funciona como se espera y no introduce ninguna consecuencia no deseada. También puede utilizar herramientas como [Pester](https://github.com/pester/Pester) para realizar pruebas automatizadas de sus configuraciones DSC.

______

## Normativa y directrices gubernamentales

### Directrices del NIST

El Instituto Nacional de Estándares y Tecnología (NIST) proporciona directrices para la gestión de la configuración de sistemas. En particular, la publicación [NIST SP 800-53](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-53r5.pdf) incluye una sección (CM-2) sobre configuraciones de referencia, pertinente para el uso de DSC. Las directrices hacen hincapié en la importancia de mantener, supervisar y controlar los cambios en las configuraciones del sistema. PowerShell DSC puede ayudar a las organizaciones a cumplir estas directrices proporcionando una forma coherente y automatizada de gestionar las configuraciones del sistema.

### Ley federal de modernización de la seguridad de la información de 2014 (FISMA) {#ley-federal-de-gestión-de-la-seguridad-de-la-información-fisma}

La [Ley federal de modernización de la seguridad de la información de 2014 (FISMA)](https://www.cisa.gov/topics/cyber-threats-and-advisories/federal-information-security-modernization-act) exige a las agencias federales que elaboren, documenten e implementen un programa de seguridad de la información para toda la agencia. Usa PowerShell DSC para aplicar los ajustes del sistema aprobados como parte de la gestión de la configuración.
______

## Conclusión

PowerShell Desired State Configuration (DSC) es una herramienta potente y flexible para automatizar el despliegue y la gestión de las configuraciones del sistema. Siguiendo las mejores prácticas y adhiriéndose a las normativas gubernamentales, puede asegurarse de que los sistemas de su organización permanezcan en el estado deseado mientras mantiene el cumplimiento. No olvide aprovechar los recursos proporcionados en este artículo para mejorar su comprensión de PowerShell DSC y mejorar sus procesos de gestión de la configuración.
______

## Referencias

- [Documentación oficial de PowerShell Desired State Configuration (DSC)](https://learn.microsoft.com/en-us/powershell/dsc/getting-started/wingettingstarted?view=dsc-1.1)
- [NIST SP 800-53 - Security and Privacy Controls for Federal Information Systems and Organizations](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-53r5.pdf)
- [Ley federal de modernización de la seguridad de la información de 2014 (FISMA)](https://www.cisa.gov/topics/cyber-threats-and-advisories/federal-information-security-modernization-act)
- [Pester - marco de pruebas de PowerShell](https://github.com/pester/Pester)
- [Guía para principiantes sobre el uso del cifrado para proteger los datos](https://simeononsecurity.com/articles/a-beginners-guide-to-using-encryption-for-data-protection/)
- [Buenas prácticas para instalar parches de seguridad en Windows](https://simeononsecurity.com/articles/best-practices-for-installing-security-patches-on-windows/)




