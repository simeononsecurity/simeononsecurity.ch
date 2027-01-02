---
title: "CompTIA Network+ N10-009: estándares inalámbricos y planificación de canales"
date: 2023-07-11
lastmod: 2027-01-02
toc: true
draft: false
description: "Compara los estándares Wi-Fi, las tasas PHY y el rendimiento. Planifica canales y evalúa la itinerancia con mediciones para N10-009."
genre: ["CompTIA Network+", "N10-009", "Redes informáticas", "Curso de certificación"]
tags: ["CompTIA Network+", "N10-009", "Estándares inalámbricos", "Laboratorio de redes", "Diagnóstico de problemas de red", "Preparación para el examen"]
cover: "/img/cover/A_cartoon_illustration_showcasing_different_wi.webp"
coverAlt: "Ilustración de dibujos animados que muestra diferentes dispositivos y señales de redes inalámbricas."
coverCaption: "Libere el poder de las redes inalámbricas"
archive-genres: ["Certificación informática", "Examen de certificación", "Normas inalámbricas", "Red", "Tecnologías inalámbricas"]
archive-tags: ["802.11a", "802.11ac", "802.11ax", "802.11b", "802.11g", "802.11n", "Buenas prácticas para redes inalámbricas", "Certificación de redes inalámbricas", "Configuraciones SSID", "Configuración de la red inalámbrica", "Examen de certificación Network", "Examen de redes inalámbricas", "Formación sobre redes inalámbricas", "Frecuencias", "Gama", "Normas de cifrado", "Normas inalámbricas", "Protocolos de redes inalámbricas", "Rendimiento de la red inalámbrica", "Resolución de problemas de redes inalámbricas", "Tecnología de redes inalámbricas", "Tecnologías inalámbricas", "Tipos de antena", "Vinculación de canales", "Wi-Fi 4", "Wi-Fi 5"]
---

{{< section-alias "click-here-to-return-to-the-network-plus-course-page" >}}

[Volver al curso de Network+](/network-plus-start)

Las redes inalámbricas juegan un papel crucial en nuestro mundo interconectado, permitiendo una comunicación y acceso a Internet sin interrupciones. Como parte del **Examen de Certificación CompTIA Network+**, es esencial entender varios estándares y tecnologías inalámbricas. En este artículo, exploraremos los **estándares 802.11**, frecuencias, rango, enlace de canales, tipos de antenas, estándares de encriptación y configuraciones SSID comúnmente utilizadas en redes inalámbricas.

______

## Exploración de diferentes estándares 802.11

Los estándares 802.11, comúnmente conocidos como Wi-Fi, definen las especificaciones de las redes de área local inalámbricas (WLAN).
Profundicemos en algunos de los estándares 802.11 más extendidos:

| Estándar | Año | Banda de frecuencia | Tasa física máxima (PHY) |
| --- | --- | --- | --- |
| 802.11a | 1999 | 5 GHz | 54 Mbit/s |
| 802.11b | 1999 | 2,4 GHz | 11 Mbit/s |
| 802.11g | 2003 | 2,4 GHz | 54 Mbit/s |
| 802.11n | 2009 | 2,4 GHz / 5 GHz | Hasta 600 Mbit/s |
| 802.11ac | 2013 | 5 GHz | Hasta 6,93 Gbit/s |
| 802.11ax (Wi-Fi 6) | 2019 (certificación) | 2,4 GHz / 5 GHz | Hasta 9,6 Gbit/s |
| 802.11ax (Wi-Fi 6E) | 2021 (certificación) | 6 GHz (extensión) | Hasta 9,6 Gbit/s |

