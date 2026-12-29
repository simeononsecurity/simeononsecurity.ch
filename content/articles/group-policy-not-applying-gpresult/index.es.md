---
title: "¿No se aplica la directiva de grupo? Diagnostica el problema con GPResult"
date: 2026-12-29
lastmod: 2026-12-29
toc: true
draft: false
description: "¿No se aplica una directiva de grupo? Detecta con GPResult vínculos ausentes, permisos insuficientes y conflictos entre GPO."
genre: ["Administración de Windows", "Diagnóstico de sistemas"]
tags: ["Directiva de grupo", "GPResult", "Active Directory", "Precedencia de GPO"]
cover: "/img/cover/group-policy-gpresult-diagnostics.webp"
coverAlt: "Ilustración de una lupa sobre varias hojas de informe junto a un equipo"
coverCaption: ""
---

Configuras una directiva de equipo en Active Directory, pero el equipo sigue usando el valor anterior. ¿Por qué no se aplica la directiva de grupo? Ejecuta GPResult en el equipo afectado y comprueba tres cosas en orden. **¿Entra el GPO en el ámbito del equipo? ¿Superó el equipo el filtrado de seguridad? ¿Qué GPO determinó el valor efectivo?**

Al terminar el laboratorio tendrás seis informes HTML y un registro de diagnóstico que relaciona cada cambio con su resultado. Si necesitas repasar los vínculos y la herencia, consulta la [guía de objetos de directiva de grupo](/articles/what-are-gpos-group-policy-objects/).

<!--more-->

## Prepara una OU de prueba y genera los informes

Usa un dominio de Active Directory ajeno a producción, una unidad organizativa llamada `GPResult-Lab` y un equipo con Windows 11 Pro o Enterprise x64 unido al dominio, llamado `LAB-PC01`. Coloca la **cuenta de equipo** directamente en la OU de prueba. Usa una cuenta autorizada para administrar los GPO del laboratorio y sus vínculos. Necesitas también acceso de administrador local al equipo.

