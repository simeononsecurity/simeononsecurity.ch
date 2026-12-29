---
title: "GPResult: diagnosticar una directiva de grupo de Windows que no se aplica"
date: 2026-12-29
lastmod: 2026-12-29
toc: true
draft: false
description: "Usa GPResult para detectar GPO de Windows ausentes o denegados e identificar cuál determina el ajuste efectivo."
genre: ["Administración de Windows", "Active Directory"]
tags: ["GPResult", "Directiva de grupo", "Solución de problemas"]
cover: "/img/cover/A_symbolic_art-style_image_illustrating_a_network_of_interc.webp"
coverAlt: "Engranajes interconectados sobre un fondo oscuro."
coverCaption: ""
---

¿Por qué un ajuste de Windows no llegó al usuario o equipo previsto? **GPResult** muestra el **conjunto resultante de directivas (RSoP)** de una cuenta o equipo concreto. Usa el informe HTML para distinguir entre un objeto de directiva de grupo (GPO) ausente, uno denegado y uno que sí se aplicó, aunque otro GPO determinó el ajuste.

- **Dónde ejecutarlo.** Usa el Símbolo del sistema en el equipo afectado con Windows 11 o Windows Server, unido a un dominio de Active Directory.
- **Qué necesitas.** Identifica el GPO y el ajuste esperados. Usa la sesión del usuario afectado para las directivas de usuario y una consola con privilegios elevados para las de equipo.
- **Tiempo y dificultad.** Tardarás unos 5–10 minutos en recopilar y leer el primer informe. Consultarlo no requiere cambios en las directivas del dominio.

## Genera el informe en el equipo afectado

Para las directivas de usuario, ejecuta el primer comando en la sesión del usuario afectado. Para las de equipo, ejecuta el segundo desde el Símbolo del sistema con privilegios elevados en el mismo dispositivo.

```bat
gpresult /scope user /h "%TEMP%\gp-user.html"
gpresult /scope computer /h "%TEMP%\gp-computer.html"
```

Abre el archivo en la carpeta temporal de la cuenta que ejecutó el comando. Si ya existe, elige otro nombre para conservar el informe anterior. Confirma la identidad del usuario o equipo y la hora de procesamiento antes de comparar resultados. Para un resumen de texto, usa `gpresult /scope user /r` o `gpresult /scope computer /r` según el ámbito. La [referencia del comando GPResult](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/gpresult) enumera las opciones de informe y los detalles de cada plataforma.

En Windows ARM64, sustituye `gpresult` por `"%SystemRoot%\SysWOW64\gpresult.exe"` y conserva los mismos argumentos. Si [Windows Server Core](https://learn.microsoft.com/en-us/troubleshoot/windows-server/group-policy/agpm-gpresult-not-working) rechaza `/h`, usa el resumen `/r` y revisa el registro de eventos como se indica más abajo.

## Lee el resultado y decide qué revisar

| Qué muestra el informe | Qué revisar después |
| --- | --- |
| El GPO aparece entre las directivas denegadas o filtradas | Lee el motivo. Revisa el filtro de seguridad, el filtro WMI o si la sección correspondiente del GPO está deshabilitada. |
| El GPO no aparece en ninguna lista | Comprueba la OU de la cuenta, los vínculos habilitados, la herencia y los eventos de procesamiento de directivas de grupo. |
| El GPO se aplicó, pero el ajuste es distinto | Localiza el ajuste en el informe y comprueba qué GPO lo definió. Compara la precedencia en la Consola de administración de directivas de grupo (GPMC). |

**Ejemplo.** Ana inicia sesión en `PC-01` y espera que `Pilot-User` quite el comando Ejecutar del menú Inicio. Su informe de usuario muestra que el filtro de seguridad denegó `Pilot-User`. Comprueba la pertenencia al grupo piloto y los permisos **Leer** y **Aplicar directiva de grupo** del GPO en GPMC. Tras una corrección autorizada, cierra sesión, vuelve a iniciarla y genera otro informe. Confirma que el GPO se aplicó y definió el ajuste esperado. El ejemplo ilustra los resultados que deberías ver en el informe.

Para las directivas de usuario, comprueba también que la [cuenta del equipo afectado tenga permiso de lectura](https://learn.microsoft.com/en-us/troubleshoot/windows-server/group-policy/cannot-apply-user-gpo-when-computer-objects-dont-have-read-permissions) para recuperar el GPO.

## Si GPResult no explica el fallo

En el equipo afectado, abre el registro **Operativo** de directivas de grupo en el Visor de eventos. Usa el **ActivityID** para relacionar los eventos con la instancia de procesamiento más reciente que falló. Sigue la [guía de Microsoft para diagnosticar directivas de grupo](https://learn.microsoft.com/en-us/troubleshoot/windows-server/group-policy/applying-group-policy-troubleshooting-guidance) para rastrear esos eventos. Conserva los informes dentro de tu organización. Contienen datos como nombres de cuentas y equipos y ajustes de directivas.

Si el informe apunta a una cuenta o vínculo incorrectos, revisa [cómo se aplican los GPO de Windows a usuarios y equipos](/articles/what-are-gpos-group-policy-objects/) antes de cambiar el ámbito.
