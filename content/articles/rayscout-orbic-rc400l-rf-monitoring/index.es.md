---
title: "RayScout en Orbic RC400L: monitoreo de Wi-Fi y redes móviles"
date: 2026-12-03
lastmod: 2026-12-03
toc: true
draft: false
description: "Conoce cómo RayScout combina observaciones de Wi-Fi y redes móviles con alertas de EFF Rayhunter."
genre: ["Seguridad inalámbrica", "Privacidad", "Diagnóstico de redes"]
tags: ["RayScout", "Orbic RC400L", "Rayhunter", "monitoreo de Wi-Fi", "seguridad celular"]
cover: "/img/cover/rayscout-orbic-rc400l-rf-monitoring.webp"
coverAlt: "Ilustración editorial de un hotspot compacto junto a patrones separados de señal Wi-Fi y celular."
coverCaption: ""
---
RayScout convierte el Orbic RC400L en un panel local para observar redes Wi-Fi y celulares. El proyecto independiente en Go de AnubisDarkwatch funciona junto con EFF Rayhunter y obtiene algunas de sus alertas. Su mayor beneficio es el contexto. Ves el entorno inalámbrico cercano y los hallazgos de Rayhunter en un solo lugar. Después abres Rayhunter para revisar la grabación celular original. [Proyecto RayScout](https://github.com/anubisdarkwatch/RayScout)

Si investigas solo la vigilancia celular, empieza con Rayhunter. Añade RayScout cuando las observaciones Wi-Fi, las exportaciones con ubicación o los sensores Bluetooth opcionales ayuden a responder una pregunta concreta. Esta guía describe RayScout 1.0.1, publicada el 2 de diciembre de 2026. Las funciones indicadas proceden del código fuente etiquetado y de la documentación del proyecto. [RayScout 1.0.1](https://github.com/anubisdarkwatch/RayScout/releases/tag/v1.0.1)

## Qué observa RayScout

| Entrada | RC400L de fábrica | Qué esperar |
| --- | --- | --- |
| Wi-Fi | Sí | Observaciones de puntos de acceso de 2,4 y 5 GHz, con indicios del fabricante basados en prefijos de direcciones MAC. |
| Red celular | Sí | Información de celda del módem y un resumen independiente de las alertas de Rayhunter. |
| Bluetooth Low Energy | Añade un sensor | El módulo complementario XIAO ESP32-S3 documentado envía observaciones Bluetooth al concentrador. |
| GPS | Añade una fuente de ubicación | Un teléfono o módulo compatible aporta la posición para el registro geográfico. |
| LoRa | Añade hardware compatible | El relé Wio-SX1262 opcional envía alertas por radio. |

RayScout usa las utilidades de escaneo Wi-Fi del hotspot y consulta el módem periódicamente para obtener datos de celda. El escaneo Wi-Fi puede enviar tráfico de sondeo normal. El relé LoRa transmite cuando lo usas para alertas. El RC400L es un hotspot LTE. La compatibilidad de RayScout con campos celulares más recientes no añade una radio 5G al Orbic. [Documentación etiquetada de RayScout](https://github.com/anubisdarkwatch/RayScout/tree/v1.0.1) · [Manual del Orbic Speed 4G](https://orbic.us/cdn/shop/files/OrbicSpeed4G_UserGuide_2022_v2.pdf?v=3049508432229426286)

## Por qué conservar Rayhunter instalado

**Rayhunter analiza la señalización celular propia del hotspot** para encontrar patrones asociados con simuladores de estaciones base. **RayScout resume hallazgos seleccionados de Rayhunter** y los muestra junto con sus propias observaciones. Abre la grabación original en Rayhunter cuando necesites el nombre de la heurística, el momento o la captura. Un cambio de celda en RayScout y una alerta de Rayhunter son pruebas distintas. Ninguna identifica a quien opera un transmisor cercano. [Presentación de Rayhunter de EFF](https://www.eff.org/deeplinks/2025/03/meet-rayhunter-new-open-source-tool-eff-detect-cellular-spying) · [Hallazgos de EFF en las primeras implementaciones](https://www.eff.org/deeplinks/2025/09/rayhunter-what-we-have-found-so-far)

Supón que tu punto de acceso aparece con una segunda dirección de radio después de añadir un nodo mesh. RayScout te permite comparar las observaciones. Revisa el inventario de radios de tu router antes de considerar inesperada la nueva entrada. Si Rayhunter marca un evento celular en el mismo momento, examínalo y regístralo por separado. Una hora compartida no basta para relacionar ambos hechos.

## Consultar el panel y gestionar las exportaciones

Conéctate al Wi-Fi privado del Orbic y abre **`http://192.168.1.1:8090`** para RayScout o **`http://192.168.1.1:8080`** para Rayhunter. Ambos usan HTTP. Trata la red Wi-Fi del hotspot como límite de acceso y no expongas las interfaces en redes compartidas o públicas. El servidor de RayScout ofrece ajustes y acciones de exportación, además de observaciones. [Documentación del panel de RayScout](https://github.com/anubisdarkwatch/RayScout/tree/v1.0.1#accessing-the-dashboard-pc-vs-phone) · [Guía de la interfaz web de Rayhunter](https://efforg.github.io/rayhunter/using-rayhunter.html#the-web-ui)

RayScout ofrece exportaciones **WiGLE CSV, GeoJSON y KML**, además de cargas opcionales a servicios externos. Empieza con una exportación local. Revisa las coordenadas y los identificadores de radio antes de compartir los datos. Un registro recogido cerca de tus propios equipos aún puede incluir redes cercanas o relacionar tus observaciones con tu hogar o ruta de viaje. [Documentación etiquetada de RayScout](https://github.com/anubisdarkwatch/RayScout/tree/v1.0.1)

Para trabajar **solo en local**, deja vacías las credenciales de carga y bloquea el acceso a Internet antes de abrir **Live Map & Radar (mapa en directo y radar)**. La pestaña abre Street Map (mapa de calles) de forma predeterminada y solicita teselas externas cuando hay una ubicación disponible. La vista de radar RSSI funciona sin conexión. [Código fuente del mapa y radar de RayScout](https://github.com/anubisdarkwatch/RayScout/blob/v1.0.1/orbic-hub/internal/server/web/index.html)

## Elegir el siguiente paso

Empieza con la [guía de instalación de RayScout](/articles/install-rayscout-orbic-rc400l/) para ejecutar un panel simulado o añadir el concentrador a un RC400L que ya administras. Consulta el [laboratorio de privacidad Orbic con tres paneles](/articles/orbic-rc400l-rayhunter-dagshell-rayscout-privacy-lab/) para conocer la función de DagShell y el orden para verificar cada servicio. La [comparación de dispositivos Rayhunter](/articles/rayhunter-device-comparison-2026-complete-review/) cubre las opciones de hardware. La [guía de análisis de seguridad de Rayhunter](/articles/rayhunter-security-analysis-best-practices-2026/) explica cómo revisar las grabaciones.

**Aviso de tienda.** Para comprar un Orbic preparado, consulta el [anuncio de STS Collective con firmware seleccionable](https://stscollective.com/discount/SIMEONONSECURITY?redirect=%2Fproducts%2Forbic-rc400l-rayhunter-firmware-condition). Busca RayScout en los anuncios con opción de DagShell y confirma el firmware elegido antes de pedirlo. Usa **SIMEONONSECURITY** para obtener hasta un 20 % de descuento en artículos elegibles.
