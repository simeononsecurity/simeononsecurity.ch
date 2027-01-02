---
title: "CompTIA Network+ N10-009: DHCP, diagnóstico DNS y hora segura"
date: 2023-07-04
lastmod: 2027-01-02
toc: true
draft: false
description: "Diagnostica fallos DHCP y respuestas DNS negativas en caché. Comprueba DNSSEC y las fuentes de hora con NTS."
genre: ["CompTIA Network+", "N10-009", "Redes informáticas", "Curso de certificación"]
tags: ["CompTIA Network+", "N10-009", "Servicios de red", "Laboratorio de redes", "Diagnóstico de problemas de red", "Preparación para el examen"]
cover: "/img/cover/A_cartoon_illustration_showcasing_various_networks.webp"
coverAlt: "Una ilustración de dibujos animados que muestra varios componentes de red y opciones de conectividad en la nube"
coverCaption: "Libere el poder de los servicios de red y la conectividad en la nube"
archive-genres: ["DHCP", "Intercambio de datos", "NTP", "Red", "Servicios de red"]
archive-tags: ["arquitectura de la columna vertebral y de las hojas", "arquitectura de la red troncal y de la red de hojas", "arquitectura de red de tres niveles", "arquitectura de redes corporativas", "arquitectura de tres niveles", "arquitectura", "Canal de fibra sobre Ethernet", "centro de datos local", "colocación", "Comprender el DNS", "conceptos de nube", "conectividad en la nube para sucursales", "explorando DHCP", "flujos de tráfico", "iSCSI", "NTP", "opciones de conectividad en la nube", "opciones de conectividad", "red corporativa", "red de centros de datos", "redes de área de almacenamiento", "redes definidas por software", "sincronización horaria en red", "sucursal", "tipos de redes de área de almacenamiento", "ventajas de las redes definidas por software"]
---

{{< section-alias "click-here-to-return-to-the-network-plus-course-page" >}}

[Volver al curso de Network+](/network-plus-start)

## Introducción

En el mundo de las redes, varios servicios, opciones de conectividad y marcos arquitectónicos desempeñan un papel crucial en el establecimiento de una comunicación eficiente y fiable. Este artículo explorará tres servicios de red esenciales, a saber, el Protocolo de Configuración Dinámica de Host (DHCP), el Sistema de Nombres de Dominio (DNS) y el Protocolo de Tiempo de Red (NTP). Profundizaremos en sus funcionalidades, hablaremos de la arquitectura básica de redes corporativas y de centros de datos, y ofreceremos una visión general de los conceptos de nube y las opciones de conectividad.

## DHCP: Simplificando la configuración de red

{{< youtube id="e6-TaH5bkjo" >}}

**Dynamic Host Configuration Protocol (DHCP)** es un servicio de red que automatiza la asignación de direcciones IP y parámetros de configuración de red a los dispositivos conectados a una red. Al asignar dinámicamente direcciones IP, DHCP simplifica el proceso de configuración de la red, especialmente en entornos a gran escala.

### Ámbito y Rangos de Exclusión

Un ámbito DHCP define un rango de direcciones IP que pueden ser asignadas a dispositivos. Dentro de un ámbito, se pueden definir rangos de exclusión para reservar direcciones IP específicas para asignación estática o evitar que sean asignadas a dispositivos dinámicamente.

### Reserva y Asignación Dinámica

Una reserva DHCP vincula una dirección al identificador de un cliente, por ejemplo una impresora que sigue solicitando una concesión. Una exclusión aparta una dirección del grupo dinámico para un equipo configurado manualmente. Comprueba la concesión que recibió el cliente.

Por otro lado, la asignación dinámica consiste en asignar las direcciones IP disponibles del ámbito DHCP a los dispositivos que solicitan conectividad de red. La asignación dinámica es útil para dispositivos que no requieren una dirección IP fija.

### Tiempo de Arrendamiento y Opciones de Ámbito

Cuando un dispositivo obtiene una dirección IP de un servidor DHCP, lo hace por un periodo específico llamado tiempo de arrendamiento. Los tiempos de arrendamiento se pueden personalizar para satisfacer los requisitos del entorno de red. Además, las opciones de alcance de DHCP pueden configurarse para proporcionar parámetros adicionales, como direcciones de servidor DNS y pasarelas predeterminadas, a los dispositivos.

