---
title: "CompTIA Network+ N10-009: selección de rutas y conmutación de la puerta de enlace · QoS"
date: 2023-07-07
lastmod: 2027-01-01
toc: true
draft: false
description: "Compara la preferencia de rutas, el prefijo más largo y la conmutación de la puerta de enlace. Verifica OSPF para N10-009. Verifica las colas de QoS."
genre: ["Tecnología", "Red", "Enrutamiento", "Protocolos de red", "Gestión de redes", "Enrutamiento dinámico", "Enrutamiento estático", "Gestión del ancho de banda", "Calidad del servicio", "Dispositivos de red"]
tags: ["tecnologías de enrutamiento", "protocolos de enrutamiento dinámico", "RIP", "OSPF", "EIGRP", "BGP", "estado del enlace", "vector distancia", "protocolos de encaminamiento híbridos", "enrutamiento estático", "rutas por defecto", "distancia administrativa", "ruta exterior", "enrutamiento interior", "tiempo de vivir", "gestión del ancho de banda", "moldeado del tráfico", "calidad del servicio", "dispositivos de red", "routers", "interruptores", "cortafuegos", "balanceadores de carga", "puntos de acceso", "optimización de la red", "rendimiento de la red", "seguridad de la red", "arquitectura de red", "tráfico de red"]
cover: "/img/cover/An_illustration_of_interconnected_network_devi.webp"
coverAlt: "Ilustración de dispositivos de red interconectados con flujo de datos entre ellos."
coverCaption: "Navegando por la autopista digital: Optimizar el enrutamiento de red para obtener el máximo rendimiento"
---

{{< section-alias "click-here-to-return-to-the-network-plus-course-page" >}}

[Volver al curso de Network+](/network-plus-start)

## Introducción

En el mundo interconectado de hoy en día, el enrutamiento eficiente de la red es esencial para una transmisión y comunicación de datos sin problemas. Las tecnologías y conceptos de enrutamiento desempeñan un papel crucial a la hora de dirigir el tráfico de red y optimizar su rendimiento. Este artículo explora varios protocolos de enrutamiento, como RIP, OSPF, EIGRP y BGP, junto con protocolos de estado de enlace, vector distancia y enrutamiento híbrido. También profundizaremos en la configuración y el uso del enrutamiento estático y las rutas por defecto. Además, compararemos y contrastaremos diferentes dispositivos y su ubicación en la red.

{{< youtube id="YRzr56cwgCg" >}}

## Protocolos de enrutamiento dinámico

Los protocolos de enrutamiento dinámico están diseñados para automatizar el proceso de intercambio de información de enrutamiento entre routers. Se adaptan a los cambios en la red, como modificaciones en la topología o fallos en los enlaces, actualizando dinámicamente las tablas de enrutamiento. Veamos algunos de los protocolos de enrutamiento dinámico más utilizados:

### Protocolo de información de enrutamiento (RIP) {#protocolo-de-enrutamiento-de-internet-rip}

