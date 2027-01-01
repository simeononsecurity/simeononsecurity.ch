---
title: "Instalar actualizaciones de seguridad acumulativas en Windows"
date: 2023-03-22
lastmod: 2027-01-01
toc: true
draft: false
description: "Aprende a instalar actualizaciones de seguridad acumulativas en Windows y sigue prácticas recomendadas para proteger tu sistema contra ciberataques."
tags: ["Windows", "actualizaciones de seguridad", "ciberseguridad", "seguridad del sistema", "Microsoft", "actualizaciones acumulativas", "gestión de parches", "copia de seguridad de datos", "Spectre Meltdown", "cifrado", "vulnerabilidades del sistema", "actualizaciones del sistema", "implementación de parches", "entornos no productivos", "configuración del sistema", "seguridad de TI", "sistema de gestión de parches", "análisis de vulnerabilidades", "notas de la versión", "mantenimiento del sistema"]
cover: "/img/cover/best-practices-for-installing-security-patches-on-windows.webp"
coverAlt: "Un técnico de orígenes diversos está sentado ante un escritorio con un monitor que muestra la pantalla de actualización de Windows. Hay dispositivos tecnológicos alrededor, en un entorno oscuro con detalles azules y verdes."
coverCaption: ""
---

**Instalar actualizaciones de seguridad acumulativas en Windows**

Microsoft publica **actualizaciones de seguridad acumulativas** para corregir vulnerabilidades de Windows. Elige el paquete para la versión y arquitectura instaladas. Incluye las correcciones anteriores de su base de mantenimiento y las nuevas.

## Por qué es importante instalar actualizaciones de seguridad acumulativas

Las **actualizaciones de seguridad acumulativas** son esenciales para mantener seguro tu sistema Windows. Corrigen vulnerabilidades y brechas de seguridad que los atacantes podrían aprovechar. No instalarlas puede causar problemas graves de seguridad y filtraciones de datos.

## Qué son las actualizaciones de seguridad acumulativas

