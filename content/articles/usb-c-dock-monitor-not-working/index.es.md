---
title: "La base USB-C carga el portátil, pero el monitor sigue en negro"
date: 2026-12-29
lastmod: 2026-12-29
toc: true
draft: true
description: "Comprueba la carga, los datos USB y el vídeo por separado si la base USB-C carga el portátil y el monitor sigue en negro."
genre: ["Hardware informático"]
tags: ["USB-C", "Bases de conexión", "Monitores externos", "DisplayPort Alt Mode"]
cover: "/img/cover/usb-c-dock-monitor-not-working.webp"
coverAlt: "Ilustración de un portátil conectado a una base USB-C y a un monitor externo en negro"
coverCaption: ""
---

Maya conecta su portátil Windows a una base USB-C alimentada con un cable de repuesto. El icono de batería indica carga. El teclado funciona. El monitor HDMI muestra **Sin señal**. El cable encaja y cumple dos funciones. ¿Se ha estropeado la base? Empieza por el cable original. Si la imagen vuelve con el original, desaparece con el repuesto y vuelve al conectar el original otra vez, el fallo sigue al repuesto en este montaje.

El escritorio de Maya es un caso ficticio. La tabla muestra resultados de un modelo de software sin conexión. Repite la secuencia en tu equipo para distinguir problemas de cable, monitor, puerto y modo de pantalla.

## Comprueba el recorrido de la señal antes de cambiar cables

Maya conecta un solo monitor. Identifica el puerto USB-C del portátil, el puerto de conexión al equipo de la base, la salida HDMI de la base y la entrada HDMI 1 del monitor. El manual del portátil indica que ese puerto admite el **modo alternativo DisplayPort**. El de la base indica que la salida HDMI recibe DisplayPort nativo por USB-C. La fuente de la base sigue conectada.

