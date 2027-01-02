---
title: "CompTIA Network+ N10-009: Herramientas de red, recuperación y vecinos de enlace"
date: 2023-07-29
toc: true
draft: false
description: "Comprueba la puerta de enlace y compara los registros LLDP de ambos extremos con el registro del cableado."
genre: ["CompTIA Network+", "N10-009", "Redes informáticas", "Curso de certificación"]
tags: ["CompTIA Network+", "N10-009", "Herramientas de red", "Laboratorio de redes", "Diagnóstico de problemas de red", "Preparación para el examen"]
cover: /img/cover/An_engaging_cartoon-style_illustration_showing_a_network_professional.webp
coverAlt: Una ilustración atractiva en estilo caricatura que muestra a un profesional de redes usando con confianza varias herramientas y comandos para solucionar problemas de una red.
coverCaption: ¡Potencia tus habilidades para solucionar problemas de red!
lastmod: 2027-01-02
archive-genres: ["Análisis WiFi", "Captura de Paquetes", "Certificación CompTIA Network+", "Configuración de Red", "Herramientas de Red", "Prueba de Ancho de Banda", "Utilidades de Línea de Comandos"]
archive-tags: ["Analizador de Protocolos", "Analizador NetFlow", "Analizador WiFi", "arp", "Certificación Network Plus", "Documentación y Capacitación", "Emulador de Terminal", "Escáner IP", "Herramientas de Software de Red", "hostname", "ipconfig", "iperf", "netstat", "nslookup", "ping", "Probador de Velocidad de Ancho de Banda", "route", "Servidor TFTP", "show config", "show interface", "show route", "Tablas de Enrutamiento", "traceroute"]
---

{{< section-alias "haz-clic-aquí-para-volver-a-la-página-del-curso-network-plus" >}}

[Haz Clic Aquí para Volver a la Página del Curso Network Plus](/network-plus-start)

En el campo de las redes, contar con las **herramientas de software de red** y **herramientas de línea de comandos** adecuadas puede marcar una diferencia significativa para solucionar problemas y gestionar redes de manera efectiva. Ya sea que te estés preparando para el Examen de Certificación CompTIA Network+ o simplemente busques mejorar tus habilidades en redes, entender estas herramientas y comandos es esencial. En este artículo, exploraremos las principales herramientas de software de red y herramientas de línea de comandos que todo profesional de redes debe conocer.

## Introducción

Los profesionales de redes dependen de una variedad de herramientas de software y utilidades de línea de comandos para diagnosticar problemas de red, analizar el tráfico de red y configurar dispositivos de red. Estas herramientas ayudan a monitorear el rendimiento de la red, identificar cuellos de botella y asegurar operaciones fluidas de la red. Vamos a profundizar en algunas de las herramientas de software de red y herramientas de línea de comandos más esenciales y ampliamente usadas en la industria.

______

## Herramientas de Software de Red