IEEE publicó [802.11ac en 2013](https://ieeexplore.ieee.org/document/7797535/) y [802.11ax en 2021](https://standards.ieee.org/ieee/802.11ax/7180/). Los dos últimos años de la tabla indican el inicio de la [certificación Wi-Fi 6](https://www.wi-fi.org/news-events/newsroom/wi-fi-certified-6-delivers-new-wi-fi-era) y de la [certificación Wi-Fi 6E](https://www.wi-fi.org/news-events/newsroom/wi-fi-alliance-delivers-wi-fi-6e-certification-program). Wi-Fi 6E amplía 802.11ax a la banda de 6 GHz. Comprueba las reglas locales y la compatibilidad de los equipos antes de habilitarla. Las tasas de la tabla son máximos de la capa física. En un canal de 80 MHz, un cliente 802.11ac con un flujo espacial alcanza unos 433 Mbit/s PHY en condiciones ideales, incluso si el punto de acceso admite ocho flujos. El máximo teórico es de 6,93 Gbit/s con ocho flujos y 160 MHz. Compara la tasa negociada con el rendimiento de la aplicación y anota el ancho de canal, los flujos, las interferencias y la carga. [Tasas de 802.11ac](https://www.qualcomm.com/content/dam/qcomm-martech/dm-assets/documents/Research_IEEE802.11ac_The_Next_Evolution_of_Wi_Fi.v2.20120511.pdf)

______

## Frecuencias, alcance y vinculación de canales en redes inalámbricas

Las redes inalámbricas utilizan diferentes frecuencias, cada una con sus características únicas. Exploremos las frecuencias más comunes y su impacto en el alcance y la unión de canales.

### Frecuencias y alcance

- **2,4GHz**: Esta frecuencia es ampliamente utilizada y proporciona una mejor cobertura en distancias más largas. Sin embargo, es más susceptible a las interferencias de otros dispositivos, como microondas y teléfonos inalámbricos.

- **5GHz**: La frecuencia de 5 GHz ofrece una mayor velocidad de transmisión de datos y menos interferencias que la de 2,4 GHz. Sin embargo, tiene un alcance menor debido a la mayor atenuación de las señales en esta frecuencia.

- **6 GHz**. Wi-Fi 6E usa espectro y canales adicionales donde lo permiten las normas locales. Los dispositivos deben admitir 6 GHz. A igual potencia y en las mismas condiciones, 6 GHz suele alcanzar menos distancia a través de paredes que 2,4 GHz. Planifica los puntos de acceso a partir de un estudio del lugar.

### Canales

Las redes inalámbricas se dividen en canales, y los canales disponibles pueden variar en función del ámbito regulador.

**Impactos normativos**: Los distintos países tienen normativas específicas sobre el uso de frecuencias inalámbricas. Por ejemplo, en Estados Unidos, la Comisión Federal de Comunicaciones (FCC) regula las comunicaciones inalámbricas en la Parte 15 de su normativa.

**Vinculación de canales**: La vinculación de canales permite la agregación de varios canales para aumentar el ancho de banda total disponible para la transmisión de datos. Mejora el rendimiento de la red al permitir mayores velocidades de transmisión de datos.

______

## Resumen de tipos de antena, estándares de encriptación y configuraciones SSID

Las redes inalámbricas dependen de varios componentes, incluyendo antenas, estándares de encriptación y configuraciones SSID. Exploremos cada uno de estos componentes en detalle.

### Tipos de antena

Las redes inalámbricas utilizan diferentes tipos de antenas para transmitir y recibir señales. Los dos tipos más comunes son:

- **Omni**: Las antenas omnidireccionales irradian señales en todas direcciones, por lo que son adecuadas para proporcionar cobertura en una zona amplia.

- **Direccionales**: Las antenas direccionales enfocan las señales en una dirección específica, lo que permite conexiones de mayor alcance en una dirección concreta.

### Estándares de encriptación

Garantizar la seguridad de las redes inalámbricas es crucial. Los estándares de encriptación juegan un papel vital en la protección del tráfico de red frente a accesos no autorizados. Algunos de los estándares de encriptación más utilizados son:

Elige juntos la autenticación y el cifrado. Da preferencia a WPA3 en redes nuevas con clientes compatibles. Usa WPA2 con CCMP basado en AES si los clientes no admiten WPA3. Las variantes con WPA y TKIP que se describen abajo corresponden a redes antiguas.

| Modo | Autenticación habitual | Caso de uso |
|---|---|---|
| WPA2-Personal | Contraseña compartida (PSK) | Red pequeña con clientes compatibles |
| WPA3-Personal | SAE | Red personal nueva con clientes WPA3 |
| WPA2-Enterprise | 802.1X/EAP con un servidor de autenticación | Usuarios administrados con credenciales individuales |
| WPA3-Enterprise | 802.1X/EAP con protecciones WPA3 | Usuarios administrados con dispositivos e infraestructura compatibles |

Acceso WiFi Protegido (WPA)/WPA2 Personal: Las primeras redes WPA-Personal solían usar TKIP con una frase de paso compartida. En WPA2-Personal, usa CCMP con AES.

WPA/WPA2 Enterprise: Las primeras redes WPA-Enterprise también usaban TKIP, con 802.1X y un servidor de autenticación. En WPA2-Enterprise, usa CCMP con AES.

Mantén la autenticación y el cifrado recomendados aunque ocultes el SSID o filtres las direcciones MAC.

[Objetivos archivados de N10-009, versión 4.0 (PDF)](https://comptiacdn.azureedge.net/webcontent/docs/default-source/exam-objectives/comptia-network-n10-009-exam-objectives-%284-0%29-%281%29.pdf?sfvrsn=f31cc6c4_4)
- [Objetivos vigentes del N10-009 (PDF, 6.0)](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652)

### Configuraciones SSID

El identificador de conjunto de servicios (SSID) es un identificador único que distingue una red inalámbrica de otra. Existen diferentes configuraciones de SSID para satisfacer requisitos de red específicos:

- **Conjunto básico de servicios (BSS)**: Un BSS representa un único punto de acceso (AP) y los dispositivos cliente asociados.

- **Conjunto de servicios ampliado (ESS)**: Un ESS consiste en múltiples AP interconectados para formar una única red lógica.

- **Conjunto de servicios básicos independientes (Ad-hoc)**: Las redes ad-hoc permiten a los dispositivos establecer conexiones directas sin necesidad de un AP.

- **Itinerancia**: La itinerancia permite a los dispositivos cambiar sin problemas entre AP dentro del mismo ESS sin perder la conectividad.

______

En conclusión, comprender los estándares y las tecnologías inalámbricas es vital para los profesionales de redes que aspiran a sobresalir en el **Examen de Certificación CompTIA Network+**. Al explorar diferentes estándares 802.11, frecuencias, rango, enlace de canales, tipos de antena, estándares de encriptación y configuraciones SSID, las personas pueden construir una base sólida en los principios de redes inalámbricas.

Recuerde mantenerse al día de los últimos avances y normativas gubernamentales relacionadas con las tecnologías inalámbricas, ya que evolucionan rápidamente. Al dominar estos conceptos, estará bien equipado para diseñar, implementar y solucionar problemas de redes inalámbricas de forma eficaz.

¿Qué canal conviene elegir? Las mediciones de señal y ruido describen la calidad de la recepción. Usa un análisis del espectro para comprobar la ocupación de los canales y consulta el inventario de AP para ver los canales asignados a los AP cercanos. En otro ejemplo ficticio, cuatro AP próximos disponen de cuatro canales contiguos permitidos de 20 MHz cada uno dentro de un bloque de 80 MHz. Si asignas el bloque completo a cada AP, los cuatro tendrán que reutilizar el mismo canal. Empieza con un canal distinto de 20 MHz por AP. Antes de aprobar el plan, compara la tasa de transferencia efectiva, los reintentos y el tiempo de ocupación del canal en hora punta. [Guía de Cisco Meraki para redes Wi-Fi de alta densidad](https://documentation.meraki.com/Platform_Management/Dashboard_Administration/Design_and_Configure/Architectures_and_Best_Practices/Cisco_Meraki_Best_Practice_Design/High_Density_Wi-Fi_Deployments)

## Referencias

- [Comisión Federal de Comunicaciones de Estados Unidos (FCC)](https://www.fcc.gov/)
- [Certificaciones de Wi-Fi Alliance](https://www.wi-fi.org/)

## Identificar la red inalámbrica y el punto de acceso (objetivo 2.3)

El SSID nombra la red que ven los clientes. Un conjunto de servicios extendido admite varios puntos de acceso con el mismo SSID y un BSSID distinto por interfaz de radio. Redes cercanas sin relación también reutilizan nombres. Identifica el punto de acceso mediante BSSID, canal e inventario del controlador. Coincidir en SSID no demuestra una administración común.

### Planificar una segunda radio y verificar la itinerancia (objetivos 2.3 y 5.4)

Diseña en papel un segundo AP para el personal. Mantén separado el AP IoT del laboratorio compartido. En **infraestructura**, los clientes se asocian a un AP. Una red **ad hoc** conecta pares directamente. Una **malla** usa enlaces entre nodos como transporte de retorno. Un puente **punto a punto** une dos ubicaciones fijas, a menudo con antenas direccionales.

Un **AP autónomo** conserva su configuración. Un **AP ligero** recibe políticas del controlador central. Configura ambos AP de personal con el mismo identificador del conjunto de servicios extendido (ESSID) y seguridad compatible. Registra un BSSID diferente por radio.

- **Plan de canales.** En EE. UU., con 20 MHz en 2,4 GHz, comprueba el uso local y elige entre los canales sin solapamiento 1, 6 y 11. Si en un estudio ficticio el 1 está saturado, el 6 tiene uso moderado y el 11 está libre, empieza con un AP de 20 MHz en el 11 y vuelve a medir. Los canales más anchos consumen más espectro. La potencia por sí sola no indica un canal libre.
- **Normativa.** IEEE 802.11h incluye selección dinámica de frecuencia (DFS) y control de potencia de transmisión. En los canales de 5 GHz sujetos a esta regla, detectar radar exige cambiar de canal. Compara eventos de canal y horas de desconexión.
- **Selección de banda.** El AP anima a clientes compatibles a usar otra banda, por ejemplo 5 GHz. El cliente decide la asociación. Confirma la compatibilidad con 6 GHz de ambos antes de contar con esa capacidad.

**Caso de itinerancia.** Un portátil cambia de oficina. La señal sigue fuerte, cambia el BSSID y falla la autenticación. Revisa primero el perfil de seguridad y los registros de autenticación del segundo AP. Si la autenticación funciona y se pierde la puerta de enlace, compara las asignaciones VLAN. Para calcular la relación señal-ruido (SNR) en dB, resta el ruido en dBm de la potencia recibida en dBm. En el almacén resulta `−74 − (−89) = 15 dB`.

## Siguientes pasos

Continúa con [Tecnologías celulares y comunicación inalámbrica (en inglés)](https://simeononsecurity.com/network-plus/network-plus-course-cellular-technologies-wireless-communication/) o vuelve al [curso Network+](/network-plus-start/).

## Laboratorio progresivo, punto de control 09: estándares inalámbricos

Amplía la [topología compartida del curso](/network-plus-start/#laboratorio-progresivo-n10-009) en una copia aislada del simulador. Guarda el estado inicial con el nombre `09-before`.

**Objetivo y tareas.** Coloca AP1 y un segundo AP propuesto en un plano. Anota SSID, BSSID, banda, canal, ancho, seguridad, antena y tipo de cliente. Analiza seis muestras de RSSI, ruido y SNR. Explica 802.11h, la orientación de banda, la itinerancia y la diferencia entre AP autónomos y ligeros. Distingue la tasa PHY del rendimiento medido.

### Evidencia esperada

Guarda salidas de comandos, datos de paquetes, contadores, diagramas o registros que demuestren cada resultado. Compara los resultados observados con la topología y el plan de direcciones. Explica cada discrepancia antes de hacer cambios.

### Introducir un fallo y recuperarse

Pon los dos AP en el mismo canal ancho. Registra el riesgo de contención, revisa el plan y guarda el plano corregido.

### Entrega y criterio de aprobación

Entrega **`09-wireless-channel-plan.md`** con el objetivo, los nodos afectados, el riesgo, la reversión, las pruebas del estado inicial, el fallo, la recuperación y la limpieza.

**Aprobado:** El plan vincula ancho de canal, solapamiento, señal, ruido, antena, itinerancia y seguridad con los datos medidos.

[Punto de control anterior](/network-plus/address-resolution-protocol-arp-neighbor-discovery-protocol-ndp/) | [Punto de control siguiente](/network-plus/network-plus-course-wireless-security-iot-access/)

### Recorrido reproducible y ejemplo completado

Packet Tracer documenta la asociación. Para una medición de radio calibrada, haz un estudio de cobertura por separado. Para analizar radiofrecuencia, usa las muestras suministradas del plano: `Lobby -55/-92/37 dB, Office -62/-91/29 dB, Conference -67/-90/23 dB, Storage -74/-89/15 dB, Hall -59/-92/33 dB, Exterior -78/-88/10 dB`. Cada grupo contiene RSSI, ruido y SNR. Selecciona canales y anchos a partir de los datos pertinentes. Marca las muestras como suministradas.

**¿Qué canal conviene?** Las seis muestras describen la recepción. Usa un estudio de espectro y el inventario de AP para conocer la ocupación y los canales vecinos. En otro plano ficticio hay cuatro AP cercanos y cuatro canales contiguos permitidos de 20 MHz dentro de un bloque de 80 MHz. Si cada AP usa el bloque entero, todos reutilizan el mismo canal. Empieza con un canal de 20 MHz por AP y compara el rendimiento, las retransmisiones y el tiempo de uso del medio durante la hora de mayor carga. [Guía de Cisco Meraki para redes Wi-Fi de alta densidad](https://documentation.meraki.com/Platform_Management/Dashboard_Administration/Design_and_Configure/Architectures_and_Best_Practices/Cisco_Meraki_Best_Practice_Design/High_Density_Wi-Fi_Deployments)

### Referencias principales

- [Objetivos del examen CompTIA Network+ N10-009](https://comptiacdn.azureedge.net/webcontent/docs/default-source/exam-objectives/comptia-network-n10-009-exam-objectives-%284-0%29-%281%29.pdf?sfvrsn=f31cc6c4_4)
- [Norma IEEE 802.11](https://standards.ieee.org/ieee/802.11/10548/)
