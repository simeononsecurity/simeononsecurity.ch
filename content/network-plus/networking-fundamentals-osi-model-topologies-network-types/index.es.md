---
title: "CompTIA Network+ N10-009: seguimiento de paquetes OSI y verificación de túneles"
date: 2023-07-01
lastmod: 2027-01-02
toc: true
draft: false
description: "Rastrea paquetes en VLAN y redes virtuales. Comprueba el reenvío GRE y la protección IPsec para N10-009."
genre: ["Tecnología", "Red", "Infraestructura informática", "Arquitectura de red", "Informática", "Comunicación de datos", "Tecnologías de la información", "Seguridad de las redes", "Gestión de redes", "Internet"]
tags: ["fundamentos de redes", "Modelo OSI", "topologías de red", "tipos de red", "data encapsulation", "capas de red", "topología de malla", "topología en estrella", "topología de bus", "topología de anillo", "topología híbrida", "red de pares", "red cliente-servidor", "LAN", "MAN", "WAN", "WLAN", "PAN", "CAN", "SAN", "SDWAN", "MPLS", "mGRE", "vSwitch", "vNIC", "NFV", "hipervisor", "enlaces por satélite", "DSL", "internet por cable", "línea arrendada", "metro-óptico"]
cover: "/img/cover/A_symbolic_illustration_of_interconnected_nodes.webp"
coverAlt: "Ilustración simbólica de nodos interconectados que forman una red."
coverCaption: "Liberar el poder de los fundamentos de las redes."
---

{{< section-alias "click-here-to-return-to-the-network-plus-course-page" >}}

[Volver al curso de Network+](/network-plus-start)

Los fundamentos de las redes desempeñan un papel crucial en el mundo interconectado de hoy. Ya se trate de navegar por Internet, enviar correos electrónicos o transmitir vídeos, todas estas actividades dependen de una sólida infraestructura de red. En este artículo, ofreceremos una visión general de los **fundamentos de las redes**, empezando por el **modelo OSI** y los conceptos de **encapsulación**. También exploraremos diferentes **topologías de red** y sus características.

## Visión General del Modelo OSI y Conceptos de Encapsulación

El **modelo OSI (Interconexión de Sistemas Abiertos)** es un marco conceptual que define las funciones de una red en siete capas diferentes. Cada capa tiene responsabilidades específicas e interactúa con las capas por encima y por debajo de ella. Entender el modelo OSI es esencial para comprender cómo se transmiten y procesan los datos a través de una red.

### Capas del Modelo OSI

{{< youtube id="G7aVKgGUe9c" >}}

1. **Capa 1 - Física**: La capa física se ocupa de la transmisión y recepción de flujos de bits en bruto a través de medios físicos como cables de cobre, cables de fibra óptica o conexiones inalámbricas.

2. **Capa 2 - Enlace de datos**: La capa de enlace de datos transporta tramas entre interfaces de red conectadas directamente. Los receptores Ethernet usan la secuencia de verificación de trama para detectar daños y descartan las tramas que no superan la comprobación.

3. **Capa 3 - Red**: La capa de red facilita el encaminamiento de paquetes de datos desde el origen hasta el destino a través de múltiples nodos de red. Se ocupa de los problemas relacionados con la **congestión de la red**, el **enrutamiento de paquetes** y el **direccionamiento IP**.

