---
title: "CompTIA Network+ N10-009: seguridad inalámbrica y acceso de dispositivos IoT"
date: 2023-07-24
lastmod: 2027-01-01
toc: true
draft: false
description: "Practica WPA2, WPA3, PSK, 802.1X y la segmentación de IoT para el Network+ N10-009. Documenta un fallo de laboratorio y verifica la recuperación."
genre: ["Examen de certificación CompTIA Network Plus", "Seguridad inalámbrica", "Acceso IoT", "Filtrado MAC", "Colocación de la antena", "Niveles de potencia", "Aislamiento de clientes", "Aislamiento de la red de invitados", "Claves compartidas", "EAP", "Geofencing", "Portal cautivo", "Seguridad IoT", "Redes inalámbricas", "Ciberseguridad", "Certificación informática", "Fundamentos de las redes", "Tecnologías de la información", "Aprendizaje en línea", "Desarrollo profesional"]
tags: ["CompTIA Network Plus", "Curso Red Plus", "Seguridad inalámbrica", "Acceso IoT", "Filtrado MAC", "Colocación de la antena", "Niveles de potencia", "Aislamiento de clientes", "Aislamiento de la red de invitados", "Claves compartidas", "EAP", "Geofencing", "Portal cautivo", "Seguridad IoT", "Redes inalámbricas", "Ciberseguridad", "Certificación informática", "Fundamentos de las redes", "Aprendizaje en línea", "Desarrollo profesional", "Seguridad de redes inalámbricas", "Tecnología inalámbrica", "Buenas prácticas de seguridad de redes", "Seguridad de los dispositivos IoT", "Directrices de la FCC", "Medidas de seguridad de la red", "Optimización de redes inalámbricas", "Rendimiento de la red inalámbrica", "Segmentación de redes IoT", "Autenticación de redes inalámbricas"]
cover: "/img/cover/A_cartoon_illustration_of_a_lock_securing_a_wi.webp"
coverAlt: "Ilustración animada de un candado que asegura una conexión de red inalámbrica."
coverCaption: "Libere el poder de las redes inalámbricas seguras y el acceso IoT"
---

{{< section-alias "click-here-to-return-to-the-network-plus-course-page" >}}

[Volver al curso de Network+](/network-plus-start)

Las redes inalámbricas se han convertido en una parte integral de nuestras vidas, proporcionando una conectividad conveniente y permitiendo el Internet de las Cosas (IoT). Sin embargo, con la creciente prevalencia de la tecnología inalámbrica, garantizar la **seguridad inalámbrica** se ha convertido en algo primordial. En este artículo, exploraremos las consideraciones clave para proteger las redes inalámbricas y gestionar el acceso a IoT.

## Implementación del filtrado MAC y colocación adecuada de la antena

