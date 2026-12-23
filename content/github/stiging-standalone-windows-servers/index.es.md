---
title: "Automatización del cumplimiento de las STIG de Windows Server con scripts de STIG"
date: 2020-09-09
lastmod: 2026-12-23
description: "Automatización STIG histórica para Windows Server 2012 R2, 2016 y 2019 y orientación sobre las bases actuales."
---

## Alcance histórico

El [script STIG para servidores Windows independientes](https://github.com/simeononsecurity/Standalone-Windows-Server-STIG-Script) es una referencia histórica sobre la automatización de la configuración de seguridad en servidores antiguos. Su README enumera estas líneas base del sistema operativo:

- Windows Server 2012 R2: STIG V3R2
- Windows Server 2016: STIG V2R2
- Windows Server 2019: STIG V2R2

Son revisiones históricas, no líneas base actuales ni pruebas de compatibilidad con Windows Server 2022 o 2025. No utilice la automatización independiente para clientes Windows 10/11 en un servidor.

## Evaluar los requisitos actuales

Las guías técnicas de implementación de seguridad (STIG) describen requisitos de configuración para productos y versiones específicos. La automatización reduce el trabajo repetitivo, pero completar un script no demuestra el cumplimiento. Revise la configuración aplicable a las funciones del servidor, el hardware, las aplicaciones instaladas y la política de seguridad.

- Consulte el [catálogo STIG del DoD](https://www.cyber.mil/stigs) para conocer los requisitos y las revisiones vigentes.
- Compruebe la edición del sistema operativo y el estado de las actualizaciones de seguridad según la [política de ciclo de vida de Microsoft](https://learn.microsoft.com/en-us/lifecycle/).
- Compare la configuración con el [Microsoft Security Compliance Toolkit](https://www.microsoft.com/en-us/download/details.aspx?id=55319). Una línea base de Microsoft no sustituye la STIG aplicable.

## Antes de aplicar cambios de configuración

1. Revise el código fuente específico del servidor y cada cambio de política. No ejecute directamente un script descargado.
2. Haga copias de seguridad de las políticas y los datos existentes y establezca un plan de recuperación.
3. Antes de desplegar en producción, pruebe los cambios en un entorno aislado que reproduzca el servidor de destino.
4. Tras el despliegue aprobado, verifique el funcionamiento de los servicios y cada comprobación STIG. Documente por separado las excepciones y las comprobaciones manuales.

El script histórico no es una guía de instalación verificada para las versiones modernas de Windows Server y no garantiza el cumplimiento.