4. **Capa 4 - Transporte**: Los protocolos de transporte llevan datos entre los extremos de una aplicación. TCP ofrece entrega fiable y ordenada mediante confirmaciones y retransmisiones. UDP envía datagramas sin garantía de entrega. Elige el comportamiento de transporte según las necesidades de tu aplicación. Consulta [especificación de UDP](https://www.rfc-editor.org/rfc/rfc768) (RFC 768).

5. **Capa 5 - Sesión**: La capa de sesión establece, mantiene y finaliza las sesiones de comunicación entre aplicaciones. Gestiona el **control de diálogo** y la **sincronización** entre dispositivos.

6. **Capa 6 - Presentación**: La capa de presentación se centra en la **sintaxis** y la **semántica** de la información intercambiada entre aplicaciones. Se encarga de la **encriptación**, **compresión** y **formateo** de los datos para su correcta interpretación.

7. **Capa 7 - Aplicación**: La capa de aplicación representa las aplicaciones y servicios de red reales utilizados por los usuarios finales. Proporciona servicios como **correo electrónico**, **transferencia de archivos**, **navegación web** y **acceso remoto**.

### Encapsulación y desencapsulación de datos en el contexto del modelo OSI

{{< youtube id="_fPzeQ9PHhA" >}}

La encapsulación de datos es el proceso de añadir cabeceras y remolques específicos del protocolo a la carga útil en cada capa del modelo OSI. Esta encapsulación permite que los datos atraviesen la red y lleguen al destino previsto. Por el contrario, la desencapsulación consiste en eliminar las cabeceras y remolques añadidos en cada capa del modelo OSI para extraer la carga útil original.

En el contexto del modelo OSI, los siguientes elementos contribuyen a la encapsulación y desencapsulación de datos:

- **Cabecera Ethernet**: La cabecera Ethernet contiene las direcciones MAC de origen y destino y un campo de tipo o longitud. La secuencia de verificación está en la cola de la trama.

- **Cabecera del Protocolo de Internet (IP)**: La cabecera IP incluye las direcciones IP de origen y destino, la identificación del paquete, el tiempo de vida y otros parámetros esenciales para la comunicación basada en IP.

- **Cabeceras del Protocolo de Control de Transmisión (TCP)/Protocolo de Datagramas de Usuario (UDP)**: Ambas cabeceras incluyen números de puerto y un campo de suma de comprobación. TCP incluye un número de secuencia. UDP incluye un campo de longitud.

- **Indicadores TCP**: Las banderas TCP indican funciones de control y opciones específicas durante una sesión TCP. Incluyen indicadores para establecer conexiones, confirmar datos, finalizar conexiones, etc.

- **Carga útil**: La carga útil son los datos reales que se transmiten, como una página web, un mensaje de correo electrónico o un archivo multimedia.

- **Unidad Máxima de Transmisión (MTU)**: La MTU representa el tamaño máximo de un paquete de datos que puede transmitirse a través de una red sin fragmentación.

## Explorar las topologías de red y sus características

{{< youtube id="zbqrNg4C98U" >}}

Las topologías de red definen la disposición física o lógica de los dispositivos de red y las interconexiones entre ellos. Cada topología tiene sus puntos fuertes y débiles, y elegir la adecuada depende de varios factores, como la escalabilidad, la tolerancia a fallos y el coste.

### Topología de malla

En una **malla completa**, cada dispositivo está conectado a todos los demás, formando una red totalmente interconectada. Esta redundancia proporciona una alta tolerancia a fallos, pero puede ser costosa y compleja de implementar. Las topologías de malla se utilizan habitualmente en infraestructuras críticas y entornos informáticos de alto rendimiento.

En una **malla parcial**, solo algunos pares de dispositivos tienen un enlace directo. Dibuja los enlaces reales para determinar qué fallos tolera el diseño.

### Topología de estrella/cubo y radios

En una **topología en estrella**, todos los dispositivos están conectados a un concentrador o conmutador central. El concentrador actúa como punto central de conexión, facilitando la comunicación entre dispositivos. Esta topología es fácil de gestionar y proporciona un control centralizado, pero puede crear un único punto de fallo si falla el concentrador.

### Topología de bus

En una topología de **bus**, todos los dispositivos están conectados a una única línea de comunicación, llamada bus. Los datos se transmiten secuencialmente a lo largo del bus, y los dispositivos reciben los datos destinados a ellos. Las topologías de bus son sencillas y rentables, pero pueden sufrir congestiones en la red y tienen una escalabilidad limitada.

### Topología en anillo

En una topología de **anillo**, los dispositivos están conectados en una cadena circular, en la que cada dispositivo se conecta al siguiente y el último dispositivo se conecta al primero. Los datos circulan en una dirección alrededor del anillo. Las topologías en anillo ofrecen un acceso equitativo y pueden soportar grandes cargas de tráfico, pero pueden sufrir interrupciones en la red si falla un dispositivo.

### Topología híbrida

Una **topología híbrida** combina varias topologías para formar una red más flexible y escalable. Por ejemplo, una combinación de topologías en estrella y en anillo puede proporcionar redundancia y tolerancia a fallos manteniendo la escalabilidad.

## Tipos de red y características

{{< youtube id="6a-roIeJ_a4" >}}

Las redes abarcan varios tipos de redes, cada uno de los cuales responde a necesidades y casos de uso específicos. Estos son algunos de los tipos de red más comunes:

### Red entre iguales (P2P)

En una red **de igual a igual (P2P)**, los dispositivos se conectan directamente entre sí sin depender de un servidor centralizado. Las redes P2P suelen utilizarse para compartir archivos, aplicaciones colaborativas y sistemas descentralizados.

### Red Cliente-Servidor

Una **red cliente-servidor** implica clientes, que solicitan servicios o recursos, y servidores, que proporcionan esos servicios o recursos. Las redes cliente-servidor se utilizan mucho en entornos empresariales, donde el control centralizado y la gestión de recursos son esenciales.

### Red de área local (LAN)

Una **red de área local (LAN)** abarca un área geográfica pequeña, como un edificio de oficinas o un hogar. Permite a los dispositivos de la red comunicarse y compartir recursos. Las LAN se utilizan habitualmente para la comunicación interna, compartir archivos e impresoras.

### Red de área metropolitana (MAN)

Una **red de área metropolitana (MAN)** cubre un área geográfica mayor que una LAN pero menor que una WAN. Conecta múltiples LANs dentro de una ciudad o región metropolitana. Las MAN suelen ser utilizadas por organizaciones que necesitan conectividad de alta velocidad entre sus sucursales o campus.

### Red de área extensa (WAN)

Una **red de área extensa (WAN)** abarca una gran área geográfica, conectando múltiples LANs o MANs a través de diferentes ciudades, países o continentes. Las WAN se basan en diversas tecnologías de comunicación, como líneas alquiladas, satélites y redes ópticas, para transmitir datos a larga distancia.

### Red de área local inalámbrica (WLAN)

Una **red de área local inalámbrica (WLAN)** proporciona conectividad inalámbrica dentro de un área limitada, normalmente utilizando tecnología Wi-Fi. Las WLAN suelen encontrarse en hogares, oficinas, cafeterías y espacios públicos, y permiten a los usuarios conectar sus dispositivos sin cables físicos.

### Red de área personal (PAN)

Una **red de área personal (PAN)** cubre un área pequeña, normalmente dentro del espacio de trabajo de una persona o en su entorno inmediato. Permite la comunicación entre dispositivos personales, como teléfonos inteligentes, tabletas y dispositivos portátiles.

### Red de área de campus (CAN)

Una **red de área de campus (CAN)** es una red que abarca un campus universitario o un gran campus corporativo. Proporciona conectividad a varios edificios e instalaciones dentro del área del campus, facilitando la comunicación y el uso compartido de recursos.

### Red de área de almacenamiento (SAN)

Una **red de área de almacenamiento (SAN)** es una red especializada diseñada con fines de almacenamiento. Permite a varios servidores acceder a recursos de almacenamiento compartidos, como matrices de discos o bibliotecas de cintas, a través de una conexión de alta velocidad.

### Red de área extensa definida por software (SDWAN)

**La red de área extensa definida por software (SDWAN)** es una tecnología que simplifica la gestión y configuración de las WAN al separar el plano de control de la red del hardware subyacente. Proporciona un control centralizado y permite a las organizaciones gestionar dinámicamente su infraestructura WAN.

### Conmutación multiprotocolo de etiquetas (MPLS)

**La conmutación de etiquetas multiprotocolo (MPLS)** reenvía tráfico mediante etiquetas. Los proveedores la usan para dirigir el tráfico y prestar servicios de red. MPLS por sí solo no cifra ni autentica los paquetes. Añade cifrado apropiado cuando se requiera confidencialidad o integridad.

### Encapsulación de enrutamiento genérico multipunto (mGRE)

**La encapsulación de enrutamiento genérico multipunto (mGRE)** es una técnica utilizada para crear redes privadas virtuales (VPN) encapsulando paquetes de datos y enviándolos a través de una red multipunto. Permite una comunicación eficaz entre varios sitios o puntos finales.

### Comprueba qué protege un túnel GRE (objetivos 1.4 y 1.8) {#verify-gre-forwarding-and-ipsec-protection}

En el registro del laboratorio, una sede llega al concentrador por la red subyacente. El concentrador desencapsula un paquete GRE de prueba y lo reenvía a la subred de pruebas. Ninguna de las dos puertas de enlace registra una asociación de seguridad IPsec para ese tráfico, aunque la política exige cifrarlo con IPsec.

Anota que el reenvío de prueba funcionó. El requisito de cifrado sigue pendiente. Tras el cambio aprobado, verifica el cifrado en la asociación correspondiente, comprueba los selectores de tráfico y compara los contadores de paquetes protegidos durante la misma prueba. GRE encapsula los paquetes. El cifrado requiere un mecanismo separado.

[Cabecera GRE y carga útil](https://www.rfc-editor.org/rfc/rfc2784.html#section-2) · [Asociaciones de seguridad IPsec](https://www.rfc-editor.org/rfc/rfc4301.html#section-4.1)

## Conceptos de red virtual

{{< youtube id="A29g5-Os-u8" >}}

Las tecnologías de virtualización han revolucionado la forma de diseñar y gestionar las redes. He aquí algunos conceptos de red virtual:

### Conmutador virtual (vSwitch) {#vswitch}

Un **vSwitch**, o conmutador virtual, es un conmutador de red basado en software que opera dentro de un entorno virtualizado, como un hipervisor. Permite la comunicación entre máquinas virtuales (VMs) y las conecta a la red física.

### Tarjeta de Interfaz de Red Virtual (vNIC)

Una **tarjeta de interfaz de red virtual (vNIC)** es una tarjeta de interfaz de red virtualizada que emula un adaptador de red físico dentro de una máquina virtual. Permite a las máquinas virtuales comunicarse con el conmutador virtual y la red física.

### Virtualización de funciones de red (NFV)

**La virtualización de funciones de red (NFV)** es un enfoque que virtualiza funciones de red, como cortafuegos, enrutadores y equilibradores de carga, ejecutándolos en servidores estándar en lugar de dispositivos de hardware dedicados. Ofrece flexibilidad, escalabilidad y ahorro de costes en la infraestructura de red.

### Hipervisor

Un **hipervisor** es una capa de software que permite la creación y gestión de máquinas virtuales. Proporciona abstracción de hardware, permitiendo la ejecución de múltiples máquinas virtuales en un único servidor físico.

### Identifica una asignación de VLAN incorrecta en un conmutador virtual {#find-virtual-switch-vlan-mismatch}

Resuelve el caso con los registros facilitados, sin simulador. El conmutador virtual del laboratorio carece de enlace físico ascendente. Dos máquinas virtuales de `VLAN 20` se comunican. Una tercera utiliza la misma subred IPv4, pero está conectada a `VLAN 30` y no llega a las otras. En este laboratorio no hay enrutamiento entre esas VLAN.

Compara la conexión de la interfaz virtual de la tercera máquina con su asignación aprobada a `VLAN 20`. Tras una corrección aprobada, comprueba la comunicación entre las máquinas previstas. Confirma que otro equipo en `VLAN 30` sigue aislado. En este laboratorio, la ruta dentro del mismo anfitrión funciona sin enlace físico ascendente. [Guía de NIST sobre segmentación de redes virtuales](https://csrc.nist.gov/pubs/sp/800/125/b/final)

## Enlaces de proveedores

{{< youtube id="M2cJtZXJrpE" >}}

Los enlaces de proveedores hacen referencia a los distintos tipos de opciones de conectividad que ofrecen los proveedores de servicios. Estos son algunos de los enlaces de proveedores más comunes:

### Satélite

**Los enlaces por satélite** utilizan satélites de comunicaciones para transmitir datos a larga distancia. Suelen utilizarse en zonas remotas donde otras opciones de conectividad son limitadas.

### Línea de abonado digital (DSL)

**La línea de abonado digital (DSL)** es una tecnología que proporciona acceso a Internet de alta velocidad a través de las líneas telefónicas existentes. Ofrece velocidades más rápidas que las conexiones telefónicas tradicionales y está ampliamente disponible en entornos residenciales y empresariales.

### Acceso a Internet por cable coaxial {#cable}

**Internet por cable** utiliza los mismos cables coaxiales que la televisión por cable para proporcionar acceso a Internet de alta velocidad. Es popular en zonas residenciales y ofrece velocidades más rápidas que DSL.

### Línea dedicada

Una **línea alquilada** es una conexión dedicada punto a punto entre dos ubicaciones. Proporciona conectividad predecible. Cifra el tráfico confidencial que pase por el enlace.

### Metroóptica

**Las redes metro-ópticas** utilizan tecnología de fibra óptica para proporcionar conectividad de alta velocidad dentro de un área metropolitana. Ofrecen un gran ancho de banda y baja latencia, ideales para aplicaciones con gran volumen de datos.

______

En conclusión, comprender los fundamentos de las redes es crucial para construir y mantener infraestructuras de red fiables y eficientes. El **modelo OSI** proporciona un marco para comprender cómo se transmiten y procesan los datos a través de las diferentes capas de la red. Además, el conocimiento de las **topologías de red** ayuda a diseñar redes que cumplan requisitos específicos de escalabilidad, tolerancia a fallos y rentabilidad. Si nos familiarizamos con los distintos **tipos de red**, los **conceptos de red virtual** y los **enlaces de proveedor**, podremos tomar decisiones fundamentadas a la hora de configurar y gestionar redes.

Referencias:
- [Referencia del modelo OSI de Cisco](https://learningnetwork.cisco.com/s/article/osi-model-reference-chart)
- [Cómo funciona Internet, Universidad de Stanford](https://web.stanford.edu/class/msande91si/www-spr04/readings/week1/InternetWhitepaper.htm)
- [Objetivos vigentes del N10-009 (PDF, 6.0)](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652)

## Objetivos del examen sobre topología y dirección del tráfico

En un campus de tres niveles, los conmutadores de acceso conectan equipos, los de distribución agregan accesos y aplican políticas y el núcleo ofrece tránsito rápido. Un núcleo colapsado combina distribución y núcleo. En una arquitectura de hojas y espinas, cada hoja conecta con cada espina, lo que facilita prever el tráfico este-oeste entre servidores. El tráfico norte-sur cruza entre el centro de datos y redes externas. Una topología radial concentra el tráfico de sucursales en un nodo central. La malla ofrece varias rutas con más costes de enlaces y gestión. Al interpretar un diagrama, compara dominios de fallo, recorridos y necesidades de crecimiento.

### Seguir una solicitud por el modelo (objetivos 1.1 y 1.6)

PC-A solicita una página a SRV1 por R1. El cableado forma una **estrella** alrededor de cada conmutador de acceso. El enlace independiente de R1 a R2 conecta directamente dos extremos **punto a punto**. La solicitud al servidor local no necesita pasar por R2.

| Capa | Indicios que debes identificar |
|---|---|
| Física y enlace de datos | Las señales transportan una trama Ethernet a la dirección MAC de la puerta de enlace. La secuencia de verificación va en la **cola de la trama**. R1 crea otra trama para la red siguiente. |
| Red y transporte | La IP de destino sigue siendo la de SRV1. TCP usa puertos y números de secuencia. La cabecera UDP contiene puerto de origen, puerto de destino, longitud y suma de comprobación, sin número de secuencia. |
| Sesión, presentación y aplicación | Continuidad de sesión, codificación de texto y respuesta HTTP ilustran tres funciones distintas. Una conexión TCP operativa no demuestra ninguna por sí sola. |

**Comprueba el diagnóstico.** El navegador recibe una respuesta HTTP de éxito pero muestra caracteres ilegibles. Compara primero la codificación declarada con la real. La capa de presentación OSI describe esta función aunque la aplicación decodifique el texto.

**Distingue dos observaciones (1.1).** Un conmutador registra ocho errores FCS nuevos en recepción. Estos errores indican fallos en la comprobación de integridad. Compara los contadores de ambos extremos e inspecciona el enlace antes de atribuir el fallo a una causa. La cabecera UDP del ejemplo contiene puertos, longitud y suma de comprobación. Es normal que carezca de campo de secuencia. Antes de concluir que los mensajes llegaron desordenados, consulta los metadatos de secuencia de la aplicación, si existen.

## Próximos pasos {#next-steps}

Continúa con [Cables, conectores y direccionamiento IP (en inglés)](https://simeononsecurity.com/network-plus/cables-connectors-ip-addressing-guide/) y regresa al [curso de Network+](/network-plus-start/).

## Laboratorio progresivo, etapa 02: OSI y redes modernas

Amplía la [topología compartida](/network-plus-start/#laboratorio-progresivo-n10-009) en una copia aislada del simulador. Guarda el estado inicial como `02-before`.

**Configura y verifica.** Demuestra cómo se relacionan las PDU, el encapsulado y las direcciones MAC e IP. Para SD-WAN, VXLAN, aprovisionamiento automático, confianza cero, SASE, SSE, doble pila, túneles y NAT64, vincula cada requisito y prueba previstos a un equipo de la topología.

### Fallo y recuperación

Desactiva el enlace de SW1 a R1. Compara el efecto en estrella, malla completa y malla parcial. Restablece el enlace y prueba la aplicación.

### Entrega y criterio de aprobación

Entrega **`02-networking-fundamentals-osi-model-topologies-network-types.md`** con objetivo, nodos afectados, riesgo, reversión, pruebas iniciales, del fallo y de la recuperación, y confirmación de limpieza.

**Aprobado.** El registro cubre los temas, explica el diagnóstico y demuestra que restauraste el servicio y limpiaste el entorno.

[Etapa anterior (en inglés)](https://simeononsecurity.com/network-plus/introduction-to-networking-devices-roles-features-comparison/) | [Etapa siguiente (en inglés)](https://simeononsecurity.com/network-plus/cables-connectors-ip-addressing-guide/)

### Prueba el camino IP y el servicio web por separado

En el **modo de simulación**, envía una PDU sencilla de PC-A a SRV1 para generar una solicitud de eco ICMP. Es posible que antes aparezca ARP. Compara las PDU de entrada y salida de R1. Las MAC cambian y `10.10.10.10` y `10.10.30.10` siguen siendo los extremos IPv4. R1 reduce el TTL.

En otra prueba, activa HTTP en SRV1 y abre `http://10.10.30.10/` en el navegador de PC-A. Filtra por TCP y HTTP. Registra el establecimiento de TCP, la petición HTTP y la página recibida. El eco confirma el alcance IP. La página cargada demuestra la recuperación del servicio web. [Laboratorio Cisco de PDU sencilla](https://contenthub.netacad.com/legacy/I2PT/1.1/en/course/files/3.1.1.3%20Packet%20Tracer%20-%20Explore%20Network%20Functionality%20Using%20PDUs.pdf) · [Laboratorio Cisco de simulación HTTP](https://www.netacad.com/authoring-resources/courses/ff9e491c-49be-4734-803e-a79e6e83dab1/81e2c0bd-a702-5664-a945-dd7059cb0735/en-US/assets/3.5.5-packet-tracer---investigate-the-tcp-ip-and-osi-models-in-action.pdf_en-US_fc8920d4-7025-4939-b4b8-fcb9039dda8b.pdf)

### Compara el fallo en varias topologías (objetivo 1.6)

Dibuja el camino PC-A–SW1–R1–SRV1 y desactiva el enlace SW1–R1. Verifica el alcance IP y la carga de la página antes, durante y después. El segundo enlace SW1–SW2 cumple otra función y carece de una puerta de enlace independiente. Dibuja rutas alternativas con mallas parcial y completa. Elimina un enlace, luego retira el único router, y comprueba si queda un camino utilizable.

### Elige diseños de red modernos (objetivo 1.8)

Resuelve estos casos en papel. Relaciona los requisitos con los equipos de la topología. Usa el simulador para rastrear paquetes y recuperar el enlace.

| Requisito | Decisión | Evidencia |
|---|---|---|
| R2 tiene fibra y red móvil y la voz tiene un límite de pérdida. | SD-WAN selecciona ruta según la aplicación y las medidas. | El tráfico de voz cambia de ruta cuando se supera el límite. |
| Dos sedes comparten un segmento Ethernet aislado. | VXLAN encapsula las tramas del inquilino sobre una red enrutada. | Coincide el identificador de ambos extremos y los otros inquilinos quedan aislados. |
| El nuevo SW2 debe recibir la configuración aprobada. | El aprovisionamiento automático autentica el equipo antes de configurarlo. | Inventario y registro coinciden en equipo, sede y revisión. |
| Un operador remoto solo necesita consultar el panel. | Confianza cero comprueba identidad, equipo y acción. | Se permite la lectura y se rechaza la modificación. |
| Los usuarios requieren filtrado y acceso controlado. La sucursal también necesita elegir rutas WAN. | SSE da los servicios de seguridad. SASE combina estos servicios con la red WAN. | Se aplica la política y la sucursal registra el camino elegido. |
| PC-A y SRV1 requieren IPv4 e IPv6 durante la migración. | La doble pila ejecuta ambas familias. | El servicio funciona en pruebas separadas por cada familia. |
| IPv6 debe cruzar un segmento que solo admite IPv4. | Un túnel IPv6 sobre IPv4 conecta los routers compatibles. | La captura muestra una cabecera IPv4 externa y un paquete IPv6 interno. |
| Un equipo solo IPv6 accede a un servicio solo IPv4 por su nombre. | DNS64 genera la dirección IPv6 y NAT64 traduce el flujo. | Concuerdan la respuesta DNS, el flujo traducido y la respuesta del servicio. |

Amplía el caso de la sucursal con [decisiones de redes en la nube (en inglés)](https://simeononsecurity.com/network-plus/cloud-computing-infrastructure-concepts/#choose-a-policy-for-a-new-branch-objective-18).

### Referencias del examen

- [Objetivos del examen CompTIA Network+ N10-009](https://comptiacdn.azureedge.net/webcontent/docs/default-source/exam-objectives/comptia-network-n10-009-exam-objectives-%284-0%29-%281%29.pdf?sfvrsn=f31cc6c4_4)
- [Objetivos vigentes del N10-009, versión 6.0 (PDF)](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652)
