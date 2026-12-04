---
title: "Lo que tu empleador ve en Microsoft 365: Teams, archivos y Copilot"
date: 2026-12-03
lastmod: 2026-12-03
toc: true
draft: false
description: "Descubre quién ve la asistencia a Teams, los archivos de trabajo, los chats eliminados y los prompts de Copilot en Microsoft 365, y qué cambia en un dispositivo administrado."
genre: ["Privacidad", "Ciberseguridad"]
tags: ["Microsoft 365", "supervisión de empleados", "Microsoft Teams", "Microsoft Purview", "Viva Insights", "Microsoft Copilot"]
cover: "/img/cover/microsoft-365-employee-monitoring.webp"
coverAlt: "Ilustración editorial de una laptop que muestra paneles separados de actividad, reuniones y documentos"
coverCaption: ""
---

Tu empleador tiene varias formas de ver **la actividad y el contenido de tu cuenta de trabajo de Microsoft 365**. El organizador de una reunión de Teams podría ver cuándo te uniste. Una persona con un rol asignado para consultar informes podría ver el número de tus mensajes, y un investigador de cumplimiento con los permisos necesarios podría recuperar mensajes conservados según una política de retención. Cada vista tiene un propósito distinto y depende de **quién tiene acceso, qué configuración se aplica y qué datos siguen existiendo**. [Informes de uso de Microsoft 365](https://learn.microsoft.com/en-us/microsoft-365/admin/activity-reports/activity-reports) · [Política de asistencia de Teams](https://learn.microsoft.com/en-us/microsoftteams/teams-analytics-and-reports/meeting-attendance-report) · [Microsoft Purview eDiscovery](https://learn.microsoft.com/en-us/purview/edisc)

## ¿Quién ve qué en Microsoft 365?

Empieza por **el rol de la persona y la pregunta que intenta responder**. Un gerente que organizó una reunión accede a los datos desde su rol de organizador. Ese mismo gerente necesita permisos distintos para ver informes de uso con nombres o buscar contenido retenido.

| Función de Microsoft 365 | Quién suele tener acceso | Qué muestra la función |
|---|---|---|
| **Adoption Score** (puntuación de adopción) | Roles de administrador y lector que cumplen los requisitos | Adopción en toda la organización y agregados opcionales por grupo |
| **Informes de uso** | Roles de informes asignados y roles de administrador habilitados | Recuentos de actividad y fechas de última actividad, con nombres ocultos de forma predeterminada |
| **Asistencia de Teams** | Organizador de la reunión y coorganizadores habilitados | Asistencia y horarios cuando la política lo permite |
| **Viva Insights** | Gerentes y líderes con la función habilitada | Patrones de colaboración agregados, sujetos a umbrales de privacidad |
| **Purview Audit** | Usuarios autorizados para auditoría | Registros de eventos compatibles |
| **Purview eDiscovery** | Investigadores autorizados | Contenido que se puede buscar dentro del alcance de la investigación |

*Ante un incidente concreto, pregunta qué función generó el registro antes de sacar conclusiones de un recuento, una marca de tiempo o un resultado de búsqueda.*

## Cómo interpretar la actividad y la asistencia de Teams

### Adoption Score e informes de uso con nombres

**Adoption Score** resume cómo utiliza una organización Microsoft 365. Microsoft también admite informes opcionales por grupo, como departamento o región. El **informe Teams User Activity** es un informe de uso distinto que muestra, por usuario, el número de mensajes de chats privados, publicaciones y respuestas en canales, llamadas y reuniones. [Descripción general de Adoption Score](https://learn.microsoft.com/en-us/microsoft-365/admin/adoption/adoption-score) · [Controles de privacidad de Adoption Score](https://learn.microsoft.com/en-us/microsoft-365/admin/adoption/privacy) · [Informe Teams User Activity](https://learn.microsoft.com/en-us/microsoft-365/admin/activity-reports/microsoft-teams-user-activity-preview)

Microsoft oculta de forma predeterminada **los identificadores de usuarios, grupos y sitios** en los informes de uso. Un administrador global puede cambiar esta opción. El rol **Usage Summary Reports Reader** sigue recibiendo resúmenes sin datos de usuarios. Microsoft indica que los informes suelen estar disponibles en un plazo de 24 a 72 horas. [Roles y configuración de privacidad de los informes de uso](https://learn.microsoft.com/en-us/microsoft-365/admin/activity-reports/activity-reports)

Presta atención a la **duración de audio** del informe de Teams. Microsoft define este campo como el tiempo de participación en llamadas o reuniones en las que el usuario envió o recibió audio. Un registro de 45 minutos dice poco sobre cuánto tiempo habló una persona. [Definiciones de métricas de Teams](https://learn.microsoft.com/en-us/microsoft-365/admin/activity-reports/microsoft-teams-user-activity-preview)

### Asistencia a reuniones y calidad de las llamadas

Los **informes de asistencia** corresponden a reuniones individuales. Un administrador de Teams decide si los informes están desactivados, siempre activados o bajo el control del organizador. Cuando hay un informe disponible, el organizador y los coorganizadores habilitados tienen acceso. [Política de asistencia a reuniones](https://learn.microsoft.com/en-us/microsoftteams/teams-analytics-and-reports/meeting-attendance-report) · [Acceso de organizadores y coorganizadores](https://support.microsoft.com/en-us/teams/meetings/manage-meeting-attendance-reports-in-microsoft-teams)

Dos opciones de política independientes controlan **la inclusión de asistentes** y **los detalles de los asistentes**. Con **Identify me in attendance reports**, cada asistente decide si quiere aparecer cuando su política le permite elegir. La opción de detalles indica si el informe incluye las horas de entrada y salida y la duración, o solo quién asistió. [Opciones de la política de asistencia](https://learn.microsoft.com/en-us/microsoftteams/teams-analytics-and-reports/meeting-attendance-report)

Si una llamada se entrecorta, los equipos de soporte usan **Call Quality Dashboard** para investigar tendencias generales de calidad y **Call Analytics** para diagnosticar llamadas o reuniones concretas. El acceso depende del rol de Teams. Estas herramientas ayudan a investigar una mala conexión. El informe de asistencia responde quién se unió a la reunión. [Configuración y roles de Call Quality Dashboard](https://learn.microsoft.com/en-us/microsoftteams/turning-on-and-using-call-quality-dashboard) · [Teams Call Analytics](https://learn.microsoft.com/en-us/microsoftteams/use-call-analytics-to-troubleshoot-poor-call-quality)

**Ejemplo:** en una reunión de proyecto ficticia, un informe indica que un asistente se unió a las 10:04 y salió a las 10:26. La fila registra **22 minutos de conexión** para la sesión mostrada. Para confirmar quién aceptó el trabajo de seguimiento, consulta las notas de la reunión o el registro de tareas. El informe de asistencia responde otra pregunta.

### Qué ve un gerente en Viva Insights

**Viva Insights** muestra a gerentes y líderes habilitados patrones agregados de colaboración, como el tiempo dedicado a reuniones. Microsoft distingue entre el **tamaño mínimo del equipo**, que ayuda a determinar si un gerente reúne los requisitos, y el **tamaño mínimo del grupo**, que oculta resultados de grupos que no alcanzan el umbral en las vistas correspondientes. Microsoft documenta cinco como el mínimo para estas opciones y permite umbrales mayores. La configuración también determina el acceso de los gerentes. [Configuración de gerentes de Viva Insights](https://learn.microsoft.com/en-us/viva/insights/advanced/setup-maint/manager-settings) · [Protecciones de privacidad de Viva Insights](https://learn.microsoft.com/en-us/viva/insights/advanced/privacy/privacy)

**Ejemplo:** si la organización fija el tamaño mínimo del grupo en ocho y solo seis personas del grupo usan Outlook y Teams durante una semana, Viva oculta el análisis de la organización en las vistas que aplican ese umbral. Un agregado de un grupo activo mayor podría servir para hablar de las reuniones recurrentes. Evalúa las contribuciones individuales mediante **resultados del trabajo y conversaciones con el personal**.

## ¿Qué pasa con los archivos y los mensajes eliminados?

### Registros de auditoría y contenido que se puede buscar

**Microsoft Purview Audit** registra acciones compatibles. Por ejemplo, un investigador con permisos de auditoría podría buscar una descarga de SharePoint y revisar la operación registrada, el usuario, la marca de tiempo y el elemento. **eDiscovery** busca mensajes o documentos en ubicaciones compatibles. El acceso depende de los permisos asignados y del alcance del caso. [Actividades de auditoría](https://learn.microsoft.com/en-us/purview/audit-log-activities#file-and-page-activities) · [Propiedades de los registros de auditoría](https://learn.microsoft.com/en-us/purview/audit-log-detailed-properties) · [Permisos de eDiscovery](https://learn.microsoft.com/en-us/purview/edisc-permissions)

El valor predeterminado de **Audit (Standard)** es 180 días. Con **Audit (Premium)**, los registros de auditoría de Exchange Online, SharePoint, OneDrive y Microsoft Entra de los usuarios que cumplen los requisitos tienen un año de retención predeterminada. Otras actividades suelen tener 180 días de forma predeterminada. Cuando corresponda, las políticas personalizadas de retención de auditoría tienen prioridad. [Políticas de retención de auditoría de Purview](https://learn.microsoft.com/en-us/purview/audit-log-retention-policies)

Estos plazos se aplican a los **registros de eventos**. El documento o el chat original sigue sus propias reglas de retención.

{{< figure src="purview-audit-retention-comparison.webp" alt="Gráfico de barras que compara los 180 días predeterminados de Audit Standard con el año predeterminado de Premium para cargas de trabajo que cumplen los requisitos" caption="La carga de trabajo, la licencia del usuario y las políticas personalizadas determinan el periodo de retención de auditoría aplicable" >}}

### Versiones de SharePoint y OneDrive de un exempleado

El **historial de versiones** guarda versiones anteriores de un archivo dentro de los límites de SharePoint y OneDrive. Ayuda a responder: «¿Qué decía el archivo antes de este cambio?». El **registro de auditoría** ayuda a responder: «¿Qué cuenta realizó una acción compatible en este archivo?». El acceso al archivo depende de los permisos para compartir y de los procedimientos administrativos. [Límites del historial de versiones de SharePoint y OneDrive](https://learn.microsoft.com/en-us/sharepoint/document-library-version-history-limits)

Cuando alguien deja la empresa, la **delegación de OneDrive** podría dar acceso al gerente después de eliminar la cuenta. Microsoft documenta que, cuando está configurada, la delegación automática al gerente indicado es la opción predeterminada y permite designar a un segundo propietario. El periodo predeterminado de retención de OneDrive después de eliminar una cuenta es de 30 días y se puede configurar. [Retención y eliminación de OneDrive](https://learn.microsoft.com/en-us/sharepoint/retention-and-deletion)

### Chats eliminados de Teams

Al eliminar un mensaje, desaparece su copia visible de Teams. Una **política de retención o una conservación de eDiscovery** podría mantener una copia de cumplimiento que los investigadores autorizados aún podrían encontrar. El tiempo que permanece depende de la política o conservación aplicable. Un archivo compartido en Teams tiene su propio ciclo de vida en SharePoint o OneDrive. [Retención para Teams](https://learn.microsoft.com/en-us/purview/retention-policies-teams) · [Búsqueda de contenido de Teams en eDiscovery](https://learn.microsoft.com/en-us/purview/edisc-search-teams)

{{< figure src="teams-message-deletion-and-hold.webp" alt="Diagrama que muestra cómo un mensaje eliminado de Teams desaparece de la conversación mientras una conservación mantiene una copia de cumplimiento que se puede buscar" >}}

## ¿Quién ve los prompts de Microsoft 365 Copilot?

**Microsoft 365 Copilot** respeta el acceso que tiene el usuario conectado al contenido de la organización. Por ejemplo, si un borrador de política de SharePoint ya se comparte con toda la organización, Copilot podría mostrárselo a alguien con acceso. Si investigas un resultado inesperado, comprueba **quién tiene permiso para abrir el archivo**. [Privacidad de datos y permisos de acceso de Microsoft Copilot](https://learn.microsoft.com/en-us/copilot/microsoft-365/microsoft-365-copilot-privacy)

Los **registros de interacción de Copilot** siguen reglas distintas. Los registros de auditoría describen la actividad y los recursos consultados. Microsoft indica que el texto de los prompts y las respuestas se almacena en una carpeta oculta del buzón de Exchange del usuario. Los investigadores autorizados buscan el contenido que corresponda mediante eDiscovery. Las **políticas de retención** controlan la conservación y eliminación de las interacciones cubiertas. [Arquitectura de auditoría de Copilot](https://learn.microsoft.com/en-us/copilot/plan/architecture-data-protection-auditing) · [Datos de Copilot en eDiscovery](https://learn.microsoft.com/en-us/purview/edisc-search-copilot-data) · [Políticas de retención de Copilot](https://learn.microsoft.com/en-us/purview/retention-policies-copilot)

## ¿Un portátil personal cambia lo que ve tu empleador?

Un dispositivo personal también genera **actividad en la cuenta de trabajo** cuando inicias sesión y usas Teams, OneDrive u otros servicios laborales. Los registros de inicio de sesión de Microsoft Entra cubren la autenticación, incluidos el usuario, la aplicación y el estado del inicio de sesión. [Registros de inicio de sesión de Microsoft Entra](https://learn.microsoft.com/en-us/entra/identity/monitoring-health/concept-sign-ins)

La **inscripción en Intune** expone identificadores del dispositivo, como el modelo y el número de serie, al personal autorizado. Microsoft indica que el historial de navegación personal no forma parte de la información visible mediante la inscripción. Esto describe solo lo que permite ver la inscripción. Para saber más sobre las políticas laborales para dispositivos personales, consulta la [guía de políticas de dispositivos personales](/articles/the-challenges-and-opportunities-of-implementing-a-byod-policy/). [Información visible al inscribirse en Intune](https://learn.microsoft.com/en-us/intune/intune-service/user-help/what-info-can-your-company-see-when-you-enroll-your-device-in-intune)

En un dispositivo cubierto por **Microsoft Defender for Endpoint**, los analistas de seguridad con los permisos necesarios podrían ver eventos de conexión de red. La tabla documentada `DeviceNetworkEvents` incluye un campo de URL o dominio remoto. Una conexión registrada podría proceder de una aplicación o un proceso en segundo plano. Comprueba el proceso que la inició antes de interpretarla como actividad de navegación de una persona. [Campos de eventos de red de Defender](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-devicenetworkevents-table) · [Acceso a Defender Advanced Hunting](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-overview)

{{< youtube id="JAN-NApZlCA" title="Microsoft Teams te vigila | Esto es lo que ve" enable="true" >}}

## Qué preguntar a IT o a Recursos Humanos

1. **Busca el aviso de privacidad de tu lugar de trabajo.** Pregunta qué servicios de Microsoft 365 y herramientas de dispositivos recopilan datos, para qué los usa la organización y quién puede ver registros con nombres.
2. **Pregunta por la acción concreta.** Para una reunión de Teams, consulta la política de asistencia y el acceso del organizador. Para un chat eliminado o una interacción de Copilot, pregunta por la retención y las conservaciones.
3. **Comprueba la inscripción del dispositivo por separado.** Si está inscrito en Intune, abre **Company Portal → Device Details** para ver cómo lo clasifica la organización. Pregunta también a IT qué herramientas de seguridad o perfiles de trabajo se aplican.
4. **Si eres gerente, empieza por la decisión.** Usa la vista menos detallada que resuelva el problema. Por ejemplo, comprueba si las reuniones recurrentes consumen más tiempo del equipo de lo previsto antes de pedir registros de asistencia con nombres.

En los lugares de trabajo del Reino Unido, la **Information Commissioner’s Office** explica la base jurídica, la transparencia, la necesidad y la proporcionalidad en su guía sobre supervisión de trabajadores. Microsoft también ofrece **orientación sobre evaluaciones de impacto de protección de datos** para organizaciones que analizan cómo implementar y usar Office 365. Empieza por las reglas y avisos que se aplican en tu lugar de trabajo. [Guía de la ICO sobre supervisión de trabajadores](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/employment/monitoring-workers/data-protection-and-monitoring-workers/) · [Guía de Microsoft para responsables del tratamiento de Office 365](https://learn.microsoft.com/en-us/compliance/regulatory/gdpr-dpia-office365)

**Pregunta el nombre del informe o de la política** cuando alguien diga que Microsoft 365 registra una actividad. La respuesta indica qué roles tienen acceso, qué mide el registro y si la organización aún conserva el contenido original.

## Referencias

- [Informes de Microsoft 365 y configuración de privacidad de identificadores](https://learn.microsoft.com/en-us/microsoft-365/admin/activity-reports/activity-reports)
- [Política de asistencia y participación de Microsoft Teams](https://learn.microsoft.com/en-us/microsoftteams/teams-analytics-and-reports/meeting-attendance-report)
- [Protecciones de privacidad de Microsoft Viva Insights](https://learn.microsoft.com/en-us/viva/insights/advanced/privacy/privacy)
- [Microsoft Purview Audit](https://learn.microsoft.com/en-us/purview/audit-solutions-overview) y [Microsoft Purview eDiscovery](https://learn.microsoft.com/en-us/purview/edisc)
- [Datos, privacidad y seguridad de Microsoft Copilot](https://learn.microsoft.com/en-us/copilot/microsoft-365/microsoft-365-copilot-privacy)
- [Protección de datos y supervisión de trabajadores, Information Commissioner’s Office del Reino Unido](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/employment/monitoring-workers/data-protection-and-monitoring-workers/)
- [Microsoft Teams te vigila | Esto es lo que ve, The Future Workplace](https://www.youtube.com/watch?v=JAN-NApZlCA)