| Herramienta/Comando | Descripción |
|--------------------|-------------|
| **Analizador WiFi** | Un analizador WiFi es una herramienta usada para examinar y optimizar redes inalámbricas. Proporciona información detallada sobre puntos de acceso cercanos, intensidad de señal, interferencia de canales y otras métricas relevantes. Usando un analizador WiFi, los administradores de red pueden identificar los mejores canales para sus redes inalámbricas, detectar fuentes de interferencia y optimizar el rendimiento del WiFi. |
| **Analizador de Protocolos / Captura de Paquetes** | Un analizador de protocolos (también conocido como herramienta de captura de paquetes) se usa para capturar y analizar el tráfico de red a nivel de paquetes. Permite a los profesionales de redes inspeccionar paquetes individuales, analizar protocolos, solucionar problemas de red y realizar evaluaciones de seguridad de red. Analizadores de protocolos populares incluyen Wireshark y tcpdump, que ofrecen funciones extensas para capturar y analizar paquetes de red. |
| **Probador de Velocidad de Ancho de Banda** | Un probador de velocidad de ancho de banda mide la velocidad y calidad de una conexión a internet. Ayuda a evaluar el rendimiento de la red e identificar posibles limitaciones de ancho de banda. Herramientas como Ookla Speedtest y Fast.com son comúnmente usadas para medir velocidades de subida y bajada, latencia y otras métricas de rendimiento de red. |
| **Escáner de Puertos** | Un escáner de puertos es una herramienta de red usada para descubrir puertos abiertos en un sistema objetivo. Permite a los administradores de red evaluar la seguridad de su red identificando puertos abiertos que pueden ser vulnerables a ataques. Nmap es una herramienta popular y poderosa para escaneo de puertos que puede detectar puertos abiertos, identificar servicios que corren en esos puertos y proporcionar información sobre posibles vulnerabilidades. |
| **Servidor Trivial de Transferencia de Archivos (TFTP)** | Un servidor Trivial de Transferencia de Archivos (TFTP) permite la transferencia sencilla de archivos entre dispositivos de red. Se usa comúnmente para transferir archivos de configuración, actualizaciones de firmware y otros archivos relacionados con la red. Tftpd32 y SolarWinds TFTP Server son software de servidor TFTP ampliamente usados. |
| **Analizadores NetFlow** | Los analizadores NetFlow recopilan y analizan datos de flujo de dispositivos de red para proporcionar información sobre patrones de tráfico, uso de ancho de banda y rendimiento de aplicaciones. Ayudan en el monitoreo de red, planificación de capacidad y solución de problemas. Herramientas como SolarWinds NetFlow Traffic Analyzer y PRTG Network Monitor ofrecen capacidades completas de análisis NetFlow. |
| **Emulador de Terminal** | Un emulador de terminal permite a los profesionales de redes acceder y gestionar dispositivos remotos usando interfaces de línea de comandos (CLI). Proporciona una interfaz basada en texto para configurar y solucionar problemas de dispositivos de red. Emuladores de terminal populares incluyen PuTTY (para Windows) y Terminal (integrado en macOS y Linux). |
| **Escáner IP** | Un escáner IP se usa para descubrir hosts y dispositivos activos en una red. Escanea un rango de direcciones IP para identificar dispositivos que están actualmente en línea. Advanced IP Scanner y Angry IP Scanner son herramientas populares de escaneo IP que proporcionan información sobre los dispositivos descubiertos, como dirección IP, dirección MAC y puertos abiertos. |

### Elige un método de transferencia para aprovisionar equipos (objetivo 1.4)