El recorrido es **puerto de vídeo USB-C del portátil → cable a la base → salida HDMI de la base → cable HDMI → entrada HDMI 1 del monitor**. Solo cambia el cable que va al portátil. Otro puerto USB-C de la base puede servir para periféricos o para alimentación. Otro puerto del portátil puede tener distintas funciones. Identifica los puertos en los manuales. Microsoft cita tanto el modo alternativo del puerto como las capacidades del cable al explicar una conexión de pantalla limitada. [Guía de Microsoft para problemas de USB-C](https://support.microsoft.com/en-us/windows/fix-usb-c-problems-in-windows-f4e0e529-74f5-cdae-3194-43743f30eed2)

Antes de culpar al cable, Maya selecciona HDMI 1. Con el mismo cable HDMI y la misma entrada prueba una fuente HDMI que funciona y verifica que la imagen se mantenga estable. Si no aparece, prueba otro cable HDMI u otra entrada antes de volver a la base. Una imagen desde la fuente independiente valida ese tramo en el modo probado. Quedan por comprobar la conversión de la base y la conexión al portátil. [Solución de problemas de un monitor en Microsoft](https://support.microsoft.com/en-us/windows/hardware/display-graphics/troubleshoot-external-monitor-connections-in-windows)

## Comprueba tres funciones en la misma conexión

Maya separa las pruebas porque el conector reúne tres mecanismos. **USB Power Delivery (USB PD)** regula lo que ofrece la base y lo que solicita el portátil. El icono de batería solo indica si el equipo está cargando en ese momento. Maya desconecta su cargador independiente y empieza por debajo del límite de carga configurado. El teclado verifica la comunicación USB básica. Que se registren las pulsaciones no demuestra que haya una conexión SuperSpeed.

En este montaje, el vídeo necesita el modo alternativo DisplayPort. Transmite vídeo nativo por líneas de alta velocidad ausentes en un cable solo para datos USB 2.0 y carga. La cifra de potencia no acredita esas líneas. [Información de USB-IF sobre Power Delivery](https://www.usb.org/usb-charger-pd) · [Preguntas frecuentes de VESA sobre DisplayPort por USB-C](https://www.displayport.org/faq/) · [Especificación USB-IF de cables y conectores Type-C, versión 2.5](https://www.usb.org/document-library/usb-type-cr-cable-and-connector-specification-release-24)

Maya comprueba en el manual que la base admita conectarse al equipo por USB 2.0. Después marca los cables:

- **A:** El cable original con todas las funciones, que da imagen en la prueba de referencia.
- **B:** El repuesto especificado solo para datos USB 2.0 y carga, sin vídeo.

1. **Empieza con A.** Mantén conectado un monitor. Pulsa **Windows + P** y selecciona **Extender**. Si aparece el monitor, usa una resolución y una frecuencia compatibles con la base y el monitor, por ejemplo, 1920 × 1080 a 60 Hz. Comprueba la imagen antes de continuar. Si A nunca da imagen, pasa a las ramas de fallo.
2. **Anota tres resultados.** Comprueba el indicador de carga. Escribe una línea en un editor con el teclado con cable conectado a la base. Mueve una ventana al monitor externo y verifica la imagen.
3. **Cambia solo el cable al portátil.** Cambia A por B y repite las tres pruebas sin tocar la entrada del monitor ni el cable HDMI. Reconecta A y repite. Si Windows cambia la proyección al reconectar, elige **Extender** otra vez y anota el cambio.

## Interpreta el resultado A/B/A

**Simulación por software.** La base del modelo ofrece 65 W y el portátil indica carga a partir de 45 W. A tiene un límite de 100 W, datos USB y líneas DisplayPort. B tiene un límite de 60 W y datos USB 2.0, sin líneas DisplayPort. La potencia disponible es el menor valor entre la oferta de la base y el límite del cable. Las tres pasadas dan 65 W, 60 W y 65 W. Son límites calculados del modelo. La prueba se hizo solo por software, sin conectar portátil, base ni monitor.

| Cable al portátil | Carga | Datos USB | Vídeo |
| --- | --- | --- | --- |
| A, de la base | Sí | Registra pulsaciones | Imagen |
| B, USB 2.0 | Sí | Registra pulsaciones | Sin señal |
| A, reconectado | Sí | Registra pulsaciones | Imagen |

**Prueba de control.** Al limitar B a 15 W en el modelo, la carga pasa a No. El teclado sigue funcionando y el monitor sigue sin señal. Solo cambia la potencia disponible. En un equipo real, registra aparte la carga a baja potencia. Influyen la negociación, el estado de la batería y el uso del portátil.

La última A importa. La primera sirve de referencia. El fallo con B mientras funciona el teclado dirige la atención al vídeo. La última A recupera la imagen sin cambiar más hardware. El repuesto resulta inadecuado para este montaje. Su especificación de solo USB 2.0 explica por qué. Si obtienes lo mismo con un cable desconocido, consulta sus especificaciones y comprueba su estado para distinguir si carece de vídeo o está averiado.

Si la última A falla, recupera una referencia estable antes de culpar a B. Reconecta A, confirma la entrada y el modo de proyección y repite la prueba. Si con B tampoco funciona el teclado, comprueba si la base admite una conexión USB 2.0 al equipo y si el mismo teclado sigue funcionando con A. Si ambos fallos siguen a B, el cambio identifica la conexión que falla. Las especificaciones del cable y la base permiten atribuir el fallo de vídeo a la falta de líneas DisplayPort.

## Sigue la rama que corresponda a tus resultados

### A nunca da imagen

Repite la prueba con una fuente HDMI independiente. Si funciona, conecta la base con A y comprueba los puertos. Abre **Configuración → Sistema → Pantalla → Varias pantallas → Detectar**. Si Windows muestra el monitor, selecciona **Extender** y un modo de referencia compatible. Si no lo muestra, prueba una salida de vídeo del portátil que funcione o conecta la base a otro equipo cuyo puerto admita el modo exigido. Cambia una cosa por intento. Si antes funcionaba, sigue después la guía del fabricante para la base y el controlador gráfico. [Procedimiento de Microsoft para detectar una pantalla](https://support.microsoft.com/en-us/windows/how-to-use-multiple-monitors-in-windows-329c6962-5a4d-b481-7baa-bec9671f728a)

Antes de cambiar el software, confirma qué exige la base. La de Maya usa **modo alternativo DisplayPort nativo**. Una salida **DisplayLink** usa gráficos por USB y depende de software compatible en el equipo. Busca el controlador y los sistemas admitidos por el modelo. Algunas bases usan recorridos distintos según el puerto. Una base **Thunderbolt o USB4** puede transportar vídeo mediante túneles. Comprueba la compatibilidad del puerto, el cable y la base, incluida cualquier alternativa documentada para un puerto USB-C convencional. Identifica la salida antes de interpretar el A/B/A. [Gráficos DisplayLink de Synaptics](https://www.synaptics.com/products/displaylink-graphics) · [Información de USB-IF sobre USB4](https://www.usb.org/usb4) · [Introducción de Intel a Thunderbolt 4](https://www.intel.com/content/www/us/en/architecture-and-technology/thunderbolt/thunderbolt-4-vs-usb-c.html)

### Hay imagen en el modo de referencia, pero falla en el deseado

Mantén el cable al portátil que funciona y un solo monitor. Cambia la resolución y la frecuencia de una en una. En Windows, elige el monitor en **Configuración → Sistema → Pantalla → Pantalla avanzada** antes de ajustar su frecuencia. Si la imagen se pierde o falta un modo, vuelve al último ajuste estable. Verifica los límites de la base con el modo de vídeo del portátil y esa salida HDMI. Luego comprueba la entrada del monitor y la categoría del cable.

Por ejemplo, la certificación Premium High Speed HDMI cubre funciones como 4K a 60 Hz. Para 4K a 120 Hz, verifica que lo admita cada tramo, incluido si el tramo HDMI requiere un cable Ultra High Speed HDMI. Si la cadena funciona a 1080p y falla solo por encima, investiga la capacidad y estabilidad del enlace. [Pasos de Microsoft para ajustar la frecuencia](https://support.microsoft.com/en-us/windows/change-the-refresh-rate-on-your-monitor-in-windows-c8ea729e-0678-015c-c415-f806f04aae5a) · [Certificación de cables HDMI](https://www.hdmi.org/spec/premiumcable) · [Cable Ultra High Speed HDMI](https://www.hdmi.org/spec21sub/ultrahighspeedcable)

## Confirma la solución antes de añadir periféricos

Maya conserva A. Si necesita otro cable al portátil, busca compatibilidad explícita con vídeo y la potencia que requieren el portátil y la base. Verifica que Windows muestre el monitor, mueve una ventana a la pantalla con la resolución y frecuencia deseadas y repite al reconectar la base. Después conecta los periféricos uno por uno. El A/B/A le dice qué cable dejar de usar para vídeo y le da una referencia si el fallo regresa.

[Consulta las diferencias entre estándares y puertos USB](/articles/usb-standards-and-ports_-a-users-guide/).
