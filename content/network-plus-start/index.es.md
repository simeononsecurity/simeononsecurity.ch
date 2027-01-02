---
title: "Curso de CompTIA Network+ N10-009 y laboratorios de solución de problemas"
date: 2023-07-28
toc: true
draft: false
description: "Practica la resolución de fallos de N10-009 con laboratorios progresivos, una prueba final de tres fallos, transcripciones y un ejercicio de retorno IPv6."
lastmod: 2027-01-02
genre: ["CompTIA Network+", "N10-009", "Redes", "Curso de certificación"]
tags: ["CompTIA Network+", "N10-009", "laboratorio de red", "conceptos de red", "implementación de red", "operaciones de red", "seguridad de red", "solución de problemas de red", "preparación de examen"]
course_landing: true
course_keywords: ["solución de problemas de red"]
cover: "/img/cover/A_cartoon_illustration_of_a_person_holding_a_Network.webp"
coverAlt: "Una ilustración de dibujos animados de una persona que sostiene una insignia de certificación Network+, rodeada de dispositivos de red y cables, que representa el curso de dominio de Network+."
coverCaption: "Impulsa tu carrera en redes"
---

**El examen N10-009 tiene cinco dominios.** Consulta los objetivos oficiales para verificar cada tema antes de programar tu examen. Este curso es una guía de estudio, no un sustituto de la práctica de configuración supervisada.

| Dominio | Peso | Enfoque de estudio |
|---|---:|---|
| **Conceptos de red** | 23% | Protocolos, direccionamiento, puertos y arquitectura |
| **Implementación de red** | 20% | Enrutamiento, conmutación, inalámbrico e instalación física |
| **Operaciones de red** | 19% | Monitoreo, documentación, servicios y recuperación |
| **Seguridad de red** | 14% | Acceso, segmentación, endurecimiento y amenazas |
| **Solución de problemas de red** | 24% | Método, aislamiento de fallas, herramientas y evidencia |

## Recursos

Consulta el [PDF de N10-009, versión 6.0](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652) para ver los nombres actuales de los temas. El enlace de AzureEdge que aparece abajo lleva a la versión 4.0.