**El filtrado MAC** permite o deniega conexiones según una lista de direcciones. Sirve para el inventario y las reglas básicas de acceso. Una dirección MAC visible se puede suplantar. Para una red personal, usa **WPA3 o WPA2** con una contraseña robusta. Para usuarios administrados, aplica **autenticación empresarial**. Usa la colocación de las antenas para controlar la cobertura y verifica la autenticación por separado. Consulta la [guía de seguridad de Wi-Fi Alliance](https://www.wi-fi.org/beacon/the-beacon/whats-new-in-wi-fi-security).

Planifica la ubicación de las antenas de acuerdo con los obstáculos y el área que deseas cubrir. Mide la señal en el límite de esa área y comprueba la autenticación por separado.

## Establecer niveles de potencia adecuados para redes inalámbricas

Establecer niveles de potencia adecuados para las redes inalámbricas es crucial para mantener la seguridad. Si el nivel de potencia es demasiado alto, la señal puede extenderse más allá del área de cobertura deseada, aumentando el riesgo de acceso no autorizado. Por el contrario, un nivel de potencia demasiado bajo puede provocar un rendimiento deficiente de la red y una cobertura limitada.

Es importante realizar un **estudio del sitio** y analizar los requisitos de cobertura antes de configurar los niveles de potencia. Si realiza un estudio exhaustivo, podrá determinar la configuración de potencia óptima para su red inalámbrica, equilibrando eficazmente la cobertura y la seguridad.

## Configuración del aislamiento de clientes inalámbricos y aislamiento de redes de invitados

**El aislamiento de clientes** limita la comunicación directa entre clientes del mismo punto de acceso o segmento. Reduce algunas vías de ataque entre pares. Comprueba el alcance del aislamiento y prueba qué puertas de enlace compartidas o segmentos siguen siendo accesibles.

Otro aspecto importante es el aislamiento de las redes de invitados. Las redes de invitados proporcionan acceso a Internet a los visitantes, aislándolos de la red principal. Esto impide el acceso no autorizado a recursos sensibles y protege la integridad de la red principal.

## Claves precompartidas (PSK) y métodos de autenticación EAP {#entender-las-claves-precompartidas-psks-y-eap-protocolo-de-autenticación-extensible}

Cuando se trata de proteger redes inalámbricas, es esencial entender las **claves compartidas** (PSKs) y el **EAP** (Protocolo de Autenticación Extensible). Las PSK son contraseñas compartidas entre el punto de acceso inalámbrico y los dispositivos cliente. Se utilizan para establecer una conexión segura y evitar accesos no autorizados.

Por otro lado, EAP es un marco de autenticación que proporciona un mecanismo de autenticación más robusto y escalable. Ofrece varios métodos, como EAP-TLS, EAP-TTLS y PEAP, que permiten una autenticación más fuerte y protección contra escuchas y accesos no autorizados.

## Reglas de acceso según la ubicación y portal cautivo {#exploración-de-geofencing-y-captive-portal-para-mejorar-la-seguridad-inalámbrica}

Geofencing y portal cautivo son técnicas avanzadas que pueden mejorar aún más la seguridad inalámbrica. La geovalla consiste en definir límites virtuales y restringir el acceso a la red en función de la ubicación geográfica de los dispositivos. Esto es particularmente útil en escenarios en los que la red sólo debe ser accesible dentro de un área física específica.

Un portal cautivo presenta una página de inicio de sesión, pago o aceptación de condiciones antes de ampliar el acceso. Aceptar las condiciones no identifica al usuario. Combina el portal con autenticación Wi-Fi adecuada, segmentación y límites de acceso para invitados.

## Consideraciones para el acceso al IoT y la seguridad de los dispositivos IoT

La rápida proliferación de dispositivos IoT introduce nuevos retos en términos de seguridad. Los dispositivos IoT suelen tener recursos informáticos limitados y pueden carecer de funciones de seguridad integradas. Por lo tanto, la seguridad de los dispositivos IoT y la gestión del acceso IoT son cruciales para evitar el acceso no autorizado y la posible explotación.

Algunas consideraciones clave para proteger los dispositivos IoT son:

1. **Credenciales únicas**: Asegúrese de que cada dispositivo IoT tenga un nombre de usuario y una contraseña únicos para evitar el acceso no autorizado.
2. **Actualizaciones de firmware**: Actualice periódicamente el firmware de los dispositivos IoT para parchear las vulnerabilidades de seguridad y mejorar la seguridad general.
3. **Segmentación de la red**: Segmente la red para separar los dispositivos IoT de los recursos críticos y limitar así los posibles daños en caso de infracción.
4. **Reglas de cortafuegos**: Configure reglas de cortafuegos para controlar el tráfico entrante y saliente de los dispositivos IoT, permitiendo sólo la comunicación necesaria.

Siguiendo estas consideraciones, puede reforzar la postura de seguridad de su ecosistema IoT.

______

En conclusión, la seguridad de las redes inalámbricas y la gestión del acceso a IoT son fundamentales para mantener un entorno digital sólido y protegido. Mediante la implementación de **filtrado MAC**, el establecimiento de niveles de potencia adecuados, la configuración del aislamiento de redes de clientes e invitados, la comprensión de PSK y EAP, la exploración de geovallas y portales cautivos, y la consideración de medidas de seguridad específicas de IoT, las organizaciones y los particulares pueden mitigar los riesgos asociados a la tecnología inalámbrica y los dispositivos IoT. Con las amenazas en constante evolución, es importante mantenerse actualizado con las últimas prácticas de seguridad y adherirse a las **normas gubernamentales** pertinentes, como las **directrices de la Comisión Federal de Comunicaciones (FCC)**.

Recuerde que la seguridad de las redes inalámbricas y los dispositivos IoT es un proceso continuo que requiere una evaluación periódica, actualizaciones y medidas proactivas. Al priorizar la seguridad y seguir las mejores prácticas, puede garantizar un entorno inalámbrico más seguro y fiable.

## Referencias

- [NIST SP 800-48 Rev. 1 (retirada, referencia histórica)](https://csrc.nist.gov/publications/detail/sp/800-48/rev-1/final)
- [Examen de certificación CompTIA Network+](https://www.comptia.org/certifications/network)

## Objetivos del examen sobre amenazas inalámbricas y casos de acceso

Un gemelo malicioso imita una red de confianza para atraer clientes. Un punto de acceso (AP) no autorizado se conecta al entorno administrado u opera cerca de él. Una red de invitados separa a los visitantes de los recursos internos. Un portal cautivo guía el acceso sin sustituir el cifrado ni los controles de identidad. Define alta, acceso y baja de dispositivos personales (BYOD). Limita cada dispositivo IoT a las rutas y servicios imprescindibles.

Reconoce los ataques por sus efectos. La inundación de direcciones MAC satura la tabla del conmutador y altera el reenvío. El envenenamiento o suplantación ARP falsea la correspondencia entre capas 3 y 2. Su equivalente en DNS altera la resolución de nombres. La ingeniería social induce a revelar credenciales o aprobar conexiones. Antes de atribuir una causa, contrasta datos del conmutador, DHCP, ARP, DNS, autenticación y controlador inalámbrico. La segmentación, el acceso autenticado, la administración protegida y las alertas reducen la exposición. Asigna un responsable y una prueba a cada control.

### Clasificar incidentes por impacto (objetivo 4.2)

Elige una respuesta para cada informe ficticio. Trata cada causa como hipótesis hasta corroborarla.

| Informe | Impacto y primera comprobación defensiva |
|---|---|
| El servicio deja de responder durante una ráfaga de solicitudes. | La **denegación de servicio (DoS)** reduce la disponibilidad. La variante distribuida (DDoS) implica varias fuentes. Compara tráfico entrante, carga del servidor y demanda prevista antes de atribuir el pico a un ataque. |
| Varios usuarios ven una alerta de certificado inesperada al conectarse a Wi-Fi. | Un **ataque de intermediario** amenaza la confidencialidad o integridad al observar o modificar tráfico. Detén las sesiones afectadas. Revisa certificado esperado, inventario de AP y cambios autorizados del proxy. |
| Un resolutor devuelve una dirección inesperada a varios clientes. | La **suplantación DNS** entrega una respuesta falsa. El **envenenamiento de caché** conserva datos incorrectos para consultas posteriores. Compara registros autoritativos fiables, TTL y registros del resolutor. |
| Una alerta de equipo aparece tras un mensaje de inicio de sesión engañoso. | El **phishing** presiona para revelar datos o aprobar acciones. El **software malicioso** causa daños. Conserva el mensaje y las pruebas del equipo, sigue la política de contención y busca síntomas en otros dispositivos. |
| Un visitante sigue a un empleado por una puerta controlada sin mostrar identificación. | El **acceso por seguimiento** elude el control individual. Avisa a seguridad física y conserva los registros de acceso. |

### Distinguir dos fallos de asignación de direcciones (objetivo 4.2)

Un **servidor DHCP no autorizado** ofrece concesiones sin permiso. Un cliente recibe a veces una dirección válida con puerta de enlace o resolutor inesperados. Contrasta origen y opciones de la concesión con el inventario DHCP aprobado. Conserva pruebas y comunica la discrepancia. Si el intervalo se agota, al servidor legítimo le faltan direcciones para nuevos clientes. Comprueba las concesiones disponibles antes de culpar a un servicio no autorizado.

### Identificar un supuesto erróneo de reenvío (objetivo 4.2)

Con **inundación de MAC**, un conmutador sin espacio en su tabla podría dejar de aprender destinos. Según su política, el tráfico unidifusión desconocido llega entonces a más puertos de la VLAN. El **envenenamiento ARP** deja una asociación de vecino errónea en el equipo. Compara eventos de aprendizaje con la entrada de la puerta de enlace del equipo afectado. Una asociación inesperada arriesga entregas incorrectas o desconexión. Revisa los registros de conmutaciones autorizadas antes de escalar.

## Siguientes pasos

Continúa con [Métodos de detección y prevención (en inglés)](https://simeononsecurity.com/network-plus/network-plus-course-detection-prevention-methods/) o vuelve al [curso Network+](/network-plus-start/).

## Laboratorio progresivo, punto de control 10: seguridad inalámbrica

Amplía la [topología compartida del curso](/network-plus-start/#laboratorio-progresivo-n10-009) en una copia aislada del simulador. Guarda el estado inicial como `10-before`.

Configura y verifica. Crea un diagrama, una configuración, una captura, un registro, un ticket o un informe de pruebas que cubra WPA2, WPA3, PSK, 802.1X, certificados EAP, tramas protegidas, segmentación de invitados e IoT, aislamiento y rotación de claves. Vincula cada decisión con R1, R2, SW1, SW2, AP1, SRV1 o un equipo de la topología. Registra el resultado esperado y el observado.

### Introducir un fallo y recuperar el servicio

Coloca IOT1 en la VLAN del personal o emplea una clave de prueba débil. Restablece la segmentación y elimina la credencial de prueba.

### Entrega y criterio de aprobación

Entrega `10-network-plus-course-wireless-security-iot-access.md` con el propósito, los nodos afectados, el riesgo, la reversión y las pruebas del estado inicial, el fallo, la recuperación y la limpieza.

Aprobado. El registro cubre todos los temas, respalda el diagnóstico, demuestra la recuperación del servicio y confirma la limpieza.

[Punto de control anterior](/network-plus/network-plus-course-wireless-standards-technologies/) | [Punto de control siguiente (en inglés)](https://simeononsecurity.com/network-plus/network-plus-course-cellular-technologies-wireless-communication/)

### Recorrido reproducible y registro de ejemplo

Usa AP1 y AP2 para segmentar la red con WPA2-PSK. Prueba la conexión de LAP1 a SRV1 y de IOT1 al servicio DNS necesario. Bloquea los demás destinos IoT mediante una ACL en R1. Registra un flujo permitido y uno bloqueado. Los puntos de acceso integrados en Packet Tracer no reproducen la cadena de certificados completa de EAP empresarial. Usa el registro esperado suministrado: `identity device01, server certificate valid, EAP success, VLAN 10, RADIUS Access-Accept`. Indica que procede de una transcripción de ejemplo.

### Referencia principal

- [Objetivos del examen CompTIA Network+ N10-009, versión 4.0](https://comptiacdn.azureedge.net/webcontent/docs/default-source/exam-objectives/comptia-network-n10-009-exam-objectives-%284-0%29-%281%29.pdf?sfvrsn=f31cc6c4_4)
- [Objetivos vigentes del N10-009 (PDF, 6.0)](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652)
