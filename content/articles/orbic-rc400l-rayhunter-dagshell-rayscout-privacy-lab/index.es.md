---
title: "Laboratorio de privacidad Orbic RC400L con Rayhunter, DagShell y RayScout"
date: 2026-12-03
lastmod: 2026-12-03
toc: true
draft: false
description: "Configura un laboratorio de privacidad con Orbic RC400L y prueba los paneles locales de Rayhunter, DagShell y RayScout."
genre: ["Seguridad inalámbrica", "Privacidad", "Diagnóstico de redes"]
tags: ["Orbic RC400L", "Rayhunter", "DagShell", "RayScout", "laboratorio de privacidad"]
cover: "/img/cover/orbic-rc400l-rayhunter-dagshell-rayscout-privacy-lab.webp"
coverAlt: "Ilustración editorial de un hotspot compacto en el centro de tres paneles de control distintos."
coverCaption: ""
---

Un Orbic RC400L reúne tres funciones en un hotspot LTE de bolsillo. **EFF Rayhunter** señala una señalización celular inusual. **DagShell** muestra las interfaces, rutas y el estado de conexión del hotspot. **RayScout** añade observaciones de Wi-Fi y de la celda que presta servicio, y resume las alertas de Rayhunter. En un banco privado de pruebas de penetración, estas tres vistas te ayudan a documentar tu propio equipo y a entender qué capa produjo un hallazgo.