### Retransmisión de solicitudes DHCP entre subredes {#relevo-dhcp-y-ayudante-ipremisión-upd}

Un agente de retransmisión DHCP reenvía mensajes entre clientes y servidores de distintas subredes. En un diseño IPv4 básico, el servidor usa `giaddr`, la dirección del agente, para escoger la subred del cliente y el grupo de direcciones. Compara el valor recibido con el ámbito seleccionado para distinguir un fallo de retransmisión de un problema del grupo. [RFC 2131, sección 4.3.1](https://www.rfc-editor.org/rfc/rfc2131#section-4.3.1)

## DNS: Traducción de nombres a direcciones IP

{{< youtube id="mpQZVYPuDGU" >}}

**El Sistema de Nombres de Dominio (DNS)** es un servicio de red crítico que traduce nombres de dominio legibles por humanos en sus correspondientes direcciones IP, permitiendo a los dispositivos localizarse y comunicarse entre sí a través de Internet y otras redes.

### Tipos de registro y jerarquía global

DNS utiliza varios tipos de registros para gestionar diferentes tipos de información. Estos incluyen:

- **Dirección (A)**: Asigna un nombre de dominio a una dirección IPv4.
- **AAAA**: Asigna un nombre de dominio a una dirección IPv6.
- **Nombre canónico (CNAME)**: Proporciona un alias o nombre alternativo para un nombre de dominio existente.
- **Intercambio de correo (MX)**: Especifica el servidor de correo responsable de aceptar mensajes de correo electrónico para un dominio.
- **Inicio de autoridad (SOA)**: Contiene información administrativa sobre una zona DNS.
- **Puntero (PTR)**: Realiza una búsqueda DNS inversa, asignando una dirección IP a un nombre de dominio.
- **Texto (TXT)**: Almacena datos de texto arbitrarios asociados a un dominio.
- **Servicio (SRV)**: Define la ubicación de servicios específicos dentro de un dominio.
- **Servidor de nombres (NS)**: Indica los servidores DNS autoritativos de un dominio.

Los servidores raíz tienen autoridad sobre la zona raíz y remiten al resolvedor a los servidores de dominios de nivel superior como .com y .org. Estos indican dónde consultar los dominios delegados.

### DNS Interno vs. Externo y Transferencias de Zona

El DNS puede clasificarse en DNS interno y DNS externo. El DNS interno gestiona la resolución de nombres dentro de la red privada de una organización, mientras que el DNS externo gestiona la resolución para dominios de acceso público.

Las transferencias de zona son mecanismos utilizados para replicar los datos de zona DNS entre servidores de nombres autorizados. Estas transferencias aseguran una información consistente y actualizada a través de múltiples servidores DNS.

### Almacenamiento en caché DNS y tiempo de vida (TTL)

La caché DNS guarda respuestas para evitar repetir consultas. El TTL limita cuánto tiempo se reutiliza una respuesta en condiciones normales. Tras un cambio, compara la respuesta autoritativa con la del resolvedor recursivo.

### DNS inverso y búsqueda recursiva

El DNS inverso, también conocido como búsqueda inversa, es el proceso de resolver una dirección IP a su correspondiente nombre de dominio. La búsqueda recursiva se refiere al proceso de consulta DNS en el que un resolutor DNS atraviesa la jerarquía DNS para obtener la dirección IP asociada a un nombre de dominio dado.

## NTP: Sincronización de la hora de red

**El Protocolo de Tiempo de Red (NTP)** es un protocolo de red que asegura la sincronización precisa del tiempo a través de dispositivos y redes. El mantenimiento preciso de la hora es vital para numerosas funciones de red, incluyendo autenticación, registro y coordinación entre sistemas.

### Estrato y Fuentes de Tiempo

El estrato NTP indica la posición en la jerarquía de sincronización. Un servidor primario de estrato 1 se conecta a un reloj de referencia, como un receptor GNSS. Un servidor sincronizado por NTP anuncia el estrato siguiente al de su fuente. Comprueba también el desfase, el retardo y el estado de la fuente. El estrato no mide el error actual del reloj. [Especificación de NTPv4](https://www.rfc-editor.org/rfc/rfc5905)

### Clientes y servidores

En una infraestructura NTP, los clientes consultan a los servidores NTP para obtener información horaria precisa. Los servidores NTP mantienen referencias horarias precisas y proporcionan servicios de sincronización a los clientes.

### Verifica una fuente horaria autenticada {#verify-authenticated-time-source}

Usa los registros proporcionados. La política del sitio exige una muestra autenticada con Network Time Security (NTS) y un desfase absoluto del reloj de 10 ms como máximo. La fuente A indica un desfase de 2 ms. El establecimiento de claves de NTS terminó correctamente, pero su última muestra carece de autenticación NTS verificada. La fuente B indica un desfase de 8 ms y una muestra horaria autenticada válida.

Elige la fuente B. Los dos desfases cumplen el límite, pero solo B satisface ambas condiciones. El intercambio de claves prepara al cliente para NTS. El cliente aún debe verificar la autenticación de la muestra NTP que usa.

Registra la fuente seleccionada, el desfase observado y el resultado de autenticación de la misma muestra. Si falta un registro, deja la fuente horaria sin verificar. [Especificación de Network Time Security](https://www.rfc-editor.org/rfc/rfc8915)

Tras un corte del enlace, la última muestra autenticada de B resulta ser anterior al fallo. La muestra más reciente indica un desfase de 4 ms, pero carece de un resultado de autenticación verificado. Deja B sin verificar hasta que una muestra nueva y autenticada cumpla el límite de 10 ms. Registra la hora, el desfase y el resultado de autenticación de la misma muestra.

## Arquitectura de redes corporativas y de centros de datos

{{< youtube id="23H0nA-_4YE" >}}

Para garantizar operaciones de red eficientes y escalables, las organizaciones suelen implantar marcos arquitectónicos específicos. Dos arquitecturas de red comúnmente utilizadas son la arquitectura de tres niveles y la arquitectura de columna vertebral y hoja.

### Arquitectura de tres niveles

La arquitectura de tres niveles comprende las siguientes capas:

1. **Núcleo**: La capa de núcleo proporciona conectividad de alta velocidad entre las diferentes partes de la red y sirve de columna vertebral para la transmisión de datos.
2. 2. **Capa de distribución/agregación**: La capa de distribución agrega conexiones desde los conmutadores de la capa de acceso y proporciona funciones de aplicación de políticas, filtrado y seguridad.
3. **Acceso/Extremo**: La capa de acceso conecta dispositivos de usuario final, como ordenadores y teléfonos IP, a la red.

Esta arquitectura proporciona escalabilidad, tolerancia a fallos y segmentación lógica de los servicios de red.

### Redes definidas por software

Las redes definidas por software (SDN) son un enfoque arquitectónico que separa el plano de control, responsable de la toma de decisiones en la red, del plano de datos, responsable del reenvío de datos. SDN consta de las siguientes capas:

1. **Capa de aplicación**: Esta capa incluye las aplicaciones y servicios de red que interactúan con el controlador SDN.
2. **Capa de control**: La capa de control está formada por el controlador SDN, que gestiona las políticas y la configuración de la red.
3. **Capa de infraestructura**: La capa de infraestructura está formada por los conmutadores y enrutadores de red que reenvían los paquetes de datos siguiendo las instrucciones del controlador SDN.
4. **Plano de gestión**: El plano de gestión se encarga de las tareas de gestión de la red, como la supervisión, el aprovisionamiento y la seguridad.

SDN ofrece flexibilidad, gestión centralizada y programabilidad, lo que permite a las organizaciones adaptar su infraestructura de red a las necesidades cambiantes.

### Arquitectura de columna y hoja

La arquitectura de columna vertebral y hoja es una solución escalable y de gran ancho de banda para redes de centros de datos. Consta de los siguientes componentes:

- **Control definido por software**: La topología spine-leaf describe cómo se conectan los conmutadores. Un controlador SDN opcional permite gestionar políticas de forma centralizada.
- **Conmutación en la parte superior del rack**: Cada bastidor del centro de datos está conectado a un conmutador en la parte superior del bastidor, que proporciona conectividad a los servidores y otros dispositivos.
- **Cableado troncal**: La capa troncal está formada por conmutadores de alta velocidad que interconectan todos los conmutadores de hoja.
- **Flujos de tráfico**: En la arquitectura spine y leaf, los flujos de tráfico se producen tanto de norte a sur (entre el centro de datos y las redes externas) como de este a oeste (entre servidores dentro del centro de datos).

Esta arquitectura ofrece mayor rendimiento, escalabilidad y tolerancia a fallos para entornos de centros de datos.

## Conceptos de nube y opciones de conectividad

La computación en nube ha revolucionado la forma en que las organizaciones almacenan, procesan y acceden a datos y aplicaciones. Comprender los conceptos de nube y las opciones de conectividad es crucial para aprovechar las ventajas de los servicios en la nube.

### Sucursal vs. Centro de datos local vs. Colocación

{{< youtube id="-V2NJCS6qSE" >}}

Al considerar la conectividad en la nube, las organizaciones deben elegir entre varias opciones de despliegue, como:

- **Sucursales**: Una sucursal puede usar un servicio de operador o un túnel VPN sobre un enlace disponible. Selecciona por separado el transporte y el cifrado.
- **Centro de datos local**: Una conexión directa ofrece un camino privado. Comprueba si hay cifrado. AWS Direct Connect no cifra el tráfico en tránsito de forma predeterminada. [Cifrado en AWS Direct Connect](https://docs.aws.amazon.com/directconnect/latest/UserGuide/encryption-in-transit.html)
- **Ubicación**: Las organizaciones que colocan su infraestructura en centros de datos de terceros pueden aprovechar las opciones de conectividad del centro de datos, como las conexiones cruzadas directas con los proveedores de nube.

Cada opción de despliegue tiene sus propias consideraciones en cuanto a diseño de red, seguridad y rendimiento.

### Redes de área de almacenamiento

{{< youtube id="prkPpAPm4lA" >}}

Las redes de área de almacenamiento (SAN) proporcionan conectividad de almacenamiento de alto rendimiento a través de redes dedicadas. Las SAN admiten varios tipos de conexión, entre ellos:

- **Canal de fibra sobre Ethernet (FCoE)**: FCoE permite el transporte de tráfico de almacenamiento Fibre Channel a través de redes Ethernet, reduciendo la necesidad de redes específicas de almacenamiento separadas.
- **Canal de fibra**: Fibre Channel es un protocolo de almacenamiento de alta velocidad que facilita transferencias de datos rápidas y fiables entre servidores y dispositivos de almacenamiento.
- **Internet Small Computer Systems Interface (iSCSI)**: iSCSI permite el acceso al almacenamiento en bloque a través de redes IP, lo que lo convierte en una alternativa asequible y flexible al Canal de Fibra.

Las SAN son fundamentales para las aplicaciones que requieren un acceso de alta velocidad y baja latencia a los recursos de almacenamiento.

## Conclusión

Los servicios de red, las opciones de conectividad y los marcos arquitectónicos constituyen la base de la comunicación y el intercambio de datos modernos. DHCP simplifica la configuración de la red, DNS traduce los nombres de dominio en direcciones IP y NTP garantiza una sincronización horaria precisa. La comprensión de la arquitectura de redes corporativas y de centros de datos, como la arquitectura de tres niveles y la arquitectura de columna vertebral y hoja, ayuda a diseñar redes escalables y eficientes. Además, familiarizarse con los conceptos de la nube y las opciones de conectividad permite a las organizaciones tomar decisiones informadas sobre el aprovechamiento de los servicios en la nube. Al comprender estos conceptos fundamentales, los administradores de red pueden crear infraestructuras de red sólidas y fiables que satisfagan las necesidades cambiantes de las empresas.

## Referencias

- DHCP: [RFC 2131](https://www.ietf.org/rfc/rfc2131.txt)
- DNS: [RFC 1035](https://www.ietf.org/rfc/rfc1035.txt)
- [NTPv4](https://www.rfc-editor.org/rfc/rfc5905)
- [NTS](https://www.rfc-editor.org/rfc/rfc8915)
- Conceptos de nube: [Introducción a la computación en la nube](https://aws.amazon.com/what-is-cloud-computing/)
- [Objetivo 3.4 del N10-009, configuración de servicios de red (versión 6.0, PDF)](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652)

## Objetivos del examen sobre servicios IPv6 y vías de administración

Los equipos IPv6 forman direcciones a partir de anuncios de router mediante la autoconfiguración de direcciones sin estado (SLAAC). Según el diseño, DHCPv6 también aporta configuración. DNSSEC valida el origen y la integridad de los datos DNS. DNS sobre HTTPS y DNS sobre TLS cifran el transporte entre cliente y resolutor, pero por sí solos no garantizan respuestas correctas. NTP sincroniza relojes. El protocolo de tiempo de precisión mejora la sincronización en redes compatibles y Network Time Security autentica los intercambios NTP. Elige la fuente y la protección según la precisión y confianza necesarias.

Una VPN entre sitios une redes y una VPN de cliente a sitio conecta a un usuario remoto. Un portal sin cliente dedicado ofrece acceso por navegador. El túnel dividido envía ciertos destinos por la VPN y el resto por la conexión local. El túnel completo dirige el tráfico enrutado del cliente por la puerta de enlace VPN. Indica rutas, servicio DNS y controles de cada diseño.

Administra mediante SSH, interfaz gráfica, API o consola. Un servidor de salto centraliza el acceso administrativo controlado. La administración en banda usa la red de producción. Fuera de banda usa una vía separada, útil durante fallos de producción, con controles de acceso y supervisión propios. Documenta usuarios autorizados y destino de los registros de acceso.

## Distinguir asignaciones locales de respuestas DNS (objetivo 3.4)

Un equipo abre la versión antigua de un sitio y otro llega al servidor nuevo. Ambos reciben la respuesta esperada al consultar directamente al mismo resolutor DNS. **Compara la dirección usada por cada aplicación con la respuesta del resolutor.**

El archivo hosts local vincula nombres con direcciones en un equipo. Según el sistema operativo y la aplicación, una entrada local tiene prioridad sobre DNS. Revisa el archivo, el orden de resolución y la caché de la aplicación afectada. Una consulta DNS directa omite algunos pasos.

En papel, asigna a PC-A una entrada hosts obsoleta para `app.lab.example` y a SRV1 el registro DNS vigente. Explica cómo cambiar el registro compartido afectaría a otros clientes. Tras la corrección local autorizada, comprueba la dirección resuelta y el contenido del sitio.

### Resolver una respuesta DNS obsoleta (objetivo 3.4)

Analiza en papel una migración planificada. El **primario** tiene la zona actualizada. El **secundario** recibe una copia por transferencia de zona. Ambos dan respuestas autoritativas para su zona. Un **resolutor recursivo** sigue referencias o usa respuestas en caché en nombre del cliente.

| Sistema consultado | Número de serie de zona | Respuesta para el servicio |
|---|---|---|
| Primario | 42 | Dirección nueva |
| Secundario | 41 | Dirección antigua |
| Resolutor recursivo, respuesta no autoritativa | No visible | Dirección antigua, quedan 90 segundos de TTL |

**Primera comprobación.** Investiga la replicación al secundario. Renovar la caché del cliente deja un servidor autoritativo con datos antiguos. Cuando coincidan los números de serie, verifica ambas respuestas autoritativas y repite la consulta al resolutor al vencer el TTL anterior. Comprueba por separado A o AAAA en la zona directa y PTR en la inversa. Actualizar una zona no actualiza la otra automáticamente.

### Diagnostica una respuesta DNS negativa en caché {#diagnose-cached-negative-dns-answer}

**Compara la respuesta autoritativa con la caché del resolutor recursivo.** A las 10:00:00, el resolutor guardó `NXDOMAIN` para `app.lab.example` durante 120 segundos. A las 10:00:40, ambos servidores autoritativos tenían el registro `A` nuevo. A las 10:01:00, el resolutor aún devolvía `NXDOMAIN`, con 60 segundos de vigencia para la respuesta negativa.

**Conserva el registro nuevo.** Anota el resolutor, el código de respuesta y el TTL restante. A las 10:02:05, repite la consulta `A` con ese resolutor y comprueba la dirección del servicio. Una consulta `AAAA` separada con `NOERROR`, una respuesta vacía y el registro `SOA` de la zona indica que el nombre existe y carece de un registro del tipo solicitado.

[Cómo guardan las respuestas negativas los resolutores recursivos](https://www.rfc-editor.org/rfc/rfc2308.html#section-5)

### Comprobar la ruta predeterminada IPv6 (objetivo 3.4)

Un cliente recibe una dirección IPv6 por DHCPv6 y resuelve el registro AAAA de un servidor. Las transferencias locales funcionan, pero falta una ruta fuera de la subred. Revisa el anuncio del router y su **tiempo de vida como router**. Un valor cero excluye al emisor como router predeterminado. Asignar direcciones por DHCPv6 no proporciona por sí solo la puerta predeterminada. Con SLAAC comprueba también si el prefijo anunciado permite la configuración autónoma.

### Elegir una vía de acceso durante un fallo (objetivo 3.5)

Un fallo de enrutamiento en producción deja inaccesible el servidor de salto habitual. Pasar de la interfaz gráfica a SSH por la misma ruta no resuelve el problema. Elige una **consola fuera de banda** autorizada y accesible por otra vía. Verifica los controles de identidad y el registro de sesiones antes del mantenimiento. Una vez recuperadas las rutas, prueba la administración en banda desde el servidor de salto y confirma la reanudación de las comprobaciones automáticas por API.

### Elegir una interfaz de administración (objetivo 3.5)

Usa **SSH** para una sesión cifrada de línea de comandos, una **interfaz gráfica de usuario (GUI)** para consultar el estado de forma interactiva o una **interfaz de programación de aplicaciones (API)** para consultas de inventario repetibles. Una **consola** local da acceso directo si falla la red. Un servidor de consola remoto aún necesita una ruta operativa al administrador. Comprueba su red de administración antes de depender de la recuperación remota.

### Distinguir reservas y exclusiones (objetivo 3.4)

Una impresora necesita una dirección previsible por DHCP. Una **reserva** vincula una dirección con su identidad de cliente. Un router configurado manualmente no usa concesión. Mantén su dirección fuera del intervalo dinámico o define una **exclusión**. Verifica la concesión de la impresora y compara la puerta de enlace y el resolutor ofrecidos con las opciones autorizadas del ámbito. Si cambia el adaptador de red, comprueba el identificador de cliente antes de modificar el ámbito.

### Protege una transferencia de zona y comprueba las vistas DNS (objetivo 3.4)

Consulta el resolvedor interno desde su red y el público desde la suya. El primero debe devolver la dirección privada de la aplicación y el segundo, la dirección del servicio público. Registra la respuesta y el TTL. Comprueba el resolvedor configurado en el cliente y la vista antes de cambiar una zona.

Un servidor secundario autorizado necesita el nuevo número de serie de la zona interna. TSIG autentica mensajes DNS mediante un secreto compartido y protege su integridad. Para proteger el contenido en tránsito, usa transferencias de zona sobre TLS con autenticación y autorización de los pares cuando haya soporte. Verifica que los números de serie coincidan y que solo los secundarios autorizados hagan transferencias. [Especificación de TSIG](https://www.rfc-editor.org/rfc/rfc8945) · [Requisitos de transferencias sobre TLS](https://www.rfc-editor.org/rfc/rfc9103#section-7.5)

### Comprueba DNSSEC con DNS cifrado (objetivo 3.4) {#check-dnssec-over-encrypted-dns}

El laboratorio exige una conexión autenticada de DNS sobre HTTPS (DoH) y validación de DNSSEC. Ambos resolutores superan la prueba de conexión DoH. El resolutor A devuelve la respuesta esperada para un registro con firma válida. Rechaza el registro facilitado con firma no válida y registra el fallo de validación de DNSSEC. El resolutor B devuelve ambas respuestas.

Aprueba A para esta política. Registra el resultado de la conexión DoH y los dos resultados de DNSSEC del mismo resolutor. La conexión cifrada confirma la protección del transporte en esta prueba. Los registros firmados comprueban si el resolutor exige la validación.

[Requisitos de validación de DNSSEC](https://www.rfc-editor.org/rfc/rfc4035#section-5)

## Siguientes pasos

Sigue con [Computación en la nube y conceptos de infraestructura (en inglés)](https://simeononsecurity.com/network-plus/cloud-computing-infrastructure-concepts/) o vuelve al [curso Network+](/network-plus-start/).

## Laboratorio progresivo, etapa 05: servicios de red

Amplía la [topología compartida](/network-plus-start/#laboratorio-progresivo-n10-009) en una copia aislada del simulador. Guarda el estado inicial como `05-before`.

**Configura y verifica.** Registra el resultado esperado y el observado para DHCP DORA y retransmisión, DNS recursivo, transferencias protegidas, vistas DNS, DNSSEC, DoH, DoT, NTP, PTP, NTS, administración por VPN, bastiones y arquitectura. Asocia cada decisión a un equipo de la topología.

### Fallo y recuperación

Configura una dirección de destino incorrecta en el agente DHCP. Demuestra que no llega la oferta, corrige el destino y renueva la concesión del cliente.

### Localizar el fallo de una concesión DHCP (objetivos 3.4 y 5.3) {#locate-failed-dhcp-lease}

PC-A aún llega a SRV1 con una concesión DHCP vigente. PC-B empieza sin concesión. Ambos puertos pertenecen a la VLAN 10. Usa estos registros para localizar el primer punto de fallo.

| Observación | Interpretación |
|---|---|
| El mensaje `DHCPDISCOVER` de PC-B llega a R1 por la VLAN 10. | La difusión del cliente llega al agente de retransmisión. |
| R1 reenvía la solicitud a una dirección de servidor incorrecta. | El destino del agente difiere de la dirección de SRV1 en la configuración de referencia. |
| SRV1 no registra solicitudes de PC-B. El grupo `USERS` tiene siete direcciones libres. | El fallo ocurre antes de que SRV1 asigne una dirección. |

Restablece SRV1 como destino del agente en el laboratorio. Inicia un intercambio nuevo en PC-B. Registra el descubrimiento, la oferta, la solicitud y la confirmación (DORA). Compara la dirección, el prefijo, la puerta de enlace y el servidor DNS con el plan del laboratorio. La conexión de PC-A solo confirma que ese equipo sigue teniendo servicio.

[Asignación de direcciones por DHCP, RFC 2131](https://www.rfc-editor.org/rfc/rfc2131.html#section-3.1)

### Entrega y criterio de aprobación

Entrega **`05-network-services-connectivity-options-architecture.md`** con el objetivo, los nodos afectados, el riesgo, la reversión, las pruebas iniciales, del fallo y de la recuperación, y la confirmación de limpieza.

**Aprobado.** El registro cubre los temas, demuestra el diagnóstico y confirma la recuperación del servicio y la limpieza.

[Etapa anterior (en inglés)](https://simeononsecurity.com/network-plus/mastering-network-ports-protocols-guide-secure-communication-networking/) | [Etapa siguiente](/network-plus/routing-technologies-concepts/)

### Procedimiento repetible y datos de muestra

Activa DHCP en SRV1. Crea el grupo `USERS` con puerta de enlace `10.10.10.1`, DNS `10.10.30.10`, inicio `10.10.10.100` y máscara `255.255.255.0`. Añade `ip helper-address 10.10.30.10` en R1 G0/1.10. Limita el grupo a 25 direcciones. PC-A debe recibir por DHCP una dirección libre entre `10.10.10.100` y `10.10.10.124`, con prefijo /24. Registra descubrimiento, oferta, solicitud y confirmación (DORA) en el modo de simulación. Usa estas muestras de tiempo: `NTPv4 source 10.10.30.10, stratum 3, offset 4 ms` · `NTS cookie accepted, authenticated NTP exchange` · `PTP grandmaster GM1, offset 180 ns`. Documenta el diseño de DoH, DoT, las transferencias protegidas y los bastiones. Packet Tracer no implementa por completo esas funciones.

### Referencias del examen

- [Objetivos del examen CompTIA Network+ N10-009](https://comptiacdn.azureedge.net/webcontent/docs/default-source/exam-objectives/comptia-network-n10-009-exam-objectives-%284-0%29-%281%29.pdf?sfvrsn=f31cc6c4_4)
- [Objetivos vigentes del N10-009, versión 6.0 (PDF)](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652)
