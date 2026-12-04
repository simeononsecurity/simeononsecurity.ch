---
title: "¿Qué pasaría si RSA se rompiera hoy?"
date: 2026-12-03
lastmod: 2026-12-03
draft: false
toc: true
description: "Descubre qué expondría una ruptura práctica de RSA, qué sesiones TLS conservarían la confidencialidad y cómo recuperar certificados, tokens y sistemas de firma."
genre: ["Criptografía", "Respuesta a incidentes"]
tags: ["RSA", "compromiso de claves criptográficas", "TLS", "secreto hacia adelante", "PKI", "firma de código", "agilidad criptográfica"]
cover: "/img/cover/what-if-rsa-were-broken-today.webp"
coverAlt: "Componente cerámico agrietado sobre una placa de circuitos oscura con pistas azules y ámbar."
coverCaption: ""
---

Si alguien demostrara un método fiable y asequible para recuperar claves privadas RSA a partir de claves públicas comunes, habría dos asuntos que exigirían atención inmediata. **Los datos grabados y protegidos mediante transporte de claves RSA podrían quedar expuestos. Los sistemas que confían en firmas RSA podrían aceptar identidades, tokens o actualizaciones falsificados.** Las sesiones TLS anteriores que usaron Diffie-Hellman efímero conservarían la confidencialidad frente a la recuperación exclusiva de claves RSA, siempre que el intercambio siguiera siendo seguro y los secretos de sesión permanecieran privados. [RFC 10015, transporte de claves TLS obsoleto](https://www.rfc-editor.org/rfc/rfc10015.html) · [RFC 9846, TLS 1.3](https://www.rfc-editor.org/rfc/rfc9846.html)

Este es un incidente hipotético. En su evaluación del 3 de diciembre de 2026, el BSI alemán no encontró una amenaza inmediata y generalizada para la criptografía desplegada normalmente, según la información disponible. La respuesta que sigue presupone un método de recuperación de claves privadas RSA verificado de forma independiente, con un coste relevante para los sistemas afectados. Para conocer cómo un ordenador cuántico podría llegar a ese punto, consulta la [guía de migración a la criptografía poscuántica](/articles/post-quantum-cryptography-rsa-migration/). [Evaluación del BSI alemán de diciembre de 2026](https://www.bsi.bund.de/DE/Service-Navi/Presse/Pressemitteilungen/Presse2026/261203_Umstieg_quantensichere_Kryptografie.html)

## ¿Qué se consideraría una ruptura de RSA?

La primera decisión es determinar **qué claves y operaciones afecta el resultado**. Una clave pública RSA contiene el módulo. Factorizar un módulo generado correctamente a un coste práctico permitiría reconstruir la capacidad de su clave privada. Esto afectaría tanto al cifrado RSA como a las firmas RSA para los tamaños de clave incluidos. Un fallo de una biblioteca al manejar un modo de cifrado tendría un alcance más limitado. La filtración de una clave privada señala los sistemas que la comparten y la confianza que delega. [RFC 8017, cifrado y firmas RSA](https://www.rfc-editor.org/rfc/rfc8017.html) · [NIST SP 800-57, Parte 1, compromiso de claves](https://csrc.nist.gov/pubs/sp/800/57/pt1/r5/final)

| Resultado comunicado | Qué comprobar antes de actuar | Primera respuesta |
|---|---|---|
| Exposición de una clave privada | Dónde se reutilizan esa clave y la confianza asociada | Sustituye la clave y retira la confianza afectada |
| Fallo de biblioteca o relleno | Qué versiones, operaciones y configuraciones están expuestas | Aplica el parche, desactiva el modo afectado y evalúa la exposición de la clave |
| Recuperación práctica de claves privadas RSA | Qué tamaños y distribuciones habituales de claves están afectados, y cuál es el coste por clave | Planifica eliminar las dependencias RSA afectadas de los productos |

Una hora por clave seguiría siendo relevante para una autoridad de certificación, un emisor de tokens o un firmante de actualizaciones. Una clave de confianza puede abarcar miles de sistemas. El mismo coste tiene otro efecto en claves generadas de forma independiente y repartidas entre servicios sin relación. Antes de tomar una demostración como medida de una exposición a gran escala, pregunta por **los recursos necesarios por clave, la tasa de fallos y las pruebas de reproducción independiente**. Cambiar el relleno o el hash no corrige una clave privada RSA recuperada. [RFC 8017](https://www.rfc-editor.org/rfc/rfc8017.html) · [Guía del NIST sobre gestión de claves](https://csrc.nist.gov/pubs/sp/800/57/pt1/r5/final)

## ¿Qué tráfico anterior quedaría legible?

### Transporte de claves RSA en versiones anteriores de TLS

En TLS antiguo con un intercambio de claves `TLS_RSA_*`, el cliente cifra el secreto premaster con la clave pública RSA del servidor. Si alguien grabó el handshake completo y el tráfico cifrado, la recuperación posterior de la clave privada RSA revelaría el material utilizado para derivar las claves de tráfico. El cifrado de datos podría haber sido AES-256. El problema está en la forma en que la sesión obtuvo la clave AES. **Sustituir hoy el certificado del servidor dejaría expuestas las grabaciones anteriores.** RFC 10015 desaprueba el transporte de claves RSA en TLS 1.2 y DTLS 1.2. [RFC 10015, transporte de claves RSA](https://www.rfc-editor.org/rfc/rfc10015.html)

### Diffie-Hellman efímero con autenticación RSA

En una conexión TLS 1.2 `ECDHE_RSA`, Diffie-Hellman efímero sobre curva elíptica establece el secreto compartido y RSA autentica el intercambio. TLS 1.3 también admite firmas RSA para la autenticación, mientras que sus handshakes completos con clave pública usan otro mecanismo de establecimiento de claves. Recuperar solo la clave de firma RSA no revelaría el secreto efímero a partir de la grabación. **Las conexiones futuras se exponen a la suplantación si los clientes siguen confiando en la autenticación comprometida.** El atacante también necesitaría un medio para hacerse pasar por un extremo ante esos clientes. [RFC 10015](https://www.rfc-editor.org/rfc/rfc10015.html) · [RFC 9846, autenticación y secreto hacia adelante](https://www.rfc-editor.org/rfc/rfc9846.html)

{{< figure src="rsa-tls-retrospective-exposure.webp" alt="Dos rutas TLS. El transporte de claves RSA expone el tráfico grabado tras recuperar la clave del servidor. Diffie-Hellman efímero protege el tráfico anterior frente a la recuperación exclusiva de RSA, mientras que las futuras sesiones autenticadas con RSA se exponen a la suplantación." caption="Compara el establecimiento de claves y la autenticación en cada conexión grabada." >}}

Esta distinción se aplica a una **ruptura que afecte solo a RSA**. Un sistema cuántico capaz de ejecutar el algoritmo de Shor a una escala suficiente también amenazaría los logaritmos discretos usados por Diffie-Hellman tradicional y las curvas elípticas. Evalúa las sesiones reanudadas y los datos tempranos por separado de los handshakes completos, porque sus propiedades de establecimiento de claves son distintas. Una sesión con establecimiento híbrido de claves ML-KEM tiene una dependencia de confidencialidad diferente, pero la cadena de certificados y las firmas del handshake siguen necesitando su propia evaluación. [NIST IR 8547](https://csrc.nist.gov/pubs/ir/8547/final) · [RFC 9846, reanudación y datos tempranos](https://www.rfc-editor.org/rfc/rfc9846.html) · [RFC 10024, grupos TLS híbridos](https://www.rfc-editor.org/rfc/rfc10024.html)

### Correo electrónico, copias de seguridad y exportaciones cifradas

Los datos almacenados presentan una separación similar. Un archivo cifrado suele guardar el texto cifrado AES junto con una copia de la clave de datos envuelta para cada destinatario. **La recuperación de la clave RSA de un destinatario pondría en riesgo todas las copias anteriores accesibles que estén envueltas con esa clave.** Comprueba el sobre o el registro de gestión de claves para identificar el algoritmo de envoltura utilizado. S/MIME y CMS admiten varios mecanismos, así que el formato del archivo por sí solo no demuestra que haya exposición. [RFC 8551, S/MIME](https://www.rfc-editor.org/rfc/rfc8551.html) · [RFC 9690, RSA-KEM en CMS](https://www.rfc-editor.org/rfc/rfc9690.html)

Si un tercero ya tiene la clave antigua envuelta y el texto cifrado, volver a envolver tu copia no impide que descifre la suya. Para los datos que controlas, usa claves de datos nuevas con un mecanismo de envoltura compatible y vuelve a cifrar los datos si las claves actuales pudieron quedar expuestas. Aplica tus requisitos de conservación a los archivos, las copias de seguridad inmutables y las pruebas de incidentes preservadas. [NIST SP 800-57, Parte 1, recuperación y compromiso de claves](https://csrc.nist.gov/pubs/sp/800/57/pt1/r5/final)

## ¿Qué identidades dejarían de ser fiables?

### Sitios web y autoridades de certificación

Empieza por la **ruta completa del certificado**. Una clave RSA final autentica un sitio concreto o un conjunto de nombres. Una clave de CA comprometida tiene un alcance mayor, porque los clientes confían en los certificados emitidos bajo la autoridad de la CA, dentro de las restricciones de nombres y políticas aplicables. Un certificado final con una clave pública de curva elíptica podría seguir dependiendo de una CA intermedia RSA o de un ancla de confianza. Comprueba todas las claves de emisor y la firma del handshake que acepta el cliente. [RFC 5280, validación de rutas de certificación](https://www.rfc-editor.org/rfc/rfc5280.html) · [RFC 9846, autenticación de certificados](https://www.rfc-editor.org/rfc/rfc9846.html)

Una clave final comprometida suele requerir una nueva clave, revocación y reemisión. **Una ruptura general del algoritmo también exigiría cambios coordinados en lo que aceptan los clientes y los almacenes de confianza.** Un certificado nuevo que use RSA afectado volvería a crear la dependencia. Si la CA comprometida sigue siendo de confianza, cambiar solo el certificado legítimo del sitio no impide que los clientes acepten otro certificado válido emitido por esa CA. Coordina las acciones sobre la CA y los almacenes de confianza, prueba la ruta de sustitución en la flota real de clientes y ten en cuenta los sistemas que fijan claves. [Requisitos de referencia TLS del CA/Browser Forum](https://cabforum.org/working-groups/server/baseline-requirements/requirements/) · [RFC 5280](https://www.rfc-editor.org/rfc/rfc5280.html)

{{< figure src="rsa-certificate-trust-path.webp" alt="Un cliente confía en una raíz RSA y una intermedia RSA. La intermedia firma un certificado final ECDSA, por lo que la conexión sigue dependiendo de RSA en el nivel del emisor." caption="El algoritmo de la clave pública final es una dependencia. Comprueba también las claves de los emisores y el ancla de confianza." >}}

### Tokens de API y acceso administrativo

Una API que acepta `RS256` confía en firmas RSA sobre las declaraciones del token. Si se recupera la clave privada del emisor, un token falsificado podría superar la verificación de firma en los servicios que aún confían en la clave pública correspondiente. **Una vida útil breve limita la validez de un token robado.** Una clave recuperada aún permite firmar tokens nuevos mientras los servicios la acepten. Identifica todos los servicios que aceptan al emisor, deja de aceptar la clave de firma y el algoritmo afectados cuando corresponda, y comprueba las claves almacenadas en caché por las puertas de enlace de API y las aplicaciones. [RFC 7518, algoritmos JOSE](https://www.rfc-editor.org/rfc/rfc7518.html) · [RFC 8725, buenas prácticas para JWT](https://www.rfc-editor.org/rfc/rfc8725.html)

SSH también separa la autenticación de host y usuario del intercambio de claves de transporte. `rsa-sha2-256` y `rsa-sha2-512` usan claves RSA con funciones hash más sólidas que el antiguo esquema de firma `ssh-rsa`. La recuperación de una clave RSA también afectaría a esas firmas. Antes de declarar limpio un entorno, comprueba las claves de host de servidores de confianza, las claves de usuario y las autoridades de certificación SSH. Ofrece a los clientes una forma verificada de conocer las claves de host sustitutas. [RFC 8332, firmas RSA en SSH](https://www.rfc-editor.org/rfc/rfc8332.html) · [RFC 9142, intercambio de claves SSH](https://www.rfc-editor.org/rfc/rfc9142.html)

### Software, firmware y firmas de larga duración

Las actualizaciones de software dependen de las claves que reconocen los clientes. Si un dispositivo confía en una clave raíz de firma RSA afectada, cambiar el firmante en el servidor de compilación modifica la siguiente versión, pero no la política de verificación del dispositivo. Antes de depender de la sustitución, planifica **cómo recibirán los verificadores instalados un ancla de confianza nueva y rechazarán las firmas antiguas**. Si todas las claves autorizadas para la transición de confianza están comprometidas, la recuperación podría requerir un canal independiente de distribución o aprovisionamiento. [Especificación de The Update Framework, claves raíz y recuperación](https://theupdateframework.github.io/specification/latest/)

Para una versión antigua, conserva artefactos conocidos y fiables, hashes, metadatos firmados y registros independientes. Una marca de tiempo ayuda solo si su propia cadena de confianza y las pruebas de la hora siguen siendo fiables. Comprueba el origen de la marca y la política de validación de firmas históricas. [RFC 3161, protocolo de marcas de tiempo](https://www.rfc-editor.org/rfc/rfc3161.html) · [Guía del NIST sobre gestión de claves](https://csrc.nist.gov/pubs/sp/800/57/pt1/r5/final)

{{< youtube id="TRp1TyHHvoI" title="Did AI Just Crack Encryption?" enable="true" >}}

## ¿Qué deberían hacer primero los equipos de respuesta?

### 1. Confirma el alcance y conserva las pruebas

Trata el primer informe como una pista de incidente. Determina la operación afectada, el intervalo de tamaños de clave, los recursos requeridos, la demostración y una evaluación independiente. Separa lo que la organización ha confirmado de las preguntas pendientes. Conserva **los metadatos del handshake, las cadenas de certificados, los identificadores de las claves de firma, las versiones de los almacenes de confianza, los artefactos verificados y los registros pertinentes**. Limita el acceso a las pruebas según tu política de gestión de incidentes. Las pruebas históricas sirven para evaluar la pérdida de confidencialidad. Las configuraciones actuales permiten valorar el riesgo de suplantación. [NIST SP 800-61 Rev. 3, respuesta a incidentes](https://csrc.nist.gov/pubs/sp/800/61/r3/final)

### 2. Ordena el trabajo según la exposición de confianza y confidencialidad

| Dependencia | Pruebas que se deben reunir | Primera acción de contención |
|---|---|---|
| CA RSA o autoridad de firma | Ruta de confianza, verificadores y claves delegadas | Coordina la revocación o retirada de confianza y establece un sustituto verificado |
| Firmante de tokens RSA | ID de claves del emisor y los verificadores, algoritmos aceptados, distribución de claves | Deja de aceptar el firmante afectado y restablece una ruta de firma verificada |
| Transporte antiguo de claves RSA en TLS | Sesiones negociadas por cada conexión de red e ID históricos de claves afectados | Elimina el transporte de claves RSA y evalúa la exposición del tráfico conservado |
| Clave de datos envuelta con RSA | Copias de texto cifrado, claves de destinatarios y conservación | Protege las copias accesibles y rota el material de cifrado expuesto |
| Firma de firmware o paquetes | Anclas de confianza de dispositivos, política de actualización y mecanismo de recuperación | Verifica una transición segura de confianza antes de reanudar la ruta de actualización afectada |

Las prioridades dependen de **qué confianza alcanza más sistemas y qué pérdida de confidencialidad es más difícil de revertir**. Un proveedor de identidades con intercambio TLS híbrido también debe evaluar sus claves de firma de tokens. Da prioridad a una puerta de enlace antigua si los datos que transportó seguirán siendo sensibles durante años. Registra quién es responsable y qué pruebas se necesitan para cerrar cada acción. [NIST SP 800-57, Parte 1](https://csrc.nist.gov/pubs/sp/800/57/pt1/r5/final) · [Guía del NIST sobre agilidad criptográfica](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.39-upd1.pdf)

### 3. Sustituye la confianza y prueba el resultado en rutas reales

Elige sustitutos según el fallo confirmado. Si un resultado clásico afecta a RSA y el análisis independiente respalda los algoritmos de curva elíptica, una opción existente basada en esas curvas podría contener temporalmente el riesgo en una aplicación con pares compatibles. Si la amenaza también alcanza los logaritmos discretos, planifica el establecimiento de claves poscuánticas y la autenticación para cada protocolo. **ML-KEM y ML-DSA cumplen funciones distintas.** Antes de imponer una sustitución, confirma los grupos compatibles, la cadena de certificados, el módulo y servicio criptográficos aprobados cuando corresponda y la ruta de recuperación. [NIST IR 8547](https://csrc.nist.gov/pubs/ir/8547/final) · [RFC 10024](https://www.rfc-editor.org/rfc/rfc10024.html)

Prueba tanto el éxito como el fallo. Comprueba que el sustituto funciona con los clientes previstos, que se rechazan las claves antiguas, que la rotación llega a los verificadores en caché y que los clientes incompatibles reciben un fallo controlado. Prueba por separado la conexión del navegador al edge y del edge al origen. Después del cambio, registra la política configurada y el algoritmo que negoció o aceptó cada cliente o servicio probado. [Guía del NIST sobre agilidad criptográfica](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.39-upd1.pdf)

## Un escenario de incidente paso a paso

Una empresa descubre tres dependencias RSA en su servicio de prestaciones. El sitio para clientes tiene un certificado RSA de TLS 1.3 y las sesiones completas analizadas usaban ECDHE efímero. Una puerta de enlace antigua aceptaba transporte RSA estático para una fuente de datos de un socio. Las puertas de enlace API de la misma empresa aceptan tokens de un emisor RSA. Supón que se confirmó la recuperación práctica de claves RSA únicamente y que no se filtraron secretos de sesión.

1. **El equipo de identidad** sustituye al firmante de tokens y elimina la clave antigua de cada verificador. En un entorno controlado prueba el rechazo con un token interno de prueba firmado con la clave retirada.
2. **El equipo web** sustituye la confianza del certificado afectado y comprueba las cadenas resultantes y los algoritmos del handshake en clientes compatibles. Las sesiones ECDHE grabadas quedan fuera de la evaluación de descifrado histórico mediante recuperación exclusiva de RSA.
3. **El equipo de datos** identifica los periodos y las claves de la fuente de datos antigua del socio. Desactiva el intercambio antiguo y evalúa qué transferencias grabadas anteriormente expondrían información sensible.

Las tres dependencias usan RSA, pero las pruebas para cerrarlas son distintas. Un equipo verifica **el rechazo de la clave del emisor**, otro verifica **la ruta de autenticación activa** y el tercero registra **la exposición histórica**. Mantén esas conclusiones separadas en el registro del incidente. [RFC 10015](https://www.rfc-editor.org/rfc/rfc10015.html) · [RFC 9846](https://www.rfc-editor.org/rfc/rfc9846.html) · [RFC 8725](https://www.rfc-editor.org/rfc/rfc8725.html)

## Qué significa para ti

Si usas un servicio afectado, sigue su aviso verificado y aplica actualizaciones del navegador, el sistema operativo y las aplicaciones desde canales de distribución de confianza. Si el servicio confirma que se expusieron credenciales, cámbialas mediante su proceso de recuperación verificado. Si recibes mensajes contradictorios sobre una actualización urgente de seguridad, contacta con el proveedor o el servicio por una vía conocida antes de actuar.

Si gestionas un servicio, elige una transacción crítica y anota **todas las claves que establecen confidencialidad, autentican la conexión, firman la identidad o verifican una actualización de software**. Registra quién controla cada verificador y cómo obtiene una sustitución. Prueba el cambio mientras dispongas de una ruta de actualización fiable. La preparación más útil son las pruebas de que tu sistema aceptará la nueva confianza y rechazará la anterior. [NIST SP 800-61 Rev. 3](https://csrc.nist.gov/pubs/sp/800/61/r3/final) · [Guía del NIST sobre agilidad criptográfica](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.39-upd1.pdf)

## Referencias

- [RFC 8017, especificaciones de criptografía RSA](https://www.rfc-editor.org/rfc/rfc8017.html)
- [RFC 10015, retirada de los intercambios de claves obsoletos de TLS 1.2 y DTLS 1.2](https://www.rfc-editor.org/rfc/rfc10015.html)
- [RFC 9846, TLS 1.3](https://www.rfc-editor.org/rfc/rfc9846.html)
- [RFC 5280, perfil de Internet para certificados X.509 y CRL](https://www.rfc-editor.org/rfc/rfc5280.html)
- [NIST SP 800-57, Parte 1, Rev. 5, gestión de claves](https://csrc.nist.gov/pubs/sp/800/57/pt1/r5/final)
- [NIST SP 800-61 Rev. 3, recomendaciones de respuesta a incidentes](https://csrc.nist.gov/pubs/sp/800/61/r3/final)
- [NIST IR 8547, guía de transición poscuántica](https://csrc.nist.gov/pubs/ir/8547/final)
- [NIST CSWP 39-upd1, consideraciones sobre agilidad criptográfica](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.39-upd1.pdf)
- [Did AI Just Crack Encryption? | Low Level](https://www.youtube.com/watch?v=TRp1TyHHvoI)