RIP es un protocolo de vector de distancia que usa el número de saltos como métrica predeterminada. El valor 16 indica que el destino es inalcanzable. RIPv2 anuncia rutas IPv4. Para IPv6 se usa RIPng. [Especificación de RIPv2](https://www.rfc-editor.org/rfc/rfc2453) · [Especificación de RIPng](https://www.rfc-editor.org/rfc/rfc2080)

### Abrir primero el camino más corto (OSPF)

OSPF usa el algoritmo de Dijkstra y suma los costes de salida de las interfaces. Prefiere el menor coste total. Algunos equipos calculan el coste predeterminado según el ancho de banda. Comprueba el ancho de banda de referencia y los costes configurados. [RFC 2328, sección 16](https://www.rfc-editor.org/rfc/rfc2328#section-16)

### Protocolo de Enrutamiento de Pasarela Interior Mejorado (EIGRP)

Cisco desarrolló EIGRP como protocolo avanzado de vector de distancia. Algunos materiales lo llaman híbrido. Usa el algoritmo DUAL y admite balanceo entre rutas de coste desigual y resumen de rutas.

### Protocolo de Pasarela Fronteriza (BGP)

Border Gateway Protocol (BGP) es un protocolo de pasarela exterior utilizado para el enrutamiento entre sistemas autónomos (AS) en Internet. BGP es altamente escalable y permite a los sistemas autónomos intercambiar información de enrutamiento. Utiliza atributos y políticas de ruta para tomar decisiones de enrutamiento basadas en factores como políticas de red, longitud de ruta y ruta AS.

## Protocolos de estado de enlace, vector distancia y enrutamiento híbrido

Los protocolos de enrutamiento se pueden clasificar en estado de enlace, vector distancia e híbridos en función de su funcionamiento y de la información que utilizan para determinar las rutas.

### Protocolos de enrutamiento de estado de enlace

Los routers OSPF sincronizan en cada área una base de datos de estado de enlace y usan sus costes para calcular caminos. Los routers de frontera anuncian prefijos alcanzables entre áreas.

### Protocolos de enrutamiento vector distancia

Los protocolos de enrutamiento vectorial de distancia, como RIP, utilizan una métrica simple (como el recuento de saltos) e intercambian información de enrutamiento con los routers vecinos. Los routers anuncian periódicamente sus tablas de enrutamiento a los routers vecinos, lo que les permite hacerse una idea de la red. Los protocolos de vector distancia tienen un conocimiento limitado de la red global y pueden ser propensos a los bucles de enrutamiento.

### Protocolos de enrutamiento híbridos

EIGRP mantiene una tabla con los destinos y caminos anunciados por sus vecinos. DUAL evalúa esos caminos e identifica alternativas utilizables. Esta tabla cumple una función distinta de la base de datos de enlaces de un área OSPF.

## Enrutamiento estático y rutas por defecto

El enrutamiento estático implica la configuración manual de la tabla de enrutamiento en los routers, especificando las rutas para llegar a redes específicas. Se suele utilizar en escenarios en los que los cambios en la topología de la red son mínimos o predecibles. Las rutas estáticas son fáciles de configurar y pueden ser útiles para redes pequeñas o segmentos de red específicos.

Una ruta por defecto, también conocida como pasarela de último recurso, se utiliza cuando no existe una ruta explícita para una red de destino. Actúa como ruta comodín y se configura en los routers para dirigir el tráfico a una pasarela por defecto cuando el router no conoce la red de destino.

## Distancia Administrativa, Exterior vs. Interior, y Tiempo de Vida

{{< youtube id="HR59xk4umWY" >}}

### Distancia administrativa

La distancia administrativa (AD) prioriza fuentes que ofrecen rutas utilizables al mismo prefijo. Cisco IOS usa 110 para OSPF y 120 para RIP de forma predeterminada. Con el mismo prefijo se prefiere OSPF. La AD es local y configurable. [Referencia de Cisco sobre distancia administrativa](https://www.cisco.com/c/en/us/support/docs/ip/border-gateway-protocol-bgp/15986-admin-distance.html)

### Enrutamiento Exterior vs. Enrutamiento Interior

Los protocolos de enrutamiento exterior, como BGP, se utilizan para intercambiar información de enrutamiento entre sistemas autónomos (AS). Se encargan del encaminamiento entre distintas organizaciones y proveedores de servicios. Por otro lado, los protocolos de enrutamiento interior, como RIP, OSPF y EIGRP, se utilizan para el enrutamiento dentro de un sistema autónomo.

### Tiempo de vida (TTL)

El tiempo de vida (TTL) limita cuánto tiempo permanece en tránsito un paquete IPv4. Cada router que lo reenvía resta al menos uno. En IPv6, cada reenvío resta uno del límite de saltos. El paquete se descarta al llegar a cero. [Reenvío en IPv4](https://www.rfc-editor.org/rfc/rfc1812#section-5.2.4.3) · [Cabecera IPv6](https://www.rfc-editor.org/rfc/rfc8200#section-3)

## Gestión del ancho de banda

Una gestión eficiente del ancho de banda es crucial para optimizar el rendimiento de la red y asegurar un flujo fluido del tráfico. Dos aspectos importantes de la gestión del ancho de banda son la conformación del tráfico y la calidad del servicio (QoS).

### Conformación del tráfico

La conformación del tráfico es una técnica utilizada para controlar la velocidad de transmisión de datos en una red. Si el tráfico supera la tasa de transmisión configurada, el conformador encola paquetes y los envía cuando vuelve a haber capacidad. La política de planificación decide qué clase se atiende primero. La cola añade retardo y descarta paquetes si se llena. [Ejemplo de cálculo de una cola (en inglés)](https://simeononsecurity.com/network-plus/bandwidth-management-qos-networkplus-certification-exam-guide/#shape-or-police-a-traffic-burst)

### Calidad de servicio (QoS)

La calidad de servicio (QoS) se refiere a la capacidad de una red para priorizar y asignar recursos a diferentes tipos de tráfico en función de su importancia y requisitos. Los mecanismos de QoS, como la priorización del tráfico, la asignación de ancho de banda y la gestión de la congestión, ayudan a garantizar un rendimiento óptimo para aplicaciones en tiempo real como voz y vídeo.

### Verifica el retraso de la cola de salida {#verify-egress-queue-delay}

Durante una copia de seguridad, aumenta el retraso de las llamadas y se llena la cola de salida del enlace de la sucursal. Los registros de enrutamiento muestran el mismo salto siguiente antes y durante la copia.

Compara el retraso y la pérdida de paquetes por clase en ambos intervalos. Prueba en el laboratorio la política que prioriza las llamadas autorizadas con la copia en curso. Registra el retraso de las llamadas, la velocidad de la copia, los descartes de la cola y el salto siguiente.

## Comparación y colocación de dispositivos

Los distintos dispositivos desempeñan funciones específicas en una red y tienen características diversas que los hacen adecuados para tareas concretas. Comparemos y contrastemos algunos dispositivos de red comunes y analicemos su ubicación adecuada:

- **Enrutadores**: Los routers se encargan de dirigir el tráfico entre diferentes redes. Funcionan en la capa de red (Capa 3) y utilizan protocolos de encaminamiento para determinar la mejor ruta para la transmisión de datos.

- **Conmutadores**: Los conmutadores operan en la capa de enlace de datos (Capa 2) y facilitan la comunicación entre dispositivos dentro de una red de área local (LAN). Utilizan las direcciones MAC para reenviar los paquetes de datos a su destinatario.

- **Cortafuegos**: Los cortafuegos protegen las redes de accesos no autorizados y tráfico malicioso. Aplican políticas de seguridad inspeccionando el tráfico de red y permitiendo o bloqueando conexiones específicas basándose en reglas predefinidas.

- **Equilibradores de carga**: Los equilibradores de carga distribuyen el tráfico de red entrante entre varios servidores para optimizar la utilización de los recursos, mejorar el rendimiento y garantizar una alta disponibilidad.

- **Puntos de acceso**: Los puntos de acceso (AP) proporcionan conectividad inalámbrica a los dispositivos de una red. Permiten la comunicación inalámbrica mediante la transmisión y recepción de datos entre los dispositivos inalámbricos y la red cableada.

La ubicación de estos dispositivos depende de la arquitectura y los requisitos de la red. **Los enrutadores** suelen situarse en el perímetro de la red para gestionar el tráfico entre redes. **Los conmutadores** se instalan dentro de las LAN para conectar dispositivos y facilitar la comunicación local. **Los cortafuegos** se colocan entre las redes para protegerlas de amenazas externas. **Los equilibradores de carga** se colocan delante de los servidores web para distribuir el tráfico de forma eficiente. **Los puntos de acceso** se colocan estratégicamente para proporcionar cobertura inalámbrica en las zonas deseadas.

______

## Conclusión

Comprender las **tecnologías y conceptos de enrutamiento** es crucial para los administradores de red y profesionales de TI. **Los protocolos de enrutamiento dinámico** como **RIP, OSPF, EIGRP y BGP** automatizan el proceso de intercambio de información de enrutamiento y se adaptan a los cambios de la red. **Los protocolos de enrutamiento de estado de enlace, vector distancia e híbridos** ofrecen distintos enfoques para determinar las rutas óptimas. **El enrutamiento estático y las rutas por defecto** proporcionan un control manual sobre las decisiones de enrutamiento. Las técnicas de **gestión del ancho de banda**, como la **formación del tráfico y la QoS**, garantizan una utilización eficaz de la red. Comparar y colocar adecuadamente los dispositivos de red mejora el rendimiento y la seguridad de la red.

Al dominar las **tecnologías y conceptos de enrutamiento**, los administradores de red pueden construir **redes robustas y eficientes** que satisfagan las exigencias de la conectividad moderna.

## Objetivos del examen sobre selección de rutas y redundancia de puertas de enlace

Cada protocolo usa sus métricas y políticas para elegir candidatos. Entre rutas utilizables para el mismo prefijo, la preferencia o la distancia administrativa decide qué fuente se instala. El reenvío usa el prefijo instalado más largo que encaja con el destino en la tabla de reenvío (FIB). La ruta por defecto se aplica si no hay una coincidencia más específica.

N10-009 cita BGP, EIGRP y OSPF para el enrutamiento dinámico. EIGRP es un protocolo avanzado de vector de distancia. Algunos textos lo llaman híbrido, aunque no crea el mapa topológico completo de OSPF. RIP y RIPng sirven de contraste y no figuran en los objetivos actuales. RIPv2 transporta rutas IPv4 y RIPng es la versión independiente para IPv6.

La traducción de direcciones (NAT) modifica direcciones al cruzar el límite de una red. La traducción de puertos (PAT) también usa puertos de transporte para compartir una dirección externa entre equipos internos. Un protocolo de redundancia del primer salto (FHRP) permite a varias puertas de enlace ofrecer una IP virtual (VIP). Las subinterfaces admiten varias redes lógicas etiquetadas en una interfaz física del router. Anota en el laboratorio el equipo responsable de cada función, sentido de traducción, puerta de enlace del cliente y tráfico tras un fallo. El montaje básico de Packet Tracer con un router no demuestra la conmutación. Usa los registros provistos.

Distingue el temario obligatorio de los ejemplos complementarios mediante los [objetivos oficiales de N10-009](https://comptiacdn.azureedge.net/webcontent/docs/default-source/exam-objectives/comptia-network-n10-009-exam-objectives-%284-0%29-%281%29.pdf?sfvrsn=f31cc6c4_4).
- [Objetivos vigentes del N10-009 (PDF, 6.0)](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652)

### Interpretar registros de reenvío y conmutación (objetivo 2.1)

Con la ruta predeterminada y `192.0.2.0/24` instaladas, el tráfico a `192.0.2.40` sigue /24 por la **longitud del prefijo**. Al construir la tabla, la distancia administrativa distingue orígenes del mismo prefijo. Una distancia menor en la ruta predeterminada no desplaza a /24.

**Verifica la traducción.** Dos clientes internos solicitan el mismo servicio remoto desde puertos de igual número. PAT les asigna la misma dirección externa y distintos puertos de origen traducidos. Las asociaciones inversas entregan cada respuesta al cliente correcto. NAT estática 1:1 dedica una dirección traducida a cada dirección interna. El montaje básico carece de servicio externo más allá de R2. Analiza los registros en papel.

Usa este registro ficticio de **FHRP** para la comprobación. Ambas puertas solo existen en este ejercicio.

| Observación | Antes del mantenimiento | Durante el mantenimiento |
|---|---|---|
| Puerta A | Activa | Fuera de servicio |
| Puerta B | En espera | Activa |
| Puerta del cliente | VIP compartida | Misma VIP |
| Solicitud del cliente al servicio remoto | Éxito | Tiempo agotado |

**Decisión.** Los roles cambiaron según lo previsto, pero el servicio no se recuperó. Comprueba la ruta ascendente de B y el camino de vuelta. Conserva la VIP del cliente y repite la solicitud tras la reparación.

______

### Decide qué ruta se instala y cuál reenvía el tráfico (objetivo 2.1)

Para `192.0.2.0/24`, OSPF ofrece coste 30 con AD 110 y RIP ofrece dos saltos con AD 120. Ambos saltos siguientes son accesibles. Con los valores predeterminados de Cisco se instala OSPF para ese prefijo idéntico. Coste y número de saltos son medidas distintas.

La ruta estática por defecto con AD 1 también está instalada. El tráfico a `192.0.2.40` sigue la /24 y el destinado a `203.0.113.7` usa la ruta por defecto. Si OSPF se retira y RIP sigue siendo válido, se instala la /24 de RIP. Registra el prefijo, el origen, el siguiente salto y el resultado de una prueba de servicio después del cambio.

## Siguientes pasos

Continúa con [Gestión del ancho de banda y QoS (en inglés)](https://simeononsecurity.com/network-plus/bandwidth-management-qos-networkplus-certification-exam-guide/) o vuelve al [curso Network+](/network-plus-start/).

## Laboratorio progresivo, punto de control 06: enrutamiento

Amplía la [topología compartida del curso](/network-plus-start/#laboratorio-progresivo-n10-009) en una copia aislada del simulador. Guarda el estado inicial con el nombre `06-before`.

**Configura y verifica:** Prepara un diagrama, una configuración, una captura, un registro, un ticket o un informe de pruebas. Incluye la coincidencia del prefijo más largo, origen, métricas, rutas estáticas y por defecto, coste OSPF, NAT, PAT, FHRP, VIP y subinterfaces. Relaciona cada decisión con R1, R2, SW1, SW2, AP1, SRV1 o un equipo de la topología. Registra resultados esperados y observados.

### Introducir un fallo y recuperarse

Añade una ruta más específica con un siguiente salto incorrecto. Guarda pruebas de la ruta y el trazado. Elimina la ruta.

### Entrega y criterio de aprobación

Entrega **`06-routing-technologies-concepts.md`** con propósito, nodos afectados, riesgo, reversión y pruebas del estado inicial, fallo, recuperación y limpieza.

**Aprobado:** El registro cubre todos los temas, respalda el diagnóstico y demuestra la recuperación del servicio y la limpieza.

[Punto de control anterior](/network-plus/network-services-connectivity-options-architecture/) | [Punto de control siguiente (en inglés)](https://simeononsecurity.com/network-plus/ethernet-switching-vlans-port-configurations-security/)

### Recorrido reproducible y registro de ejemplo

Usa las subinterfaces y rutas del curso. Configura OSPF en R1 con `router ospf 1`, `network 10.10.0.0 0.0.255.255 area 0` y `network 10.255.0.0 0.0.0.3 area 0`. En R2, añade `network 10.255.0.0 0.0.0.3 area 0` y `network 198.51.100.1 0.0.0.0 area 0`. Verifica con `show ip ospf neighbor` y `show ip route ospf`. El vecino debe aparecer como `FULL` y R1 debe aprender `198.51.100.1/32`. Prueba el prefijo más largo con `show ip route <destination>`. Configura NAT/PAT solo en R2 después de identificar las interfaces interna y externa. Usa el registro FHRP suministrado, ya que el modelo tiene una sola puerta de enlace interna.

### Referencia del examen {#primary-reference}

Compara tu evidencia con el objetivo 2.1. Distingue las observaciones de FHRP del registro suministrado de las mediciones de tu simulador.

- [Objetivos vigentes del N10-009, versión 6.0 (PDF)](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652)