- [Consejos para aprobar los exámenes CompTIA](/articles/tips-and-tricks-for-passing-comptia-exams/)
- [Examen de práctica de Network+](/network-plus-practice-test/)
- [Objetivos oficiales del examen Network+ N10-009](https://comptiacdn.azureedge.net/webcontent/docs/default-source/exam-objectives/comptia-network-n10-009-exam-objectives-%284-0%29-%281%29.pdf?sfvrsn=f31cc6c4_4)
- [Videos de Network Plus de Professor Messer](https://www.youtube.com/watch?v=As6g6IXcVa4&list=PLG49S3nxzAnlCJiCrOYuRYb6cne864a7G/)
- [Recursos de aprendizaje adicionales](/recommendations/learning_resources/)

## Dominio 1: Conceptos de red (23%)

{{< figure src="networking-fundamentals-osi-model.webp" alt="Un gráfico informativo que muestra nodos de red interconectados e ilustra las capas del modelo OSI y sus funciones. Cada capa tiene un código de color y una etiqueta, lo que crea una guía visual para entender las capas y sus interacciones." caption="Recorrer las capas de red: una guía visual de los fundamentos del modelo OSI." >}}

### [seguimiento de paquetes OSI y redes virtuales](/network-plus/networking-fundamentals-osi-model-topologies-network-types/) {#introducción-a-los-fundamentos-de-redes}

- Introducción a la importancia de los fundamentos de redes
- Panorama del modelo OSI y los conceptos de encapsulación
- Exploración de las topologías de red y sus características
- Explicación detallada de las siete capas del modelo OSI
- Funciones, protocolos y ejemplos asociados a cada capa
- Énfasis en el papel de la encapsulación durante la transmisión de datos
- Exploración de varias topologías de red: bus, estrella, anillo, malla e híbrida
- Ventajas, desventajas y casos de uso de cada topología
- Análisis del impacto de la topología en el rendimiento de la red y la tolerancia a fallas
- Comparación de LAN, WAN, MAN, PAN y WLAN
- Comprensión del alcance y los casos de uso típicos de cada tipo de red
- Diferenciación entre redes cliente-servidor y entre pares
- Rastrear ICMP y HTTP a través de un router, verificar la recuperación del enlace y comparar diseños de red modernos

[Identifica una asignación de VLAN incorrecta](/network-plus/networking-fundamentals-osi-model-topologies-network-types/#find-virtual-switch-vlan-mismatch)

[Comprueba qué protege un túnel GRE (objetivos 1.4 y 1.8)](/network-plus/networking-fundamentals-osi-model-topologies-network-types/#verify-gre-forwarding-and-ipsec-protection)

### [Cables, conectores y direccionamiento IP (en inglés)](https://simeononsecurity.com/network-plus/cables-connectors-ip-addressing-guide/) {#cables-conectores-y-direccionamiento-ip}

- Panorama de los distintos tipos de cable y su uso adecuado
- Explicación de los conectores, los estándares de terminación y los tipos de fibra
- Configuración de subredes y comprensión de los esquemas de direccionamiento IP

### [Puertos, protocolos y servicios de red (en inglés)](https://simeononsecurity.com/network-plus/mastering-network-ports-protocols-guide-secure-communication-networking/) {#puertos-protocolos-y-servicios-de-red}

- Explicación de los puertos y protocolos comunes y sus aplicaciones
- Presentación de alternativas cifradas para la comunicación segura
- Comprensión de los tipos de protocolo IP y de la diferencia entre orientado a conexión y sin conexión

### [Servicios de red, DHCP, DNS y hora segura](/network-plus/network-services-connectivity-options-architecture/) {#servicios-de-red-opciones-de-conectividad-y-arquitectura}

- Exploración de los servicios DHCP, DNS y NTP y sus funciones
- [Comparar las pruebas del cliente, el agente y el servidor cuando falla una concesión DHCP](/network-plus/network-services-connectivity-options-architecture/#locate-failed-dhcp-lease)
- [Comprueba la vigencia, el desfase y la autenticación de una muestra horaria](/network-plus/network-services-connectivity-options-architecture/#verify-authenticated-time-source)
- [Comprueba DNSSEC con una conexión cifrada](/network-plus/network-services-connectivity-options-architecture/#check-dnssec-over-encrypted-dns)
- [Diagnostica una respuesta DNS negativa en caché](/network-plus/network-services-connectivity-options-architecture/#diagnose-cached-negative-dns-answer)
- Comprensión de la arquitectura básica de redes corporativas y de centro de datos
- Resumen de los conceptos de nube y las opciones de conectividad
- Explicación de los distintos tipos de conexión en redes de área de almacenamiento
- Análisis de las tecnologías Fibre Channel, FCoE e iSCSI

### [Computación en la nube y conceptos de infraestructura (en inglés)](https://simeononsecurity.com/network-plus/cloud-computing-infrastructure-concepts/) {#computación-en-la-nube-y-conceptos-de-infraestructura}

- Comprensión de los modelos de implementación: público, privado, híbrido y comunitario
- Explicación de los modelos de servicio: SaaS, IaaS, PaaS y DaaS
- Introducción a la infraestructura como código y su importancia en la automatización
- Exploración de las implicaciones de seguridad en la computación en la nube y la multitenencia
- Comprensión de los conceptos de elasticidad y escalabilidad en las redes
- Énfasis en la importancia de las medidas de seguridad de red


## Dominio 2: Implementación de red (20%)

{{< figure src="network-devices-management.webp" alt="Una imagen que muestra a un técnico de redes administrando un panel de control con varios dispositivos de red, como enrutadores, conmutadores y puntos de acceso. El técnico conecta cables, configura ajustes y optimiza el rendimiento de la red. Los dispositivos tienen etiquetas y códigos de color para mayor claridad." caption="Dominar la red: gestión eficiente de los dispositivos de red." >}}

### [Introducción a los dispositivos de red (en inglés)](https://simeononsecurity.com/network-plus/introduction-to-networking-devices-roles-features-comparison/) {#introducción-a-los-dispositivos-de-red}

- Panorama de los dispositivos de red y sus funciones
- Explicación de los conmutadores de capa 2, enrutadores, concentradores, puntos de acceso y otros
- Comparación de varios dispositivos de red y sus características

### [Tecnologías y conceptos de enrutamiento](/network-plus/routing-technologies-concepts/)

- [Verifica el retraso de la cola de salida](/network-plus/routing-technologies-concepts/#verify-egress-queue-delay)

- Comprensión de los protocolos de enrutamiento dinámico: RIP, OSPF, EIGRP, BGP
- Explicación de los protocolos de enrutamiento de estado de enlace, vector de distancia e híbridos
- Configuración y uso del enrutamiento estático y las rutas predeterminadas

### [Colas, conformación y control de tasa con QoS (en inglés)](https://simeononsecurity.com/network-plus/bandwidth-management-qos-networkplus-certification-exam-guide/) {#gestión-de-ancho-de-banda-y-qos}

- [Calcula la cola de una ráfaga y elige cómo limitar la tasa (en inglés)](https://simeononsecurity.com/network-plus/bandwidth-management-qos-networkplus-certification-exam-guide/#shape-or-police-a-traffic-burst)

- Introducción a la gestión de ancho de banda y la conformación del tráfico
- Explicación de los principios y técnicas de la calidad de servicio (QoS)
- Implementación de QoS para priorizar el tráfico de red

### [Funciones y configuraciones de la conmutación Ethernet (en inglés)](https://simeononsecurity.com/network-plus/ethernet-switching-vlans-port-configurations-security/) {#funciones-y-configuraciones-de-la-conmutación-ethernet}

- Configuración e implementación de VLAN y VLAN de voz
- Explicación de las configuraciones de puerto, el etiquetado y la agregación
- Implementación de la seguridad de puertos, la duplicación de puertos y las tramas jumbo

### [Asociaciones ARP y verificación de conflictos IPv6](/network-plus/address-resolution-protocol-arp-neighbor-discovery-protocol-ndp/) {#protocolo-de-resolución-de-direcciones-arp-y-protocolo-de-descubrimiento-de-vecinos}

- Comprensión de ARP y su papel en la resolución de direcciones IP a direcciones MAC
- Explicación del protocolo de descubrimiento de vecinos (NDP) en redes IPv6
- Solución de problemas comunes relacionados con ARP y NDP

[Compara la evidencia ARP de DHCP y de direcciones estáticas](/network-plus/address-resolution-protocol-arp-neighbor-discovery-protocol-ndp/#compare-dai-binding-evidence)

[Verifica la recuperación tras un conflicto de direcciones IPv6](/network-plus/address-resolution-protocol-arp-neighbor-discovery-protocol-ndp/#verify-ipv6-address-conflict)

### [Estándares y tecnologías inalámbricas](/network-plus/network-plus-course-wireless-standards-technologies/)

- Exploración de los distintos estándares 802.11: a, b, g, n, ac, ax
- Frecuencias, alcance y agregación de canales en redes inalámbricas
- Panorama de los tipos de antena, los estándares de cifrado y las configuraciones de SSID

### [Tecnologías celulares y comunicación inalámbrica (en inglés)](https://simeononsecurity.com/network-plus/network-plus-course-cellular-technologies-wireless-communication/) {#tecnologías-celulares-y-comunicación-inalámbrica}

- Comprensión de las tecnologías celulares: CDMA, GSM, LTE, 3G, 4G, 5G
- Exploración de los conceptos de MIMO y MU-MIMO en la comunicación inalámbrica
- Análisis de los avances y las implicaciones de las redes celulares


## Dominio 3: Operaciones de red (19%)

{{< figure src="network-performance-monitoring.webp" alt="Una imagen que muestra un centro de operaciones de red (NOC) con varias pantallas que presentan métricas de rendimiento, registros y datos de sensores ambientales en tiempo real. Los técnicos monitorean y gestionan el rendimiento de la red y atienden cualquier problema. El NOC está bien organizado y equipado con herramientas de monitoreo avanzadas." caption="Optimizar el rendimiento de la red: dentro del centro de operaciones de red (NOC)." >}}

### [Monitoreo y gestión del rendimiento (en inglés)](https://simeononsecurity.com/network-plus/network-plus-course-performance-monitoring-management/) {#monitoreo-y-gestión-del-rendimiento}
- Introducción a las métricas de rendimiento y los sensores
- Comprensión de las métricas de rendimiento de dispositivos y chasis
- Monitoreo de la temperatura, el uso de CPU y la memoria
- Métricas de red: ancho de banda, latencia y fluctuación
- Panorama de SNMP (Protocolo simple de administración de red)
- Uso de traps, OID y MIB para el monitoreo

### [Registros y registro de eventos de red (en inglés)](https://simeononsecurity.com/network-plus/network-plus-course-understanding-importance-network-logs-logging/) {#registros-y-registro-de-eventos-de-red}
- Importancia de los registros de los dispositivos de red
- Las revisiones de registros y su relevancia
- Tipos de registros: registros de tráfico, registros de auditoría, syslog
- Niveles de registro y niveles de gravedad
- Estadísticas y estado de las interfaces y su interpretación
- Monitoreo de errores o alertas de las interfaces

### [Factores ambientales y sensores (en inglés)](https://simeononsecurity.com/network-plus/environmental-factors-sensors-network-monitoring/) {#factores-ambientales-y-sensores}
- Monitoreo de factores ambientales: temperatura, humedad, electricidad
- Importancia de monitorear las inundaciones y su impacto en la red
- Las líneas base y su relevancia en el monitoreo de red
- Panorama de los datos de NetFlow para el análisis de red
- Seguimiento del tiempo de actividad y de inactividad de la red

### [Planes, procedimientos y políticas (en inglés)](https://simeononsecurity.com/network-plus/network-plus-course-plans-procedures-policies/) {#planes-procedimientos-y-políticas}
- Introducción a los planes y procedimientos en las operaciones de red
- La gestión de cambios y su papel en el mantenimiento de la estabilidad de la red
- Plan de respuesta a incidentes, plan de recuperación ante desastres y plan de continuidad del negocio
- El ciclo de vida de los sistemas y su impacto en las operaciones de red
- Procedimientos operativos estándar (SOP) para la gestión de red

### [Documentación y políticas (en inglés)](https://simeononsecurity.com/network-plus/network-plus-course-documentation-policies-network-management/) {#documentación-y-políticas}
- Importancia de los documentos y las políticas de la organización
- Panorama de la documentación común: diagramas de red, diagramas de cableado
- Informes de estudios de sitio e informes de auditoría y evaluación
- Configuraciones de línea base y su papel en la gestión de red
- Comprensión de los acuerdos comunes: NDA, SLA, MOU

### [Disponibilidad y resiliencia de la red (en inglés)](https://simeononsecurity.com/network-plus/network-availability-resilience-enhancement/) {#disponibilidad-y-resiliencia-de-la-red}
- Explicación de los conceptos de alta disponibilidad (HA) y recuperación ante desastres (DR)
- El balanceo de carga y su papel para garantizar la disponibilidad de la red
- Uso de múltiples rutas y de la formación de equipos de NIC para la redundancia
- Hardware redundante y agrupamiento en clústeres para mejorar la resiliencia de la red
- Soporte de instalaciones e infraestructura para el tiempo de actividad de la red

### [Respaldo y restauración (en inglés)](https://simeononsecurity.com/network-plus/network-plus-course-backup-restore-network-stability-resilience/) {#respaldo-y-restauración}
- Importancia del respaldo y la restauración de los dispositivos de red
- Respaldo y restauración del estado y la configuración de los dispositivos
- Comprensión de los distintos sitios de recuperación: frío, tibio, caliente y nube
- Implementación de mecanismos de redundancia y alta disponibilidad (HA)
- MTTR, MTBF, RTO y RPO en las operaciones de red

## Dominio 4: Seguridad de red (14%)

{{< figure src="network-security-administration.webp" alt="Una imagen que ilustra a un administrador de red configurando un firewall de red, aplicando listas de control de acceso (ACL) y gestionando actualizaciones de parches y firmware en dispositivos de red. El administrador trabaja con diligencia para mejorar la seguridad de la red y protegerse contra vulnerabilidades." caption="Reforzar la seguridad de la red: la vigilancia del administrador en acción." >}}

### [Técnicas de endurecimiento de red (en inglés)](https://simeononsecurity.com/network-plus/network-plus-course-network-hardening-techniques/) {#técnicas-de-endurecimiento-de-red}
- Introducción al endurecimiento de red
- Buenas prácticas para el endurecimiento de red
- Protección de SNMP (Protocolo simple de administración de red)
- Implementación de Router Advertisement (RA) Guard
- Configuración de la seguridad de puertos y la inspección dinámica de ARP
- Vigilancia del plano de control y VLAN privadas

### [Seguridad física y su importancia (en inglés)](https://simeononsecurity.com/network-plus/network-plus-course-importance-of-physical-security/) {#seguridad-física-y-su-importancia}
- Comprensión de la relevancia de la seguridad física
- Implementación de buenas prácticas para la seguridad física
- Protección de los puertos de conmutador y desactivación de servicios innecesarios
- Cambio de las contraseñas predeterminadas y aplicación de la complejidad de contraseñas
- Implementación de DHCP snooping y cambio de la VLAN predeterminada

### [Actualizaciones del firmware y aplicación de parches (en inglés)](https://simeononsecurity.com/network-plus/network-plus-course-firmware-and-patch-management/) {#gestión-de-parches-y-firmware}
- Importancia de la gestión de parches y firmware en la seguridad de red
- Buenas prácticas para gestionar parches y actualizaciones de firmware
- Configuración de listas de control de acceso y acceso basado en roles
- Comprensión de las reglas de firewall y la denegación implícita y explícita
- Consideraciones y buenas prácticas de seguridad inalámbrica

### [Seguridad inalámbrica y acceso de IoT](/network-plus/network-plus-course-wireless-security-iot-access/)
- Implementación del filtrado MAC y de una ubicación adecuada de las antenas
- Configuración de niveles de potencia apropiados para las redes inalámbricas
- Configuración del aislamiento de clientes inalámbricos y del aislamiento de la red de invitados
- Comprensión de las claves precompartidas (PSK) y de EAP (Protocolo de autenticación extensible)
- Exploración del geofencing y el portal cautivo para reforzar la seguridad inalámbrica
- Consideraciones para el acceso de IoT y la protección de los dispositivos IoT

### [Métodos de detección y prevención (en inglés)](https://simeononsecurity.com/network-plus/network-plus-course-detection-prevention-methods/) {#métodos-de-detección-y-prevención}
- Exploración de varios métodos de detección para la seguridad de red
- Implementación de la detección por cámara y la detección de movimiento
- Uso de etiquetas de activos y mecanismos de detección de manipulación
- La capacitación de empleados y su papel en la prevención
- Implementación de hardware de control de acceso, como lectores de credenciales y biometría
- Importancia de cerrar con llave los bastidores, los gabinetes y los vestíbulos de control de acceso

### [Eliminación y saneamiento de activos (en inglés)](https://simeononsecurity.com/network-plus/network-plus-course-asset-disposal-sanitization-network-security/) {#eliminación-y-saneamiento-de-activos}
- Buenas prácticas para la eliminación de activos en la seguridad de red
- Realización de restablecimientos de fábrica y borrado de configuraciones
- Saneamiento de los dispositivos antes de su eliminación para garantizar la seguridad de los datos
- Métodos adecuados para eliminar los activos de red de forma segura


## Dominio 5: Solución de problemas de red (24%)

{{< figure src="network-troubleshooting-technician.webp" alt="Una imagen que muestra a un técnico de redes usando herramientas de diagnóstico, como un probador de cables y una laptop con herramientas de software de red, para solucionar y resolver problemas de conectividad de red. El técnico está rodeado de un bastidor de red y cables." caption="La solución de problemas de red en acción: un técnico resuelve problemas de conectividad." >}}

### [Metodología de solución de problemas de red](/network-plus/network-troubleshooting-methodology/)

- Introducción a la solución de problemas de red
- Identificar el problema: reunir información, consultar a los usuarios y determinar los síntomas
- Establecer una teoría de la causa probable: considerar varios enfoques y usar el modelo OSI
- Probar la teoría para determinar la causa: confirmar o replantear las teorías
- Establecer un plan de acción: resolver el problema e identificar los posibles efectos
- Implementar la solución o escalar: corregir el problema o escalarlo según sea necesario
- Verificar la funcionalidad completa del sistema: asegurar que el problema esté resuelto e implementar medidas preventivas
- Documentar los hallazgos, las acciones, los resultados y las lecciones aprendidas. Comprueba que el usuario completa la tarea original antes de cerrar la incidencia.
- [Planifica una reparación con reversión clara](/network-plus/network-troubleshooting-methodology/#plan-a-scoped-repair)

### [Solución de problemas de conectividad de cables (en inglés)](https://simeononsecurity.com/network-plus/network-plus-course-troubleshooting-cable-connectivity-issues/) {#solución-de-problemas-de-conectividad-de-cables}
- Consideraciones comunes de los cables: rendimiento, velocidad y distancia
- Comprensión de los cables blindados y sin blindaje, los cables para plenum y para montante
- Exploración de las aplicaciones de los cables: cables de consola y de reversión, cables cruzados y Power over Ethernet
- Solución de problemas comunes de cables: atenuación, interferencia, pinout incorrecto, puertos defectuosos, circuito abierto o corto y más
- Herramientas esenciales para la solución de problemas de cables: engarzadora de cables, herramienta de punción, generador de tonos, probador de cables y más

### [Herramientas de red, recuperación y vecinos de enlace](/network-plus/network-plus-course-network-software-tools-commands/) {#herramientas-y-comandos-de-software-de-red}
- Exploración de herramientas esenciales de software de red: analizador de WiFi, analizador de protocolos, probador de velocidad de ancho de banda y más
- Comprensión de las herramientas de línea de comandos: ping, ipconfig/ifconfig/ip, nslookup/dig, traceroute/tracert y más
- Comandos básicos de las plataformas de red para la solución de problemas: `show interface`, `show config`, `show route` y más. Comprueba la sintaxis del sistema operativo del dispositivo antes de ejecutar el comando.
- Consideraciones al usar herramientas y comandos de software de red: revisión de la configuración de los dispositivos, tablas de enrutamiento y más
[Verifica qué conmutador está conectado al enlace ascendente](/network-plus/network-plus-course-network-software-tools-commands/#verify-uplink-neighbor)

### [Solución de problemas generales de red (en inglés)](https://simeononsecurity.com/network-plus/network-plus-course-troubleshooting-general-networking-issues/) {#solución-de-problemas-generales-de-red}
- Problemas comunes de red: colisiones, tormentas de difusión, direcciones MAC e IP duplicadas, enrutamiento asimétrico y más
- Técnicas de solución de problemas para casos específicos: bucles de conmutación, bucles de enrutamiento, problemas del servidor DHCP y más
- Consideraciones sobre el rendimiento de la red y líneas base
- Atención de problemas relacionados con la seguridad: ajustes de firewall, servicios, puertos y direcciones bloqueados y más
- Exploración de los desafíos de DNS, NTP, BYOD y funciones con licencia

## Laboratorio progresivo N10-009

Usa **Cisco Packet Tracer**, la última versión estable que no sea beta y que se ofrece a través de Cisco Networking Academy. La línea base usa solo dispositivos integrados de Packet Tracer. No se necesita descargar ninguna imagen de IOS. Mantén el proyecto aislado de las redes de producción.

**Requisitos previos:** una computadora compatible con la versión actual de Packet Tracer, una cuenta gratuita de Cisco Networking Academy y permiso para instalar software y guardar archivos de proyecto.

**Tiempo:** planea de 20 a 30 horas para los 29 puntos de control y 3 horas para el final práctico.

### Topología

```text
Nube de Internet
     |
    R2
     |
    R1
     |
    SW1 ===== SW2 ---- SRV1
     |         | \
   PC-A      PC-B AP1 )) LAP1
                   AP2 )) IOT1
```

- **R1** enruta las VLAN del campus y se conecta con R2 a través de `10.255.0.0/30`.
- **R2** representa el borde de la WAN. Su loopback `198.51.100.1/32` representa un objetivo de prueba externo.
- **SW1** y **SW2** usan dos enlaces para el trabajo posterior de VLAN, árbol de expansión y agregación.
- **AP1** presta servicio al SSID del personal en la VLAN 10. **AP2** presta servicio al SSID de IoT en la VLAN 40.
- **PC-A**, **PC-B**, **LAP1** e **IOT1** proporcionan los puntos finales de prueba.
- **SRV1** se conecta a SW2 en la VLAN 30 con `10.10.30.10/24`. Proporciona los servicios compatibles de Packet Tracer a medida que las lecciones los agregan.

### Plan de direccionamiento

| Segmento | Prefijo IPv4 | Prefijo de documentación IPv6 | Puerta de enlace |
|---|---|---|---|
| **VLAN 10 Usuarios** | `10.10.10.0/24` | `2001:db8:10::/64` | `.1` y `::1` |
| **VLAN 20 Voz** | `10.10.20.0/24` | `2001:db8:20::/64` | `.1` y `::1` |
| **VLAN 30 Servidores** | `10.10.30.0/24` | `2001:db8:30::/64` | `.1` y `::1` |
| **VLAN 40 IoT** | `10.10.40.0/24` | `2001:db8:40::/64` | `.1` y `::1` |
| **VLAN 99 Gestión** | `10.10.99.0/24` | `2001:db8:99::/64` | `.1` y `::1` |
| **R1 a R2** | `10.255.0.0/30` | `2001:db8:255::/64` | R1 `.1`, R2 `.2` |

El bloque `2001:db8::/32` está reservado para documentación. El laboratorio lo usa para evitar colisiones con asignaciones IPv6 reales.

La configuración inicial comprueba la conectividad IPv4 con R2. Configura la dirección IPv6 de tránsito reservada para R2 en el [ejercicio de ruta de retorno IPv6 (en inglés)](https://simeononsecurity.com/network-plus/network-plus-course-troubleshooting-general-networking-issues/#verify-an-ipv6-return-path-objectives-21-and-53) opcional, con una copia separada del proyecto.

### Obtener Packet Tracer de forma legal

1. Crea una cuenta de Cisco Networking Academy o usa una existente.
2. Inscríbete en el curso gratuito [Curso de iniciación a Cisco Packet Tracer](https://www.netacad.com/courses/getting-started-cisco-packet-tracer/1000) de Cisco.
3. Descarga el instalador estable más reciente que no sea beta desde el curso. No uses ningún espejo, instalador compartido ni imagen de IOS de terceros.
4. Instala el paquete para tu sistema operativo, acepta la licencia de Cisco e inicia sesión.
5. Abre **Help > About**. Registra la versión en `00-environment.md`.

### Inventario de dispositivos

Agrega estos dispositivos integrados:

| Nombre en el laboratorio | Dispositivo de Packet Tracer | Cantidad |
|---|---|---:|
| **R1, R2** | Enrutador 2911 | 2 |
| **SW1, SW2** | Conmutador 2960 | 2 |
| **SRV1** | Server-PT | 1 |
| **PC-A, PC-B** | PC-PT | 2 |
| **LAP1** | Laptop-PT | 1 |
| **AP1, AP2** | AccessPoint-PT | 2 |
| **IOT1** | Cualquier dispositivo final IoT inalámbrico | 1 |

### Mapa exacto de puertos

| Puerto del dispositivo | Puerto conectado | Función |
|---|---|---|
| **R1 G0/0** | R2 G0/0 | Tránsito enrutado |
| **R1 G0/1** | SW1 G0/1 | Enlace troncal 802.1Q del campus |
| **SW1 G0/2** | SW2 G0/1 | Enlace troncal 802.1Q entre conmutadores |
| **SW1 F0/1** | PC-A F0 | Acceso a la VLAN 10 |
| **SW2 F0/1** | SRV1 F0 | Acceso a la VLAN 30 |
| **SW2 F0/2** | PC-B F0 | Acceso a la VLAN 10 |
| **SW2 F0/3** | AP1 Puerto 0 | Acceso del personal a la VLAN 10 |
| **SW2 F0/4** | AP2 Puerto 0 | Acceso de IoT a la VLAN 40 |
| **LAP1 Wireless0** | Radio de AP1 | Inalámbrico del personal |
| **IOT1 wireless** | Radio de AP2 | Inalámbrico de IoT |

Usa enlaces de cobre directos para todas las conexiones cableadas. Packet Tracer gestiona el cruce dependiente del medio Ethernet en estos modelos de dispositivo.

### Configuración base del enrutador

Introduce esta configuración en R1:

```console
enable
configure terminal
hostname R1
no ip domain-lookup
ipv6 unicast-routing
interface g0/0
 description Transit_to_R2
 ip address 10.255.0.1 255.255.255.252
 ipv6 address 2001:db8:255::1/64
 no shutdown
interface g0/1
 no shutdown
interface g0/1.10
 encapsulation dot1Q 10
 ip address 10.10.10.1 255.255.255.0
 ipv6 address 2001:db8:10::1/64
interface g0/1.20
 encapsulation dot1Q 20
 ip address 10.10.20.1 255.255.255.0
 ipv6 address 2001:db8:20::1/64
interface g0/1.30
 encapsulation dot1Q 30
 ip address 10.10.30.1 255.255.255.0
 ipv6 address 2001:db8:30::1/64
interface g0/1.40
 encapsulation dot1Q 40
 ip address 10.10.40.1 255.255.255.0
 ipv6 address 2001:db8:40::1/64
interface g0/1.99
 encapsulation dot1Q 99
 ip address 10.10.99.1 255.255.255.0
 ipv6 address 2001:db8:99::1/64
ip route 0.0.0.0 0.0.0.0 10.255.0.2
end
copy running-config startup-config
```

Introduce esta configuración en R2:

```console
enable
configure terminal
hostname R2
no ip domain-lookup
interface g0/0
 description Transit_to_R1
 ip address 10.255.0.2 255.255.255.252
 no shutdown
interface loopback0
 ip address 198.51.100.1 255.255.255.255
ip route 10.10.0.0 255.255.0.0 10.255.0.1
end
copy running-config startup-config
```

### Configuración base del conmutador

Introduce este bloque compartido en ambos conmutadores:

```console
enable
configure terminal
vlan 10
 name USERS
vlan 20
 name VOICE
vlan 30
 name SERVERS
vlan 40
 name IOT
vlan 99
 name MANAGEMENT
end
```

En SW1, introduce:

```console
configure terminal
hostname SW1
interface g0/1
 description Trunk_to_R1
 switchport mode trunk
 switchport trunk allowed vlan 10,20,30,40,99
interface g0/2
 description Trunk_to_SW2
 switchport mode trunk
 switchport trunk allowed vlan 10,20,30,40,99
interface f0/1
 description PC-A
 switchport mode access
 switchport access vlan 10
 spanning-tree portfast
interface vlan 99
 ip address 10.10.99.11 255.255.255.0
 no shutdown
ip default-gateway 10.10.99.1
end
copy running-config startup-config
```

En SW2, introduce:

```console
configure terminal
hostname SW2
interface g0/1
 description Trunk_to_SW1
 switchport mode trunk
 switchport trunk allowed vlan 10,20,30,40,99
interface f0/1
 description SRV1
 switchport mode access
 switchport access vlan 30
 spanning-tree portfast
interface f0/2
 description PC-B
 switchport mode access
 switchport access vlan 10
 spanning-tree portfast
interface f0/3
 description AP1_STAFF
 switchport mode access
 switchport access vlan 10
 spanning-tree portfast
interface f0/4
 description AP2_IOT
 switchport mode access
 switchport access vlan 40
 spanning-tree portfast
interface vlan 99
 ip address 10.10.99.12 255.255.255.0
 no shutdown
ip default-gateway 10.10.99.1
end
copy running-config startup-config
```

### Configuración de los puntos finales

Usa **Desktop > IP Configuration** en cada punto final:

| Punto final | Dirección IPv4 | Máscara | Puerta de enlace | DNS |
|---|---|---|---|---|
| **PC-A** | `10.10.10.10` | `255.255.255.0` | `10.10.10.1` | `10.10.30.10` |
| **PC-B** | `10.10.10.20` | `255.255.255.0` | `10.10.10.1` | `10.10.30.10` |
| **SRV1** | `10.10.30.10` | `255.255.255.0` | `10.10.30.1` | `10.10.30.10` |

Abre la pestaña **Config** de cada punto de acceso. Asigna a AP1 el SSID `LAB-STAFF` y a AP2 el SSID `LAB-IOT`. Selecciona WPA2-PSK cuando esté disponible. Crea una clave solo para el laboratorio y mantenla fuera de las capturas de pantalla que entregues. Une LAP1 a AP1 e IOT1 a AP2. Asigna a LAP1 `10.10.10.30/24` y a IOT1 `10.10.40.30/24` con las puertas de enlace de sus VLAN.

### Verificación de la línea base

Ejecuta:

```console
R1# show ip interface brief
R1# show ip route
SW1# show vlan brief
SW1# show interfaces trunk
SW2# show mac address-table dynamic
PC-A> ping 10.10.10.1
PC-A> ping 10.10.30.10
PC-A> tracert 198.51.100.1
```

Hechos esperados:

- R1 G0/0 y G0/1 muestran `up/up`.
- R1 lista rutas conectadas para las cinco VLAN y para `10.255.0.0/30`.
- SW1 y SW2 listan las VLAN 10, 20, 30, 40 y 99.
- Los enlaces troncales permiten las cinco VLAN.
- PC-A alcanza su puerta de enlace, SRV1 y el loopback de R2.
- El trazado hacia `198.51.100.1` pasa por `10.10.10.1` y `10.255.0.2`.

Guarda el archivo como `network-plus-n10-009-baseline.pkt`. Luego guarda una segunda copia para cada punto de control. No edites el archivo de línea base.

### Límites de Packet Tracer y ruta de evidencia suministrada

Packet Tracer no reproduce todas las tecnologías del N10-009. Usa el trabajo en vivo de Packet Tracer solo cuando el dispositivo elegido admita el comando o el servicio. Para el resto, usa la evidencia de muestra ya completada que aparece en la lección correspondiente.

| Tema | Ruta del curso |
|---|---|
| **Mapas de cables, niveles ópticos, OTDR, presupuestos de PoE** | Analiza la evidencia de capa física suministrada. No afirmes haber hecho una medición simulada. |
| **Temperatura, humedad, agua, energía y NetFlow** | Analiza las muestras y los umbrales suministrados en formato CSV. |
| **LTE, 5G, estudios reales de RF** | Analiza los datos de radio y de estudios de sitio suministrados. |
| **IAM en la nube, facturación, conectividad directa** | Usa el diseño local en papel y el archivo de políticas de rutas suministrado. No se requiere ninguna cuenta de nube ni ningún cargo. |
| **SNMPv3, NTS, PTP, syslog TLS, RADIUS avanzado** | Usa las transcripciones de comandos y las muestras de eventos suministradas cuando Packet Tracer no incluya la función. |
| **VRRP, balanceadores de carga, clústeres, energía, sitios de recuperación** | Usa el registro de dominios de falla suministrado. Ejecuta solo la conmutación por error de enlace y de ruta en Packet Tracer. |
| **Acceso físico, cámaras, credenciales, eliminación, falla de firmware** | Usa registros ficticios. No trates la eliminación de un proyecto como control físico ni como saneamiento de medios. |

### Preparación de la línea base

1. Construye el inventario exacto de dispositivos y el mapa de puertos.
2. Aplica las configuraciones de los enrutadores y los conmutadores.
3. Aplica los ajustes de los puntos finales y de la red inalámbrica.
4. Ejecuta todos los comandos de verificación de la línea base.
5. Corrige cualquier discrepancia antes de empezar el punto de control 1.
6. Guarda la línea base de solo lectura y exporta las configuraciones de los dispositivos.

**Evidencia esperada de la línea base:** cada punto final alcanza su puerta de enlace. PC-A alcanza SRV1. R1 alcanza R2 en `10.255.0.2`. La tabla MAC del conmutador lista cada punto final conectado en el puerto de acceso esperado.

**Artefacto de la línea base:** guarda `00-topology.png`, `00-address-plan.md`, `00-connectivity.txt` y las configuraciones exportadas. Registra el nombre y la versión del simulador.

### Reglas de los puntos de control

Cada lección produce un artefacto numerado. Cada artefacto debe incluir:

- **Registro de cambios** con el propósito, los dispositivos afectados, el riesgo y el paso de reversión
- **Evidencia previa** de un comando, una captura, un diagrama, un contador o un registro
- **Evidencia de la falla** de la falla controlada asignada
- **Evidencia de recuperación** después de retirar la falla
- **Declaración de limpieza** que nombre la instantánea restaurada o el cambio aprobado que se conserva

Un punto de control se aprueba cuando la evidencia esperada coincide, la falla se diagnostica a partir de la evidencia, el servicio vuelve después de la limpieza y existe el artefacto nombrado.

## Final práctico

Empieza desde una copia de `network-plus-n10-009-baseline.pkt`. Usa estas tres fallas fijas para que un estudiante no necesite un compañero:

1. En SW2, introduce `interface g0/1` y `switchport trunk allowed vlan 10,20,40,99`.
2. En PC-A, abre **Desktop > IP Configuration** y reemplaza la puerta de enlace predeterminada por `10.10.10.254`.
3. En R2, elimina `ip route 10.10.0.0 255.255.0.0 10.255.0.1` y agrega `ip route 10.10.0.0 255.255.0.0 Null0`.

Aplica una falla a la vez sin leer los pasos de reparación que aparecen abajo. Guarda cada copia con falla. Diagnostica y repara cada una con el método del curso.

1. Abre un ticket y registra el alcance, los usuarios afectados, los límites de seguridad y la hora de inicio.
2. Dibuja la ruta esperada de los paquetes.
3. Reúne evidencia de interfaces, VLAN, rutas, direcciones, resolución de nombres y servicios.
4. Clasifica al menos dos teorías. Prueba primero la teoría menos invasiva.
5. Repara cada causa confirmada mediante un registro de cambios escrito.
6. Verifica el tráfico de usuarios, el tráfico de gestión, los registros, la hora y el monitoreo después de la reparación.
7. Restaura la instantánea limpia y repite las pruebas básicas de conectividad.

**Entrega:** `final-ticket.md`, `final-topology.png`, `final-before.txt`, `final-captures.pcapng`, `final-changes.md`, `final-after.txt` y `final-configs/`.

**Diagnósticos esperados:** la falla 1 aísla SRV1 mientras el tráfico de la VLAN 10 sigue cruzando el enlace troncal. La falla 2 detiene a PC-A más allá de su subred local. La falla 3 permite que el tráfico salga de R1 pero rompe la ruta de retorno desde R2.

**Comprobación de la reparación:** restaura la lista permitida de SW2 a `10,20,30,40,99`, la puerta de enlace de PC-A a `10.10.10.1`, elimina la ruta Null0 de R2 y restaura `ip route 10.10.0.0 255.255.0.0 10.255.0.1`. Repite los comandos de la línea base y compara la salida con `00-connectivity.txt`.

**Criterio de aprobación:** identifica las tres fallas, evita cambios no relacionados, conserva la evidencia de antes y de después, restaura todos los servicios requeridos, explica la ruta de cada paquete y vuelve al estado exacto de la línea base.

### Examen práctico final con evidencias proporcionadas

Elige esta **opción de análisis de registros** para el examen de tres fallas si no dispones de un simulador o de una captura de paquetes. Cada fila representa una prueba independiente que parte del estado de referencia sin fallas. PC-A y PC-B usan la VLAN 10. SRV1 usa la VLAN 30 y la interfaz de bucle local pertenece a R2. Aplica los objetivos 2.1, 2.2, 5.1, 5.3 y 5.5. Antes de consultar los diagnósticos esperados de la sección anterior, anota una falla probable, una hipótesis alternativa y una comprobación para cada fila.

| Prueba | Observaciones durante la falla |
|---|---|
| **A** | PC-A llega a PC-B y a su propia puerta de enlace, pero no a SRV1. El enlace troncal de SW1 permite la VLAN 30. La lista de VLAN permitidas en el enlace troncal de SW2 incluye las VLAN 10, 20, 40 y 99. El puerto de acceso de SRV1 está activo en la VLAN 30. |
| **B** | PC-A llega a PC-B y a la puerta de enlace de referencia por dirección. La puerta de enlace configurada en PC-A difiere de la de referencia. En el segmento local se observan solicitudes ARP sin respuesta para la puerta de enlace configurada. PC-A no llega a SRV1 por dirección, pero PC-B sí. |
| **C** | PC-A llega a SRV1 y R1 llega a la interfaz de bucle local de R2. R2 registra la llegada de una solicitud de eco de PC-A. La ruta que selecciona R2 para PC-A es la ruta resumida por `Null0`. PC-A no recibe respuesta. |

**Compara las evidencias.** A apunta a una restricción del enlace troncal, aunque por ese mismo enlace pasa el tráfico de la VLAN 10. B apunta a una puerta de enlace incorrecta en PC-A, aunque el equipo llega al enrutador correcto en el segmento local. C demuestra que la solicitud llegó a R2. La selección de la ruta de retorno hace que se descarte la respuesta. Por tanto, en esta prueba sí existe una ruta de ida.

**Verifica cada reparación.** En A, espera encontrar la VLAN 30 en ambas listas y obtener resultados satisfactorios en las pruebas desde PC-A y PC-B hasta SRV1. En B, la puerta de enlace configurada debe coincidir con la de referencia y PC-A debe llegar a SRV1 por dirección. En C, R2 debe seleccionar la interfaz de tránsito de R1 como siguiente salto hacia PC-A y PC-A debe recibir una respuesta de la interfaz de bucle local. Una prueba satisfactoria por dirección confirma que el destino es accesible. Si el acceso al servicio por nombre sigue fallando, comprueba el DNS y el servicio por separado.

**Entrega las evidencias de los registros.** Si no exportas la captura, usa **`final-packet-evidence.txt`** en lugar de **`final-captures.pcapng`**. Etiqueta cada fragmento con `supplied` si te lo proporcionaron u `observed` si lo observaste directamente. Anota el punto de recopilación, la dirección, el resultado y los límites de las conclusiones. Si solo utilizas las evidencias proporcionadas, dibuja la topología y documenta los resultados y las configuraciones que esperas después de la reparación. Para aprobar el ejercicio, explica las tres fallas y escribe las comprobaciones previstas para cada reparación. Marca la restauración del servicio y la limpieza de las instantáneas como pendientes de prueba hasta observar ambas en el simulador.

## Alcance actual del examen

La lista oficial de objetivos del N10-009 incluye cinco dominios: Conceptos de red con 23%, Implementación de red con 20%, Operaciones de red con 19%, Seguridad de red con 14% y Solución de problemas de red con 24%. Consulta el documento de la organización emisora antes de reservar un examen.

- [Objetivos del examen CompTIA Network+ N10-009](https://comptiacdn.azureedge.net/webcontent/docs/default-source/exam-objectives/comptia-network-n10-009-exam-objectives-%284-0%29-%281%29.pdf?sfvrsn=f31cc6c4_4)
- [Objetivos vigentes de CompTIA Network+ N10-009, versión 6.0 (PDF)](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652)
- [Prefijo de documentación IPv6, RFC 3849](https://www.rfc-editor.org/rfc/rfc3849)

## Cobertura de los objetivos numerados de N10-009

Consulta esta tabla junto con el PDF de la versión 6.0 en «Alcance actual del examen». Cada enlace lleva a una lección del tema numerado. Revisa los subtemas en el PDF y anota qué ejemplos quedan fuera del simulador.

| Objetivo | Lecciones y contenido |
|---|---|
| 1.1 Modelo de referencia OSI | [Introducción a los fundamentos de redes](/network-plus/networking-fundamentals-osi-model-topologies-network-types/) |
| 1.2 Dispositivos, aplicaciones y funciones | [Introducción a los dispositivos de red (en inglés)](https://simeononsecurity.com/network-plus/introduction-to-networking-devices-roles-features-comparison/), [Servicios de red, opciones de conectividad y arquitectura](/network-plus/network-services-connectivity-options-architecture/), [Gestión de ancho de banda y QoS (en inglés)](https://simeononsecurity.com/network-plus/bandwidth-management-qos-networkplus-certification-exam-guide/) |
| 1.3 Conceptos y conectividad en la nube | [Computación en la nube y conceptos de infraestructura (en inglés)](https://simeononsecurity.com/network-plus/cloud-computing-infrastructure-concepts/), [Servicios de red, opciones de conectividad y arquitectura](/network-plus/network-services-connectivity-options-architecture/) |
| 1.4 Puertos, protocolos, servicios y tipos de tráfico | [Puertos, protocolos y servicios de red (en inglés)](https://simeononsecurity.com/network-plus/mastering-network-ports-protocols-guide-secure-communication-networking/) |
| 1.5 Medios de transmisión y transceptores | [Cables, conectores y direccionamiento IP (en inglés)](https://simeononsecurity.com/network-plus/cables-connectors-ip-addressing-guide/), [Solución de problemas de conectividad de cables (en inglés)](https://simeononsecurity.com/network-plus/network-plus-course-troubleshooting-cable-connectivity-issues/) |
| 1.6 Topologías, arquitecturas y tipos de red | [Introducción a los fundamentos de redes](/network-plus/networking-fundamentals-osi-model-topologies-network-types/), [Servicios de red, opciones de conectividad y arquitectura](/network-plus/network-services-connectivity-options-architecture/) |
| 1.7 Direccionamiento de red IPv4 | [Cables, conectores y direccionamiento IP (en inglés)](https://simeononsecurity.com/network-plus/cables-connectors-ip-addressing-guide/) |
| 1.8 Entornos de red modernos | [Computación en la nube y conceptos de infraestructura (en inglés)](https://simeononsecurity.com/network-plus/cloud-computing-infrastructure-concepts/), [Servicios de red, opciones de conectividad y arquitectura](/network-plus/network-services-connectivity-options-architecture/), [Técnicas de endurecimiento de red (en inglés)](https://simeononsecurity.com/network-plus/network-plus-course-network-hardening-techniques/) |
| 2.1 Tecnologías de enrutamiento | [Tecnologías y conceptos de enrutamiento](/network-plus/routing-technologies-concepts/) |
| 2.2 Tecnologías y funciones de conmutación | [Funciones y configuraciones de la conmutación Ethernet (en inglés)](https://simeononsecurity.com/network-plus/ethernet-switching-vlans-port-configurations-security/) |
| 2.3 Dispositivos y tecnologías inalámbricas | [Estándares y tecnologías inalámbricas](/network-plus/network-plus-course-wireless-standards-technologies/), [Seguridad inalámbrica y acceso de IoT](/network-plus/network-plus-course-wireless-security-iot-access/) |
| 2.4 Instalaciones físicas | [Factores ambientales y sensores (en inglés)](https://simeononsecurity.com/network-plus/environmental-factors-sensors-network-monitoring/), [Seguridad física y su importancia (en inglés)](https://simeononsecurity.com/network-plus/network-plus-course-importance-of-physical-security/) |
| 3.1 Procesos y procedimientos de la organización | [Planes, procedimientos y políticas (en inglés)](https://simeononsecurity.com/network-plus/network-plus-course-plans-procedures-policies/), [Documentación y políticas (en inglés)](https://simeononsecurity.com/network-plus/network-plus-course-documentation-policies-network-management/), [Gestión de parches y firmware (en inglés)](https://simeononsecurity.com/network-plus/network-plus-course-firmware-and-patch-management/) |
| 3.2 Tecnologías de supervisión de redes | [Monitoreo y gestión del rendimiento (en inglés)](https://simeononsecurity.com/network-plus/network-plus-course-performance-monitoring-management/), [Registros y registro de eventos de red (en inglés)](https://simeononsecurity.com/network-plus/network-plus-course-understanding-importance-network-logs-logging/), [Herramientas y comandos de software de red](/network-plus/network-plus-course-network-software-tools-commands/) |
| 3.3 Conceptos de recuperación ante desastres | [Disponibilidad y resiliencia de la red (en inglés)](https://simeononsecurity.com/network-plus/network-availability-resilience-enhancement/), [Respaldo y restauración (en inglés)](https://simeononsecurity.com/network-plus/network-plus-course-backup-restore-network-stability-resilience/) |
| 3.4 Servicios de red IPv4 e IPv6 | [Servicios de red, opciones de conectividad y arquitectura](/network-plus/network-services-connectivity-options-architecture/), [Protocolo de resolución de direcciones (ARP) y protocolo de descubrimiento de vecinos](/network-plus/address-resolution-protocol-arp-neighbor-discovery-protocol-ndp/), [Cables, conectores y direccionamiento IP (en inglés)](https://simeononsecurity.com/network-plus/cables-connectors-ip-addressing-guide/) |
| 3.5 Métodos de acceso y gestión de redes | [Técnicas de endurecimiento de red (en inglés)](https://simeononsecurity.com/network-plus/network-plus-course-network-hardening-techniques/), [Seguridad inalámbrica y acceso de IoT](/network-plus/network-plus-course-wireless-security-iot-access/), [Herramientas y comandos de software de red](/network-plus/network-plus-course-network-software-tools-commands/) |
| 4.1 Conceptos básicos de seguridad de redes | [Técnicas de endurecimiento de red (en inglés)](https://simeononsecurity.com/network-plus/network-plus-course-network-hardening-techniques/), [Seguridad física y su importancia (en inglés)](https://simeononsecurity.com/network-plus/network-plus-course-importance-of-physical-security/) |
| 4.2 Ataques de red e impacto | [Seguridad inalámbrica y acceso de IoT](/network-plus/network-plus-course-wireless-security-iot-access/), [Técnicas de endurecimiento de red (en inglés)](https://simeononsecurity.com/network-plus/network-plus-course-network-hardening-techniques/), [Solución de problemas generales de red (en inglés)](https://simeononsecurity.com/network-plus/network-plus-course-troubleshooting-general-networking-issues/) |
| 4.3 Funciones de seguridad y defensas de red | [Técnicas de endurecimiento de red (en inglés)](https://simeononsecurity.com/network-plus/network-plus-course-network-hardening-techniques/), [Gestión de parches y firmware (en inglés)](https://simeononsecurity.com/network-plus/network-plus-course-firmware-and-patch-management/), [Seguridad inalámbrica y acceso de IoT](/network-plus/network-plus-course-wireless-security-iot-access/) |
| 5.1 Metodología de resolución de problemas | [Metodología de solución de problemas de red](/network-plus/network-troubleshooting-methodology/) |
| 5.2 Problemas de cableado e interfaces físicas | [Solución de problemas de conectividad de cables (en inglés)](https://simeononsecurity.com/network-plus/network-plus-course-troubleshooting-cable-connectivity-issues/), [Herramientas y comandos de software de red](/network-plus/network-plus-course-network-software-tools-commands/) |
| 5.3 Problemas de servicios de red | [Servicios de red, opciones de conectividad y arquitectura](/network-plus/network-services-connectivity-options-architecture/), [Solución de problemas generales de red (en inglés)](https://simeononsecurity.com/network-plus/network-plus-course-troubleshooting-general-networking-issues/) |
| 5.4 Problemas de rendimiento | [Monitoreo y gestión del rendimiento (en inglés)](https://simeononsecurity.com/network-plus/network-plus-course-performance-monitoring-management/), [Solución de problemas generales de red (en inglés)](https://simeononsecurity.com/network-plus/network-plus-course-troubleshooting-general-networking-issues/) |
| 5.5 Herramientas o protocolos adecuados | [Herramientas y comandos de software de red](/network-plus/network-plus-course-network-software-tools-commands/), [Metodología de solución de problemas de red](/network-plus/network-troubleshooting-methodology/) |

### Subtemas adicionales de la versión 6.0

Al revisar los puntos indicados del documento oficial de la versión 6.0, consulta también estas lecciones.

| Punto del objetivo | Lecciones de referencia |
|---|---|
| 3.2 Duplicación de puertos y versiones de SNMP | [Funciones y configuraciones de la conmutación Ethernet (en inglés)](https://simeononsecurity.com/network-plus/ethernet-switching-vlans-port-configurations-security/), [Técnicas de endurecimiento de red (en inglés)](https://simeononsecurity.com/network-plus/network-plus-course-network-hardening-techniques/) |
| 3.5 VPN sin cliente, de túnel dividido y de túnel completo, servidores de salto y gestión dentro o fuera de banda | [Servicios de red, opciones de conectividad y arquitectura](/network-plus/network-services-connectivity-options-architecture/), [Herramientas y comandos de software de red](/network-plus/network-plus-course-network-software-tools-commands/) |
| 4.1 Sistemas señuelo y ubicación de los datos | [Métodos de detección y prevención (en inglés)](https://simeononsecurity.com/network-plus/network-plus-course-detection-prevention-methods/), [Documentación y políticas (en inglés)](https://simeononsecurity.com/network-plus/network-plus-course-documentation-policies-network-management/) |
| 4.2 Salto de VLAN, búsqueda de información en la basura y observación por encima del hombro | [Métodos de detección y prevención (en inglés)](https://simeononsecurity.com/network-plus/network-plus-course-detection-prevention-methods/), [Seguridad física y su importancia (en inglés)](https://simeononsecurity.com/network-plus/network-plus-course-importance-of-physical-security/) |
| 5.4 Itinerancia inalámbrica | [Estándares y tecnologías inalámbricas](/network-plus/network-plus-course-wireless-standards-technologies/) |
| 5.5 Generador de tonos y localizador visual de fallos | [Solución de problemas de conectividad de cables (en inglés)](https://simeononsecurity.com/network-plus/network-plus-course-troubleshooting-cable-connectivity-issues/) |

## Alcance del examen de práctica

El banco de Network+ enlazado contiene 68 preguntas. Las lecciones y las tablas de esta página abarcan más temas. El banco por sí solo no demuestra que se cubran todos los objetivos de N10-009. Usa los objetivos oficiales como lista de control y anota un ejemplo resuelto o una decisión de diagnóstico por cada tema que marques como estudiado.