Empieza con una unidad preparada o con acceso autorizado ya disponible. Comprueba un servicio cada vez y anota qué funciona tras reiniciar. El responsable de RayScout documenta el funcionamiento conjunto con Rayhunter y, de forma opcional, DagShell. La configuración de tres herramientas descrita aquí se comprobó con la documentación y el código fuente de los proyectos. El rendimiento y la estabilidad en una sola unidad todavía requieren una prueba de hardware. [Documentación de RayScout v1.0.1](https://github.com/anubisdarkwatch/RayScout/tree/v1.0.1)

## Tres herramientas y tres paneles locales

Conéctate a la red Wi-Fi privada del Orbic e introduce la dirección completa, incluido el esquema y el puerto. Las direcciones siguientes presuponen la puerta de enlace predeterminada del hotspot y el puerto de escucha predeterminado de cada servicio.

| Herramienta | Panel | Uso |
| --- | --- | --- |
| EFF Rayhunter | `http://192.168.1.1:8080` | Inicia o revisa una grabación celular, inspecciona heurísticas y descarga una captura. |
| DagShell | `https://192.168.1.1:8443/` | Comprueba el tiempo activo, las interfaces del hotspot, las rutas y las conexiones activas. |
| RayScout | `http://192.168.1.1:8090` | Consulta observaciones de Wi-Fi y de la celda, el estado de Rayhunter y exporta una sesión local. |

Rayhunter y RayScout sirven los paneles mediante HTTP. DagShell usa HTTPS con un certificado local. Una advertencia del navegador significa que el navegador no ha establecido confianza en el certificado. Comprueba el certificado o la autoridad certificadora que lo firma en el registro de aprovisionamiento antes de confiar en el panel. Mantén las interfaces administrativas en un enlace de gestión privado. [Documentación de EFF sobre la interfaz web](https://efforg.github.io/rayhunter/using-rayhunter.html#the-web-ui) · [Acceso al panel de DagShell](https://github.com/dagnazty/DagShell#accessing) · [Acceso al panel de RayScout](https://github.com/anubisdarkwatch/RayScout/tree/v1.0.1#accessing-the-dashboard-pc-vs-phone)

## Inicia un servicio cada vez

1. **Empieza con Rayhunter.** Comprueba que la etiqueta del hardware indique RC400L. Inserta una SIM compatible para la monitorización celular. EFF indica que Rayhunter no necesita un plan de pago. El uso normal del hotspot para Internet está sujeto a requisitos distintos del operador. Abre Rayhunter y comprueba que haya una grabación con una marca de tiempo razonable. Guarda una captura de referencia pequeña. [Preguntas frecuentes de EFF sobre Rayhunter](https://efforg.github.io/rayhunter/faq.html#do-i-need-an-active-sim-card-to-use-rayhunter) · [Soporte de Verizon para Orbic](https://www.verizon.com/support/verizon-orbic-speed-mobile-hotspot/)
2. **Verifica DagShell en una unidad preparada o ya administrada.** Abre el panel HTTPS, comprueba el tiempo activo y compara las vistas de IP y enrutamiento con la configuración conocida del banco. Revisa las notas de aprovisionamiento para conocer la compilación instalada y el certificado. Limita la prueba al diagnóstico de solo lectura. [Documentación del proyecto DagShell](https://dagnazty.github.io/DagShell/) · [Guía de DagShell y Rayhunter](/articles/dagshell-orbic-rcl400-custom-firmware-guide-2026/#funciones-complementarias)
3. **Añade RayScout mediante el acceso administrativo USB autorizado que ya tengas.** Usa la [guía de instalación de RayScout](/articles/install-rayscout-orbic-rc400l/) para el concentrador ARMv7 y un panel solo por USB. Esa configuración se abre en `http://127.0.0.1:8090` en el ordenador conectado. Un servicio RayScout estándar asociado al Wi-Fi usa la dirección de la tabla. Lee [la descripción general de RayScout](/articles/rayscout-orbic-rc400l-rf-monitoring/) antes de añadir un sensor Bluetooth o una fuente GPS.
4. **Reinicia y repite las comprobaciones.** Comprueba la página de administración original, la grabación de Rayhunter y el estado de DagShell. Reinicia RayScout manualmente si usaste la guía solo USB. Un panel accesible demuestra que el servicio web responde. Una marca de tiempo de grabación más reciente, el estado de red actualizado y nuevas observaciones comprueban las tres rutas de datos.

**Define claramente el alcance de la instalación.** Los procedimientos documentados de los proyectos usan vías de acceso privilegiado a Orbic. Una unidad preconfigurada con Rayhunter y DagShell ofrece una referencia para los dos primeros paneles. El procedimiento USB de RayScout presupone que ya existe acceso administrativo por USB. Si tu unidad no tiene ese acceso, empieza con la demostración simulada.

## Comprueba los servicios con poca carga

Usa tu propio punto de acceso y una disposición de red conocida. En RayScout, busca una observación reciente de ese punto de acceso. En DagShell, comprueba la ruta y el estado del hotspot. En Rayhunter, anota la hora de la grabación activa y las alertas heurísticas con nombre. Compara los resultados con tu configuración conocida sin cambiar los ajustes durante la prueba.

**Los puertos distintos no aíslan las radios.** RayScout consulta las interfaces AT del módem y lee Rayhunter por su interfaz HTTP local. Algunas interfaces del módem se solapan con DagShell. Si los resultados se detienen o se vuelven incoherentes, detén las consultas adicionales al módem y vuelve a comprobar Rayhunter por separado. Compara después de cada cambio y anota versiones y síntomas. [Colector celular de RayScout](https://github.com/anubisdarkwatch/RayScout/blob/v1.0.1/orbic-hub/internal/collectors/cell.go) · [Configuración del dispositivo DagShell](https://github.com/dagnazty/DagShell/blob/main/orbic_fw_c/device_config.h)

Si fallan los tres paneles, vuelve a abrir la página administrativa original de Orbic en `http://192.168.1.1` y comprueba el Wi-Fi y la puerta de enlace. Si falla solo uno, verifica el esquema y el puerto y luego comprueba si el servicio está activo. [Instrucciones de administración estándar de Verizon](https://www.verizon.com/support/knowledge-base-232789/)

Usa las [preguntas frecuentes sobre compatibilidad de dispositivos Rayhunter](/articles/how-to-flash-rayhunter-devices-complete-guide/#preguntas-sobre-dispositivos-y-compatibilidad) para identificar un hotspot, la [guía de solución de problemas de Rayhunter](/articles/advanced-rayhunter-techniques-troubleshooting-2026/) ante fallos de grabación y la [guía de análisis de seguridad de Rayhunter](/articles/rayhunter-security-analysis-best-practices-2026/) para interpretar los hallazgos. Una alerta es una pista que debes investigar. Una ejecución sin avisos no descarta la vigilancia. [Hallazgos de EFF en las primeras implementaciones](https://www.eff.org/deeplinks/2025/09/rayhunter-what-we-have-found-so-far)

## Pide una configuración base preparada si la necesitas

STS Collective ofrece tres opciones pertinentes para pedir un Orbic. Elige RayScout cuando haya una opción de DagShell y confirma el firmware, la etiqueta del hardware y los accesorios incluidos antes de comprar. Usa **SIMEONONSECURITY** para obtener hasta un 20 % de descuento en artículos que cumplan los requisitos.

- [Orbic RC400L preparado con Rayhunter y DagShell](https://stscollective.com/discount/SIMEONONSECURITY?redirect=%2Fproducts%2Forbic-rcl400-rayhunter-dagshell-hotspot)
- [Orbic con selección de estado y firmware](https://stscollective.com/discount/SIMEONONSECURITY?redirect=%2Fproducts%2Forbic-rc400l-rayhunter-firmware-condition)
- [Orbic RC400L de caja abierta con opciones de firmware](https://stscollective.com/discount/SIMEONONSECURITY?redirect=%2Fproducts%2Frayhunter-cell-site-simulator-imsi-catcher-stingray-detector-orbic-rc400l)

Prepara una configuración base en torno a la primera pregunta que quieras responder. Usa Rayhunter para la señalización celular, DagShell para la configuración del hotspot y RayScout para observar redes inalámbricas cercanas. Guarda las grabaciones y los datos de ubicación en local hasta revisar su contenido.