En la Consola de administración de directivas de grupo (GPMC), crea dos GPO sin vincular llamados `LAB-GP-Target` y `LAB-GP-Override`. En ambos, edita **Configuración del equipo > Directivas > Plantillas administrativas > Sistema > Mostrar mensajes de estado altamente detallados**. Configura el GPO objetivo como **Habilitada** y el GPO de reemplazo como **Deshabilitada**. Deja activa la configuración del equipo en ambos, conserva el filtrado de seguridad predeterminado y no añadas un filtro WMI. Antes de empezar, revisa la herencia de directivas de grupo en la OU de prueba para detectar otros GPO que configuren el mismo valor. Microsoft documenta el [ajuste de mensajes de estado detallados](https://learn.microsoft.com/en-us/windows/client-management/mdm/policy-csp-admx-logon#verbosestatus).

Ejecuta estos comandos en `LAB-PC01` desde el **Símbolo del sistema** como administrador. Usa una carpeta local nueva en cada ejecución del laboratorio. Antes de guardar un informe, espera a que termine correctamente el procesamiento de las directivas de equipo. Ejecuta los comandos de uno en uno. Detente si falla la creación o apertura de la carpeta, o la actualización de la directiva.

```cmd
set "GPRESULT_RUN=%USERPROFILE%\GPResult-Lab-%RANDOM%-%RANDOM%"
mkdir "%GPRESULT_RUN%" && cd /d "%GPRESULT_RUN%"
gpupdate /target:computer /force
gpresult /scope computer /h 01-scope-before.html
```

Abre el HTML y verifica el nombre del equipo, la hora del último procesamiento y el controlador de dominio. Busca el nombre del GPO entre los resultados del equipo. Luego busca el ajuste y el **GPO ganador**. GPResult lee el último conjunto resultante de directivas (RSoP) procesado. GPUpdate solicita un nuevo ciclo de procesamiento. Consulta las referencias de Microsoft para [GPResult](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/gpresult) y [GPUpdate](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/gpupdate).

## Compara tres pares de informes de antes y después

Estos **extractos ilustrativos** muestran los resultados esperados. Genera tus propios informes HTML en Windows y anota en el registro de diagnóstico los mensajes exactos que aparezcan.

### 1. El GPO queda fuera de ámbito

Si ninguno de los GPO está vinculado, `01-scope-before.html` debería omitir `LAB-GP-Target` tanto en la lista de aplicados como en la de denegados. En GPMC, comprueba que no haya ningún vínculo para el GPO objetivo en `GPResult-Lab`, en los contenedores superiores ni en el sitio aplicable. Vincula el GPO objetivo a la OU de prueba. Mantén el GPO de reemplazo sin vincular.

```cmd
gpupdate /target:computer /force
gpresult /scope computer /h 01-scope-after.html
```

| Informe | Extracto esperado |
|---------|-------------------|
| **Antes** | `LAB-GP-Target` no aparece. |
| **Después** | Se aplica `LAB-GP-Target`. El GPO objetivo gana con **Habilitada**. |

### 2. El filtrado de seguridad deniega el GPO

Mantén vinculado el GPO objetivo. En **Delegación > Opciones avanzadas**, conserva el permiso **Leer** para **Usuarios autenticados** y desmarca **Permitir** en **Aplicar directiva de grupo**. Deja sin marcar Denegar y comprueba que el equipo de prueba no tenga el permiso de aplicación por otra vía. Actualiza la directiva y guarda el informe previo.

```cmd
gpupdate /target:computer /force
gpresult /scope computer /h 02-security-before.html
```

En **Ámbito > Filtrado de seguridad** del GPO objetivo, agrega `LAB-PC01` como objeto de equipo. Comprueba que ahora tenga los permisos **Leer** y **Aplicar directiva de grupo**. Actualiza la directiva y guarda el informe posterior. Si el equipo no aparece, selecciona **Tipos de objeto > Equipos** en el selector.

```cmd
gpupdate /target:computer /force
gpresult /scope computer /h 02-security-after.html
```

| Informe | Extracto esperado |
|---------|-------------------|
| **Antes** | `LAB-GP-Target` figura como denegado por filtrado de seguridad. |
| **Después** | Se aplica `LAB-GP-Target`. El GPO objetivo gana con **Habilitada**. |

### 3. Otro GPO determina el valor efectivo

Conserva los permisos que ya funcionan en el GPO objetivo. Vincula `LAB-GP-Override` a la misma OU y asígnale el **orden de vínculo 1**. Dentro de una OU, normalmente tiene precedencia el número de orden más bajo. Consulta las [reglas de procesamiento de directivas de grupo](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/group-policy/group-policy-processing) de Microsoft.

```cmd
gpupdate /target:computer /force
gpresult /scope computer /h 03-precedence-before.html
```

En la pestaña **Objetos de directiva de grupo vinculados** de la OU, mueve `LAB-GP-Target` al orden de vínculo 1. Mantén habilitados ambos vínculos. Actualiza la directiva y guarda el informe posterior.

```cmd
gpupdate /target:computer /force
gpresult /scope computer /h 03-precedence-after.html
```

| Informe | Extracto esperado |
|---------|-------------------|
| **Antes** | Se aplican ambos GPO. El de reemplazo gana con **Deshabilitada**. |
| **Después** | Se aplican ambos GPO. El objetivo gana con **Habilitada**. |

## Guarda el registro de diagnóstico y restaura el laboratorio

Usa este ejemplo rellenado como plantilla. Adjunta cada par de informes a la incidencia o al repositorio de evidencias autorizado. Incluye la **hora de procesamiento y el controlador de dominio de cada informe**. Restringe el acceso a los archivos HTML porque identifican equipos, cuentas, grupos y configuraciones de directiva.

| Campo del registro | Ejemplo del laboratorio |
|--------------------|-------------------------|
| **Destino** | `LAB-PC01`, ámbito de equipo, OU `GPResult-Lab`. |
| **Valor esperado** | Mostrar mensajes de estado altamente detallados, **Habilitada**. |
| **Ámbito** | `01-scope-before.html` / `01-scope-after.html`. Se añadió el vínculo en la OU. El GPO objetivo apareció y se aplicó. |
| **Seguridad** | `02-security-before.html` / `02-security-after.html`. Se concedieron al equipo de prueba permisos de lectura y aplicación. Desapareció la denegación. |
| **Precedencia** | `03-precedence-before.html` / `03-precedence-after.html`. Se movió el GPO objetivo al orden de vínculo 1. El GPO objetivo pasó a ganar en lugar del de reemplazo. |

Copia estos campos en la incidencia para cada archivo HTML.

```text
Archivo del informe:
Hora de captura y zona horaria:
Hora del último procesamiento de directivas de equipo:
Controlador de dominio:
Estado del GPO o motivo de denegación:
GPO ganador y valor de la configuración:
```

Si el informe sigue desactualizado o falla la actualización, usa **Visor de eventos > Registros de aplicaciones y servicios > Microsoft > Windows > GroupPolicy > Operational**. Identifica el ciclo fallido por su **ActivityID**. Revisa el error registrado y qué controlador de dominio procesó la directiva. Tras un cambio, comprueba que el equipo vea el nuevo estado del GPO y del vínculo a través de la replicación del dominio antes de cambiar nada más. Si el problema afecta a una directiva de usuario, ejecuta `gpresult /scope user /h user.html` en la sesión del usuario afectado para recopilar sus resultados. La [guía de Microsoft para solucionar problemas de directivas de grupo](https://learn.microsoft.com/en-us/troubleshoot/windows-server/group-policy/applying-group-policy-troubleshooting-guidance) explica cómo correlacionar los eventos.

Al terminar, quita solo los dos vínculos del laboratorio, actualiza las directivas de equipo y genera un informe de restauración. Verifica que ambos GPO de prueba hayan desaparecido y compara el ajuste con el informe inicial. Conserva el par de informes de cada decisión para que la próxima persona que administre el equipo sepa qué cambió y por qué.