Un punto de acceso antiguo lee una imagen pública de arranque por TFTP. En la captura autorizada, la primera petición llega al puerto UDP 69 y el servidor responde desde un puerto elegido para la transferencia. TFTP carece de autenticación de usuarios y cifrado. Restringe la excepción a lectura desde la red de aprovisionamiento. Usa un servicio cifrado y autenticado para configuraciones con credenciales. Antes de aprobar el cambio, verifica la imagen y comprueba que un cliente de otra red recibe una denegación. [Especificación TFTP, RFC 1350](https://www.rfc-editor.org/rfc/rfc1350)


______

## Herramientas de Línea de Comandos

| Herramienta/Comando | Descripción |
|--------------|-------------|
| **Ping** | El comando ping es una herramienta fundamental para la resolución de problemas de red que se utiliza para probar la conectividad entre dispositivos. Envía un mensaje ICMP Echo Request a una dirección IP objetivo y espera una respuesta ICMP Echo Reply. Al analizar el tiempo de respuesta del ping y la tasa de éxito, los administradores de red pueden determinar si un dispositivo es accesible y evaluar la latencia de la red. |
| **ipconfig / ifconfig / ip** | El comando ipconfig en Windows, el comando ifconfig en Linux y macOS, y el comando ip en distribuciones modernas de Linux se usan para ver y configurar las interfaces de red en un dispositivo. Proporcionan información sobre direcciones IP, máscaras de subred, gateways predeterminados y otros parámetros de la interfaz de red. |
| **nslookup / dig** | El comando nslookup en Windows y el comando dig en Linux y macOS se utilizan para consultar servidores DNS (Sistema de Nombres de Dominio) y obtener información sobre nombres de dominio, direcciones IP y otros registros DNS. Estos comandos ayudan a resolver problemas de DNS y a verificar configuraciones DNS. |
| **traceroute / tracert** | El comando traceroute en Linux y macOS, y el comando tracert en Windows, se usan para rastrear la ruta que toman los paquetes desde un dispositivo origen hasta un dispositivo destino. Muestra los routers intermedios y sus tiempos de respuesta, ayudando a los administradores de red a identificar latencia y problemas de enrutamiento. |
| **arp** | El comando arp muestra y modifica la caché del Protocolo de Resolución de Direcciones (ARP), que mapea direcciones IP a direcciones MAC en una red local. Ayuda a resolver problemas de conectividad y conflictos de direcciones MAC. |
| **netstat** | El comando netstat proporciona información sobre conexiones de red, puertos en escucha y estadísticas de red en un dispositivo. Ayuda a monitorear la actividad de red, identificar puertos abiertos y solucionar problemas de red. |
| **hostname** | El comando hostname muestra el nombre del host de un dispositivo. Es útil para identificar dispositivos en una red y puede usarse en diversas tareas de administración de red. |
| **route** | El comando route se usa para ver y modificar la tabla de enrutamiento en un dispositivo. Muestra la tabla de enrutamiento IP, que contiene información sobre destinos de red y sus routers siguientes. Este comando es crucial para solucionar problemas de enrutamiento y configurar rutas estáticas. |
| **telnet** | El comando telnet permite a los profesionales de red establecer una sesión de línea de comandos con un dispositivo remoto. Se usa comúnmente para gestión remota, configuración y solución de problemas de dispositivos de red. |
| **tcpdump** | El comando tcpdump es una poderosa herramienta de captura de paquetes disponible en Linux y macOS. Captura paquetes de red y permite un análisis detallado del tráfico. Tcpdump ofrece amplias opciones de filtrado para enfocarse en protocolos o condiciones específicas. |
| **nmap** | Nmap es una herramienta versátil de escaneo de red usada para descubrimiento de hosts, enumeración de servicios y detección de vulnerabilidades. Puede escanear redes grandes y proporciona información detallada sobre hosts detectados, puertos abiertos y servicios en ejecución. |


______

## Comandos Básicos de Plataforma de Red

Además de las herramientas de línea de comandos mencionadas anteriormente, los administradores de red suelen usar comandos específicos de plataforma para gestionar y solucionar problemas en dispositivos de red. Aquí hay algunos comandos básicos de plataforma de red comúnmente usados:

| Herramienta/Comando | Descripción |
|--------------|-------------|
| **`show interface`** | El comando `show interface` muestra información detallada sobre las interfaces de red en un dispositivo. Proporciona estadísticas, parámetros de configuración y estado operativo de cada interfaz. Este comando es útil para diagnosticar problemas relacionados con interfaces y monitorear su rendimiento. |
| **`show config`** | El comando `show config` se usa para ver la configuración de un dispositivo de red. Muestra la configuración activa, incluyendo ajustes de interfaces, protocolos de enrutamiento, listas de control de acceso (ACL) y otras configuraciones específicas del dispositivo. Los administradores de red usan este comando para verificar configuraciones y solucionar problemas relacionados. |
| **`show route`** | El comando `show route` muestra la tabla de enrutamiento de un dispositivo de red. Presenta las rutas aprendidas por el dispositivo y los routers siguientes asociados. Los administradores de red confían en este comando para verificar información de enrutamiento, solucionar problemas y asegurar el correcto encaminamiento de paquetes. |

**Configuración (5.5).** En la tabla, `show config` depende de la plataforma. En Cisco IOS, `show running-config` muestra la configuración activa y `show startup-config` la guardada para el arranque. Una diferencia explica por qué un cambio se pierde al reiniciar.

**Conmutador (5.5).** El examen indica `show mac-address-table`. Muchos equipos Cisco usan `show mac address-table`. Contrasta la MAC aprendida, la VLAN y el puerto con la pertenencia del puerto de acceso en `show vlan`. Si el equipo debe estar en la VLAN 30 y ambas vistas sitúan el puerto en la VLAN 20, revisa la asignación antes de cambiar los ajustes IP del equipo.

______

## Consideraciones al usar Herramientas y Comandos de Software de Red

Aunque las herramientas de software de red y las utilidades de línea de comandos son recursos valiosos para los profesionales de red, es importante tener en cuenta algunas consideraciones:

### Revisión de Configuración del Dispositivo

Antes de usar herramientas y comandos de software de red, asegúrese de tener los permisos y derechos de acceso necesarios para los dispositivos que administra. Es crucial revisar las configuraciones del dispositivo y entender el impacto potencial de cualquier cambio o comando que ejecute.

### Tablas de Enrutamiento

Al analizar el tráfico de red o solucionar problemas de enrutamiento, es esencial comprender la tabla de enrutamiento de sus dispositivos de red. La tabla de enrutamiento determina cómo se encaminan los paquetes en una red, y contar con información precisa y actualizada es fundamental para una gestión efectiva de la red.

### Documentación y Capacitación

Las herramientas de software de red y las utilidades de línea de comandos suelen contar con documentación extensa y recursos de capacitación disponibles. Aproveche estos recursos para familiarizarse con las características y capacidades de las herramientas que utiliza. Los candidatos al examen CompTIA Network+ pueden consultar los objetivos oficiales del examen y materiales de estudio para una cobertura profunda de herramientas y comandos de red.

## Secuencia repetible para diagnosticar un servicio

1. Verifica el estado de la interfaz y la dirección asignada. (`ipconfig /all`, `ip addr`)
2. Prueba la puerta de enlace local. (`ping <gateway-address>`)
3. Prueba un destino IP autorizado sin depender de DNS. (`ping <approved-test-address>`)
4. Consulta el nombre a un resolvedor conocido y compara la respuesta esperada. (`nslookup example.com`, `dig example.com`)
5. Consulta la tabla de enrutamiento y traza el camino. (`route`, `ip route`, `tracert example.com`, `traceroute example.com`)
6. Identifica qué procesos escuchan en los puertos locales. (`netstat -ano`, `ss -tulpn`)
7. Define la pregunta y el alcance antes de capturar paquetes. (Wireshark, `tcpdump`)

## Elegir la herramienta según la pregunta

| Pregunta | Primera herramienta | Verificación posterior |
|---|---|---|
| **¿Es válida la configuración local del equipo?** | `ipconfig`, `ip`, `ifconfig` | Compara la dirección, el prefijo, la puerta de enlace y el DNS con el plan de red. |
| **¿Hay una ruta al destino?** | Windows [`route print`](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/route_ws2008) · Linux `ip route` | Comprueba el prefijo coincidente y el siguiente salto. Traza el recorrido para observar qué saltos responden. |
| **¿Responde el DNS?** | `nslookup`, `dig` | Consulta un resolvedor conocido y compara la respuesta con la del servidor autoritativo. |
| **¿Qué servicio escucha localmente?** | `netstat`, `ss` | Asocia el puerto con un proceso y confirma quién se encarga del servicio. |
| **¿Qué cruzó la interfaz?** | Wireshark, `tcpdump` | Guarda una captura breve en formato pcapng y anota el filtro. |
| **¿Qué equipos exponen el servicio?** | Nmap | Limita la comprobación a los sistemas autorizados. |

El salto tres no responde. El cuatro y el destino sí lo hacen. Los paquetes del registro avanzaron. Algunos routers limitan respuestas ICMP. Prueba el servicio antes de declarar un fallo. [RFC 1812](https://www.rfc-editor.org/rfc/rfc1812.html#section-4.3.2.8)

[Microsoft nslookup](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/nslookup) · [Microsoft netstat](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/netstat) · [Manual oficial de Nmap](https://nmap.org/book/man.html). Registra la hora de la observación, la interfaz, la dirección de origen, el destino, el comando y el resultado.

______

## Conclusión

Las herramientas de software de red y las utilidades de línea de comandos juegan un papel vital en la resolución de problemas, análisis y configuración de redes. Al explorar y comprender estas herramientas, los profesionales de red pueden gestionar y mantener redes de manera eficiente, asegurando un rendimiento y confiabilidad óptimos. Ya sea que se prepare para el Examen de Certificación CompTIA Network+ o busque mejorar sus habilidades en redes, dominar estas herramientas le dará poder en su trayectoria profesional en redes.

## Referencias

- [Wireshark](https://www.wireshark.org/)
- [tcpdump](https://www.tcpdump.org/)
- [Ookla Speedtest](https://www.speedtest.net/)
- [Fast.com](https://fast.com/)
- [Nmap](https://nmap.org/)
- [SolarWinds NetFlow Traffic Analyzer](https://www.solarwinds.com/netflow-traffic-analyzer)
- [PRTG Network Monitor](https://www.paessler.com/prtg)
- [PuTTY](https://www.putty.org/)
- [Advanced IP Scanner](https://www.advanced-ip-scanner.com/)
- [Angry IP Scanner](https://angryip.org/)
- [Tftpd32](https://tftpd32.jounin.net/)
- [Servidor TFTP de SolarWinds](https://www.solarwinds.com/free-tools/free-tftp-server)
- [Objetivos del examen CompTIA Network+](https://www.comptia.org/certifications/network)
- [Referencia de comandos de Windows: nslookup](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/nslookup)
- [Referencia de comandos de Windows: netstat](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/netstat)
- [Manual oficial de Nmap](https://nmap.org/book/man.html)
- [Objetivos vigentes de CompTIA Network+ N10-009, versión 6.0 (PDF)](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652)

## Comparar protocolos de descubrimiento de vecinos (objetivo 5.5)

LLDP, protocolo de descubrimiento de capa de enlace del IEEE, es independiente del fabricante. CDP es el protocolo de descubrimiento propio de Cisco. Al activarlos, los dispositivos anuncian su identidad, puerto y capacidades a sus vecinos. Elige un protocolo común a ambos extremos, comprueba los puertos de cada lado y aplica la política antes de habilitarlo en segmentos no confiables.

### Verifica un enlace ascendente desde ambos extremos {#verify-uplink-neighbor}

El registro de cableado aprobado conecta el conmutador A con el B. Un registro LLDP reciente del enlace ascendente identifica al conmutador C. El conmutador C también identifica a A en el puerto correspondiente. Compara las interfaces locales y los identificadores de los puertos remotos anunciados con el registro de cableado. Una entrada de vecino antigua o una sola etiqueta de puerto aporta menos evidencia.

Registra la discrepancia de topología y pide a la persona responsable de la red que siga el cable aprobado antes de hacer cambios. Después de corregirlo, comprueba que ambos conmutadores indiquen el vecino y el puerto previstos. [Referencia de Cisco para la supervisión de LLDP](https://www.cisco.com/c/en/us/td/docs/switches/lan/catalyst9300/software/release/17-18/configuration_guide/int_hw/b_1718_int_and_hw_9300_cg/configuring_lldp__lldp_med__and_wired_location_service.html)

## Interpretar datos de alimentación y resolución de direcciones (objetivo 5.5)

**Alimentación.** En conmutadores PoE compatibles, la familia `show power` muestra datos eléctricos. En Cisco Catalyst, `show power inline` indica potencia disponible total, consumo y estado de los puertos. De 120 W hay 110 W asignados. Un punto de acceso nuevo pide 15 W, 5 W más que los 10 W restantes. Comprueba el límite del puerto y el motivo del rechazo antes de culpar al cable.

**Vecinos.** En un router compatible, usa `show arp` para contrastar cada IPv4 con la dirección física y la interfaz local. Tras acceder a SRV1 por R1, PC-A debería conocer la MAC de su puerta de enlace local. R1 resuelve la MAC del servidor en la VLAN de servidores directamente conectada. Una entrada ausente antes del tráfico dice poco. Repite la comprobación tras un intento de conexión autorizado.

Si el simulador carece de PoE, practica con estas cifras. Distingue el cálculo de la salida observada en el dispositivo.

### Elegir pruebas ante un fallo unidireccional (objetivo 5.5)

El gráfico muestra solicitudes sin respuestas, aunque el responsable del servicio confirma transacciones correctas. Revisa el punto de observación antes de concluir que se pierden paquetes.

| Pregunta | Prueba adecuada |
|---|---|
| ¿Se registraron ambos sentidos? | Compara los puertos de origen y sentidos de la duplicación del conmutador con la ruta documentada. Un destino saturado pierde copias aunque el tráfico de producción llegue bien. |
| ¿Hay una copia dedicada del enlace? | Un punto de acceso de prueba (TAP) copia el tráfico para analizarlo. Algunos separan los sentidos en dos salidas. Verifica ambas entradas en el registro de supervisión autorizado. |
| ¿Llega el cable a la toma prevista? | Un generador de tonos y una sonda identifican el tendido. Un comprobador verifica el mapa de hilos. Ninguno detecta interferencias de radio. |
| ¿Está ocupado el canal inalámbrico? | Un analizador Wi-Fi muestra redes cercanas, canales y niveles de señal. Compáralos con los contadores de tiempo de uso del medio del punto de acceso. Una prueba de velocidad mide el rendimiento de la ruta elegida. |

**Decisión.** En este ejemplo solo se registró el sentido de las solicitudes. Documenta la laguna de supervisión y compara una muestra bidireccional autorizada con la misma transacción del registro de la aplicación. Conserva solo los datos autorizados.

## Próximos pasos {#next-steps}

Continúa con [Resolución de problemas generales de red (en inglés)](https://simeononsecurity.com/network-plus/network-plus-course-troubleshooting-general-networking-issues/) y regresa al [curso de Network+](/network-plus-start/).

## Laboratorio progresivo, etapa 26: herramientas de red

Abre la [topología compartida](/network-plus-start/#laboratorio-progresivo-n10-009) en una copia aislada del simulador. Guarda `26-before`.

**Objetivo y tareas.** Crea una carpeta de evidencias con hora UTC. Registra direcciones, caché de vecinos, rutas, DNS, sockets y pruebas del camino. Añade un flujo autorizado y el resultado facilitado sobre SRV1. Anota plataforma, comando, resultado esperado, resultado observado e interpretación.

### Evidencia esperada {#expected-evidence}

Guarda las salidas de los comandos, los datos de paquetes, los contadores o los diagramas que respalden cada resultado. Compara tus observaciones con la topología y el plan de direccionamiento. Explica las discrepancias antes de cambiar el estado del laboratorio.

### Fallo y recuperación

Configura una puerta de enlace incorrecta en PC-A. Verifica por separado enlace local, ruta, DNS y servicio. Restaura la puerta de enlace, prueba el servicio y detén la captura.

### Entrega y criterio de aprobación

Entrega **`26-tool-transcript.txt`** con propósito, nodos, riesgo, reversión, evidencia inicial, de fallo y de recuperación y confirmación de limpieza.

**Aprobado:** Justifica el diagnóstico con pruebas limitadas al ámbito del laboratorio. Indica los comandos ejecutados e identifica los registros que respaldan el diagnóstico. Repite la prueba del servicio tras la recuperación y registra el resultado.

[Etapa anterior (en inglés)](https://simeononsecurity.com/network-plus/network-plus-course-asset-disposal-sanitization-network-security/) | [Etapa siguiente](/network-plus/network-troubleshooting-methodology/)

### Procedimiento repetible

Ejecuta `ipconfig /all`, `arp -a`, `ping 10.10.30.10`, `tracert 198.51.100.1` y `nslookup app.lab.example` en la consola de PC-A en Packet Tracer. Usa los comandos `show` de la topología compartida en el router y el conmutador. Registra los paquetes en el **modo de simulación**. La fila facilitada `10.10.30.10 tcp/80 open http` describe un servicio observado. Para acreditar una vulnerabilidad harían falta pruebas adicionales.

### Referencias del examen

- [Objetivos del examen CompTIA Network+ N10-009](https://comptiacdn.azureedge.net/webcontent/docs/default-source/exam-objectives/comptia-network-n10-009-exam-objectives-%284-0%29-%281%29.pdf?sfvrsn=f31cc6c4_4)
- [Objetivos vigentes del N10-009, versión 6.0 (PDF)](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652)
- [Nmap](https://nmap.org/book/man.html)