Una **actualización acumulativa** evita instalar cada parche mensual anterior por separado. Desde Windows 11 24H2, la instalación desde el Microsoft Update Catalog sigue necesitando los puntos de control previos indicados para la actualización objetivo. Consulta la [guía de Microsoft sobre actualizaciones de punto de control](https://learn.microsoft.com/en-us/windows/deployment/update/catalog-checkpoint-cumulative-updates).

______

## Pasos para instalar actualizaciones de seguridad acumulativas

Instalar una **actualización de seguridad acumulativa** en Windows requiere unos pocos pasos sencillos:

1. **Busca actualizaciones:** Abre **Configuración > Windows Update** en Windows 11 o busca Windows Update desde Inicio. Selecciona **Buscar actualizaciones**. En un equipo gestionado, sigue el calendario de tu organización.

2. **Descarga e instala:** Usa Windows Update si está disponible. Resuelve automáticamente los requisitos de los puntos de control. Para una instalación manual desde el catálogo, elige la arquitectura correcta e instala en orden los puntos requeridos antes de la actualización objetivo.

3. **Reiniciar:** Cuando termine la instalación, reinicia el equipo para aplicar las actualizaciones. Hazlo aunque Windows no te lo solicite, ya que algunos cambios no surtirán efecto hasta que reinicies.

4. **Verifica la actualización instalada:** En Windows 11, abre **Configuración > Windows Update > Historial de actualizaciones** y busca el número de KB. Busca **`winver`** en Inicio y compara la compilación en ejecución con la entrada de tu versión en el [historial de versiones de Windows 11 de Microsoft](https://learn.microsoft.com/en-us/windows/release-health/windows11-release-information). Consulta las [preguntas frecuentes de Windows Update](https://support.microsoft.com/en-us/windows/deployment/updates-lifecycle/windows-update-faq) para comprobar la ruta del menú.

**Ejemplo práctico.** [KB5066835](https://support.microsoft.com/help/5066835) corresponde a la compilación **26100.6899** en Windows 11 24H2 y a la **26200.6899** en 25H2. Si hay una actualización acumulativa más reciente instalada, comprueba su KB y su compilación en la misma tabla. Si el equipo sigue por debajo de la compilación prevista para su versión, anota la compilación instalada, el KB objetivo y los errores del historial antes de volver a intentarlo.

**Lee las notas de la versión** para detectar funciones o ajustes con pasos adicionales. Consulta la [guía de Microsoft para clientes Windows](https://support.microsoft.com/en-us/topic/kb4073119-windows-client-guidance-for-it-pros-to-protect-against-speculative-execution-side-channel-vulnerabilities-35820a8a-ae13-1299-88cc-357f104f5b11) para conocer los ajustes de registro aplicables a Spectre y Meltdown y su efecto en el rendimiento.

Estos pasos ayudan a mantener Windows actualizado con los últimos parches de seguridad y a proteger el sistema frente a ciberamenazas.

______

## Prácticas recomendadas para instalar actualizaciones de seguridad acumulativas

Sigue estas prácticas recomendadas para instalar correctamente las **actualizaciones de seguridad acumulativas**.

### Leer la información de los parches

Antes de instalar una **actualización de seguridad acumulativa**, lee atentamente las **notas de la versión**. Contienen información importante sobre el parche, como problemas conocidos, requisitos del sistema y condiciones previas. Al leerlas, podrás confirmar que el parche es compatible con el sistema y evitar problemas durante la instalación.

Por ejemplo, la **actualización de marzo de 2021 para Windows 10** [KB5000802](https://support.microsoft.com/help/5000802) causaba fallos al imprimir en ciertas impresoras desde algunas aplicaciones en las versiones 2004 y 20H2. La entrada de problemas conocidos recoge los síntomas y la actualización que publicó Microsoft para corregirlos.

**Algunos parches requieren configuraciones adicionales o cambios de ajustes después de la instalación.** Las notas de la versión de cada actualización incluyen esa información. Sigue las instrucciones con cuidado para instalar y configurar el parche correctamente.

En resumen, leer las notas de la versión antes de instalar una actualización de seguridad acumulativa es un paso importante. Así puedes evitar problemas e instalar la actualización correctamente.```

### Parches acumulativos

Comprueba el **canal de actualización** antes de planificar una instalación manual. Windows Update o WSUS resuelven los puntos de control. En el Microsoft Update Catalog, abre el cuadro de descarga de la actualización objetivo y localiza los puntos previos antes de preparar el paquete sin conexión.

**Aun así, revisa las notas de la versión de cada parche para confirmar que incluye los parches anteriores.** Por lo general sí, pero hay excepciones. Un parche publicado después de la última actualización acumulativa podría no estar incluido en la más reciente y tendrías que instalarlo por separado.

**Revisa los cambios de configuración por separado.** Las notas más recientes pueden omitir ajustes anteriores todavía necesarios, como los del registro para determinadas mitigaciones de Spectre y Meltdown. Consulta la documentación original de las funciones que utilizas.

Los parches acumulativos suelen incluir todas las actualizaciones de seguridad y los parches anteriores. Aun así, revisa las notas de la versión para confirmar que el sistema está protegido.

### Requisitos adicionales

Comprueba los **requisitos adicionales** antes del despliegue. Los ajustes aplicables a Spectre y Meltdown dependen de la vulnerabilidad y la configuración del sistema. Prueba los efectos en el rendimiento en un equipo representativo.

**Para evitar problemas, revisa las notas de la versión y cumple los requisitos adicionales que correspondan.** Estos pueden incluir nuevas configuraciones o cambios en las existentes. Asegúrate de entender el funcionamiento del sistema antes de modificarlo.

Conocer los requisitos adicionales de una **actualización de seguridad acumulativa** ayuda a mantener el sistema protegido. Dedica tiempo a revisar las notas de la versión y esos requisitos.

### Haz una copia de seguridad de tus datos

Es recomendable hacer una copia de seguridad antes de instalar actualizaciones o parches, especialmente **actualizaciones de seguridad acumulativas**. Pueden tener un impacto importante en el sistema. Si surge un problema durante la instalación, podrás recuperar los datos desde la copia.

Puedes guardar los datos en un disco duro externo, en un servicio en la nube como Dropbox o Google Drive, o con un programa de copias de seguridad como Acronis o EaseUS. Sea cual sea el método, crea una copia completa del sistema y de los datos y guárdala en un lugar seguro.

También conviene crear un punto de restauración antes de instalar el parche. Es una instantánea de la configuración y los ajustes del sistema que te permite volver a un estado anterior si algo falla.

Hacer una copia de seguridad y crear un punto de restauración antes de instalar una **actualización de seguridad acumulativa** protege el sistema y los datos ante posibles problemas de instalación.

### Instala parches periódicamente

Instala **actualizaciones de seguridad acumulativas** con regularidad para proteger el sistema. Estos parches corrigen nuevas vulnerabilidades y problemas de seguridad.

Por ejemplo, en 2021 Microsoft publicó varios parches para la vulnerabilidad PrintNightmare, que permitía a los atacantes tomar el control remoto del sistema de una víctima. El parche de Microsoft protegía contra ese tipo de ataque.

Instalar los parches pronto mantiene el sistema actualizado con las últimas medidas de seguridad. Esto ayuda a prevenir posibles ataques y a mantener el sistema en buen funcionamiento.

### Prueba en un entorno que no sea de producción

Prueba las **actualizaciones de seguridad acumulativas** en un entorno que no sea de producción antes de instalarlas en producción. Así podrás detectar los problemas que podría causar el parche.

Por ejemplo, supongamos que tienes una aplicación web en producción. Antes de instalar un nuevo parche de seguridad, pruébalo en un entorno que no sea de producción para comprobar que no cause problemas de compatibilidad o rendimiento.

Las pruebas en un entorno que no sea de producción permiten detectar y corregir problemas antes de que afecten a la aplicación activa. Esto reduce el riesgo de interrupciones o pérdida de datos por un parche no probado.

Probar en un entorno que no sea de producción ayuda a confirmar que el parche no afectará negativamente al entorno de producción.

### Usa un sistema de gestión de parches

Un **sistema de gestión de parches** es una herramienta automatizada que ayuda a gestionar e implementar **actualizaciones de seguridad acumulativas** en varios sistemas. Automatiza la implementación y reduce el tiempo y el esfuerzo necesarios para mantener los sistemas actualizados.

Use **Microsoft Configuration Manager** (antes SCCM) para implementar actualizaciones desde una consola central. Configure y sincronice un punto de actualización de software y espere a que los clientes analicen y comuniquen su estado. Revise las actualizaciones instaladas y los errores de análisis de la recopilación piloto antes de ampliar la implementación.

Un sistema de gestión de parches ofrece varias ventajas, entre ellas:

- **Implementación automática de parches:** automatiza la instalación y reduce el esfuerzo necesario para mantener los sistemas al día.
- **Gestión centralizada:** ofrece una consola central para hacer seguimiento e implementar parches en varios sistemas.
- **Informes y cumplimiento:** ayuda a comprobar que los sistemas estén actualizados y cumplan las políticas de seguridad.

Un sistema de gestión de parches puede simplificar su implementación y mantener los sistemas actualizados, lo que reduce el riesgo de brechas de seguridad e interrupciones.```

______

## Conclusión

Instalar **actualizaciones de seguridad acumulativas** en Windows es esencial para proteger el sistema. Sigue los pasos y las prácticas recomendadas de este artículo para instalar las actualizaciones correctamente y mantener el sistema al día. Haz siempre una copia de seguridad antes de instalar actualizaciones y prueba los parches periódicamente en un entorno que no sea de producción antes de implementarlos en producción. Estas prácticas reducen el riesgo de ciberataques y ayudan a mantener seguro el sistema.

## Referencias:

[1] Microsoft. (2021, 12 de enero). Security Update Guide. Consultado el 22 de marzo de 2023 en https://msrc.microsoft.com/update-guide/

[2] Microsoft. Introducción a las actualizaciones de software en Configuration Manager. https://learn.microsoft.com/en-us/intune/configmgr/sum/understand/software-updates-introduction

[3] Acronis. (2022). Acronis True Image. Consultado el 22 de marzo de 2023 en https://www.acronis.com/en-us/products/true-image/

[4] EaseUS. (2022). Todo Backup. Consultado el 22 de marzo de 2023 en https://www.easeus.com/backup-software/

[5] National Institute of Standards and Technology. (2022, 10 de febrero). Guide to Enterprise Patch Management Technologies. Consultado el 22 de marzo de 2023 en https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-40r3.pdf

[6] National Cyber Security Centre. (2021). 10 Steps to Cyber Security. Consultado el 22 de marzo de 2023 en https://www.ncsc.gov.uk/guidance/10-steps-to-cyber-security
