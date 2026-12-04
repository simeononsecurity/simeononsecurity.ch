---
title: "Criptografía poscuántica y RSA: qué migrar y qué sigue bloqueando el despliegue"
date: 2026-12-03
lastmod: 2026-12-03
toc: true
draft: false
description: "Compara los riesgos cuánticos de RSA y AES, revisa las estimaciones de ataques a RSA-2048 y planifica una migración poscuántica con TLS, el soporte de proveedores y FIPS 140-3 en cuenta."
genre: ["Criptografía", "Ciberseguridad"]
tags: ["criptografía poscuántica", "RSA", "ML-KEM", "ML-DSA", "TLS 1.3", "FIPS 140-3", "migración criptográfica"]
cover: "/img/cover/post-quantum-cryptography-rsa-migration.webp"
coverAlt: "Ilustración editorial de un anillo y una retícula de puntos conectados junto a un paquete semiconductor"
coverCaption: ""
---

La **criptografía poscuántica (PQC)** sustituye los algoritmos de clave pública cuya matemática fundamental podría derrotar un ordenador cuántico con capacidad suficiente. La mejora de seguridad proviene de cambiar el problema difícil. RSA depende de la dificultad de factorizar un entero grande. **ML-KEM**, el estándar del NIST para establecer claves poscuánticas, depende de un problema de retículas para el que no se conoce un ataque práctico con sus parámetros estandarizados. El cifrado simétrico moderno, como AES, cumple otra función y sigue formando parte del diseño. [Resumen del NIST sobre criptografía poscuántica](https://www.nist.gov/cybersecurity/what-post-quantum-cryptography) · [Hoja de ruta de transición del NIST](https://csrc.nist.gov/pubs/ir/8547/final)

**RSA-2048 es vulnerable en teoría. A 3 de diciembre de 2026 no existe una ruptura verificada públicamente de un módulo RSA-2048 generado correctamente.** El algoritmo cuántico existe. Las demostraciones públicas de hardware siguen lejos del cálculo con corrección de errores que exigiría un ataque completo. La investigación asistida por IA ha reducido algunas estimaciones del trabajo necesario. Conviene prestar atención a estos avances incluso antes de que exista el hardware adecuado. [Hoja de ruta de transición del NIST](https://csrc.nist.gov/pubs/ir/8547/final) · [Evaluación del BSI de diciembre de 2026](https://www.bsi.bund.de/DE/Service-Navi/Presse/Pressemitteilungen/Presse2026/261203_Umstieg_quantensichere_Kryptografie.html) · [Investigación de circuitos RSA-2048 asistida por IA](https://arxiv.org/abs/2611.31158)

Empieza con las **conexiones que transportan información que alguien querría robar ahora y descifrar después**. Actualiza el establecimiento de claves en cada tramo de red pertinente y migra la autenticación y las firmas por vías independientes. Algunas implementaciones ya disponen de estándares y soporte de software. El problema aparece cuando una aplicación oculta el ajuste, un par no logra negociar el grupo o el **módulo FIPS 140-3** requerido carece de un servicio aprobado para la operación.

## Puntos clave

- **RSA y las curvas elípticas comparten una debilidad cuántica.** Las claves RSA más grandes aumentan el margen de seguridad clásica, pero mantienen el problema de la factorización. El algoritmo de Shor también se aplica a los problemas de logaritmo discreto que sustentan los esquemas habituales de Diffie-Hellman y curvas elípticas.
- **Una futura ruptura de RSA-2048 también requeriría tiempo.** Las estimaciones publicadas para algunas máquinas hipotéticas van de horas a días, con grandes diferencias en la arquitectura y los recursos supuestos. AES afronta otra amenaza cuántica: una aceleración genérica de la búsqueda de claves.
- **Una conexión segura realiza varias funciones criptográficas.** Una conexión TLS podría usar el establecimiento híbrido de claves ML-KEM, un certificado RSA o ECDSA y AES-GCM para los datos en tránsito. Cada elección responde a una pregunta de seguridad distinta.
- **FIPS 203 y FIPS 140-3 responden a preguntas diferentes.** El primero define ML-KEM. El segundo cubre los requisitos de validación de un módulo criptográfico concreto. Confirma la operación aprobada en la versión, plataforma y modo exactos que evalúas.
- **Usa pruebas de negociación.** Que una nota de versión indique que un navegador, balanceador de carga, VPN, aplicación o servidor admite PQC dice poco sobre una sesión hasta que compruebes ambos extremos y el algoritmo seleccionado.
- **Protege ahora las relaciones de confianza duraderas.** Los registros confidenciales son una prioridad a corto plazo porque las capturas se conservan. Planifica pronto también el firmware, las raíces de certificados y la firma de artefactos, porque cambiar las claves de verificación lleva tiempo.

## ¿Qué hace que la criptografía poscuántica sea más fuerte que RSA?

### Cambia el problema difícil

RSA usa un módulo formado al multiplicar números primos grandes. Los ordenadores clásicos no disponen de un método general práctico para factorizar un módulo RSA generado correctamente y con un tamaño recomendado. Un **ordenador cuántico relevante para el criptoanálisis**, a veces abreviado CRQC, tendría suficientes recursos cuánticos fiables para ejecutar el algoritmo de Shor con parámetros criptográficos reales. El algoritmo de Shor resuelve la factorización de enteros y los logaritmos discretos en tiempo polinómico dentro del modelo cuántico pertinente. [NIST IR 8547, algoritmos vulnerables a la computación cuántica](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf)

Pasar de RSA-2048 a **RSA-3072** mejora el margen clásico. La guía del NIST para gestionar claves asocia esos tamaños de módulo con unos 112 y 128 bits de fortaleza de seguridad clásica, respectivamente. Ningún cambio sustituye el supuesto de dificultad de la factorización. **ECDH, ECDSA y EdDSA** usan curvas elípticas con claves públicas mucho más pequeñas, pero el algoritmo de Shor también se aplica a su problema subyacente de logaritmo discreto. [Guía del NIST para gestionar claves](https://csrc.nist.gov/pubs/sp/800/57/pt1/r5/final) · [NIST IR 8547](https://csrc.nist.gov/pubs/ir/8547/final)

**ML-KEM** cambia el problema subyacente por Module Learning With Errors. Una forma útil de entender el nombre es imaginar una colección extensa de ecuaciones estructuradas con pequeños errores añadidos. Recuperar la información oculta a partir de los datos públicos requiere resolver un problema diferente de factorizar RSA o calcular un logaritmo discreto sobre una curva elíptica. **ML-DSA** también se basa en retículas estructuradas, pero cumple otra función criptográfica. **SLH-DSA** construye firmas con funciones hash y ofrece una alternativa de firma aprobada de otra familia matemática. [FIPS 203](https://csrc.nist.gov/pubs/fips/203/final) · [FIPS 204](https://csrc.nist.gov/pubs/fips/204/final) · [FIPS 205](https://csrc.nist.gov/pubs/fips/205/final)

### Qué han demostrado los procesadores cuánticos actuales

Un **qubit físico** es un componente de hardware sujeto al ruido. Un **qubit lógico** codifica información cuántica mediante varios qubits físicos para que la máquina detecte y corrija errores durante el cálculo. La medida relevante es cuántas operaciones lógicas fiables sostiene la máquina en un cálculo grande. El recuento bruto de qubits no incluye las tasas de error, las operaciones admitidas ni el tiempo necesario para terminar un circuito. [Investigación del NIST sobre computación tolerante a fallos con átomos neutros](https://www.nist.gov/publications/fault-tolerant-neutral-atom-architecture-universal-quantum-computation)

En diciembre de 2026, investigadores de Quantinuum informaron de **decodificación de errores en tiempo real y operaciones lógicas universales** en Helios con un código que representa ocho qubits lógicos en 30 qubits físicos. El experimento demuestra una forma de corregir errores durante operaciones útiles en un pequeño bloque codificado. Una ejecución completa de Shor necesitaría un sistema mucho mayor que sostuviera las operaciones lógicas y la corrección de errores requeridas durante todo el cálculo. Los experimentos con enteros pequeños o circuitos cuyas respuestas ya se conocen no demuestran esa capacidad. [Informe de hardware de Quantinuum](https://www.quantinuum.com/blog/quantinuum-demonstrates-real-time-decoding-with-universal-logic) · [Artículo experimental](https://arxiv.org/abs/2612.02257)

### ¿Cuánto tardaría un ataque cuántico contra RSA-2048?

**El tiempo polinómico describe cómo escala el trabajo con el tamaño de entrada.** Para un tamaño de clave concreto, la máquina sigue ejecutando un circuito grande. La duración depende de la rapidez con que corrige errores, ejecuta operaciones lógicas y responde a las mediciones. Más hardware permite ejecutar parte del trabajo en paralelo. Diferentes diseños producen distintas estimaciones para el mismo tamaño de clave. [Artículo de Shor sobre factorización](https://arxiv.org/abs/quant-ph/9508027) · [Estimación de recursos de Google para RSA-2048](https://research.google/pubs/how-to-factor-2048-bit-rsa-integers-with-less-than-a-million-noisy-qubits/)

| Estimación publicada para un módulo RSA-2048 | Qubits físicos modelados | Tiempo de ejecución proyectado |
|---|---:|---:|
| Craig Gidney, Google Quantum AI, 2025 | Menos de un millón de qubits ruidosos | Menos de una semana |
| Pappalardo y colegas, 2026, diseño compacto de cat qubits | Unos 23.000 cat qubits | 3,14 días |
| Pappalardo y colegas, 2026, diseño más rápido de cat qubits | Unos 611.000 cat qubits | 1,25 horas |

Estas son **estimaciones de recursos para máquinas propuestas**. Ambos estudios suponen un ciclo de corrección de errores de 1 microsegundo y un tiempo de reacción del control de 10 microsegundos. Gidney usa un código de superficie y una tasa de error de puerta del 0,1 %. Las configuraciones citadas de cat qubits suponen una probabilidad de inversión de fase a nivel de circuito del 0,05 % y ninguna inversión de bits. Los recuentos brutos de qubits entre diseños no miden capacidades equivalentes. Las estimaciones indican cuánto podría durar una ejecución cuando exista hardware adecuado. No indican cuándo estará disponible. [Estimación de recursos de Google](https://research.google/pubs/how-to-factor-2048-bit-rsa-integers-with-less-than-a-million-noisy-qubits/) · [Estimaciones de recursos de cat qubits](https://arxiv.org/abs/2610.37839v2)

**Una ejecución exitosa apunta a un módulo.** Recuperar la clave privada de un certificado RSA reutilizado afectaría a todos los sistemas que dependen de la misma clave. Otras claves generadas de manera independiente exigirían ataques separados. Las sesiones TLS anteriores con secreto hacia adelante tienen sus propios intercambios efímeros. Ten presente esta diferencia al inventariar claves de certificados compartidas y transporte de claves RSA antiguo. [NIST SP 800-56B Rev. 2](https://csrc.nist.gov/pubs/sp/800/56/b/r2/final) · [TLS 1.3, RFC 9846](https://www.rfc-editor.org/rfc/rfc9846.html)

### Por qué AES sigue en la pila

**AES** protege grandes volúmenes de datos mediante una clave secreta que comparten ambas partes. Shor aprovecha la factorización y los logaritmos discretos, la matemática de los esquemas tradicionales de clave pública. Para AES, la amenaza cuántica genérica es el **algoritmo de Grover**, que reduce las pruebas en una búsqueda idealizada de claves de aproximadamente `2^k` a `2^(k/2)` para una clave de `k` bits. Es una aceleración cuadrática. El coste de búsqueda sigue creciendo exponencialmente con la longitud de la clave. [Estándar AES del NIST](https://csrc.nist.gov/pubs/fips/197/final) · [Preguntas frecuentes del NIST sobre Grover](https://csrc.nist.gov/projects/post-quantum-cryptography/faqs)

| Cifrado simétrico | Búsqueda exhaustiva clásica, orden de intentos | Búsqueda idealizada de Grover, orden de consultas |
|---|---:|---:|
| AES-128 | `2^128` | `2^64` |
| AES-192 | `2^192` | `2^96` |
| AES-256 | `2^256` | `2^128` |

La columna derecha cuenta **consultas cuánticas idealizadas**, bajo el supuesto de una clave elegida aleatoriamente y suficiente texto plano y cifrado conocido para identificarla. Para estimar el tiempo transcurrido, ten en cuenta un circuito AES reversible y muchas iteraciones secuenciales con corrección de errores. El NIST también señala que paralelizar búsquedas grandes reduce la ventaja de Grover frente a una búsqueda clásica paralela. AES-256 ofrece un mayor margen de búsqueda de claves cuando tu perfil lo admite o lo requiere. [Preguntas frecuentes del NIST sobre la búsqueda cuántica práctica](https://csrc.nist.gov/projects/post-quantum-cryptography/faqs) · [FIPS 197](https://csrc.nist.gov/pubs/fips/197/final)

**Ejemplo:** un archivo cifrado con AES-256 sigue dependiendo de cómo protege el servicio la clave AES. Si el archivo incluye una clave envuelta con RSA, una futura ruptura de RSA podría exponerla y permitir el descifrado AES habitual. Conserva el cifrado de datos y prioriza el **intercambio o envoltura de claves** vulnerable en cada ruta. [NIST SP 800-56B Rev. 2, transporte de claves RSA](https://csrc.nist.gov/pubs/sp/800/56/b/r2/final)

| Función criptográfica | Ejemplo actual | Migración poscuántica |
|---|---|---|
| **Establecer claves de sesión** | ECDHE, DH clásico o transporte de claves RSA en sistemas antiguos | Usa un protocolo revisado que admita ML-KEM o el establecimiento híbrido de claves |
| **Probar identidad u origen** | Firmas RSA-PSS, ECDSA o EdDSA | Planifica firmas y verificaciones compatibles con ML-DSA o SLH-DSA |
| **Cifrar tráfico o archivos** | AES con un modo adecuado, como AES-GCM para TLS | Mantén el cifrado simétrico adecuado y protege cómo se establecen y almacenan sus claves |

*Primero, el modelo de amenazas. Antes de elegir un reemplazo, identifica la operación de clave pública que protege los datos o la decisión de confianza.*

{{< figure src="public-key-and-symmetric-roles.webp" alt="Diagrama que muestra el establecimiento de claves y la verificación de identidad como operaciones separadas antes de que AES proteja los datos de la aplicación" >}}

## ¿Por qué migrar antes de que esté listo un ordenador cuántico?

### Recopilar ahora, descifrar después

Un tercero que graba hoy intercambios cifrados obtiene **una copia del texto cifrado y de los datos públicos del handshake**. Si las partes usaron únicamente el establecimiento tradicional de claves de clave pública, un futuro ataque cuántico al handshake registrado pondría en riesgo el tráfico subyacente. Incluso ECDHE efímero, que ofrece secreto hacia adelante frente a la posterior vulneración de una clave de firma de larga duración, sigue dependiendo de la seguridad del intercambio efímero registrado en la red. Un **handshake híbrido poscuántico** compatible aborda esta exposición concreta en el tramo donde ambos pares lo negocian. [Hoja de ruta de transición del NIST](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf) · [RFC 9954](https://www.rfc-editor.org/rfc/rfc9954.html)

**Ejemplo ilustrativo:** una organización de investigación transfiere resultados de exámenes y registros de respaldo en 2026. Los datos siguen siendo confidenciales durante **15 años**, hasta 2041. Si la contratación, el reemplazo, las actualizaciones y las pruebas de despliegue tardan **cuatro años**, el despliegue termina en 2030.

Compara **la vida de confidencialidad de los datos más el plazo de migración** con el tiempo incierto hasta que haya un ataque práctico. Tanto las adquisiciones largas como los datos de larga duración aumentan el valor de empezar antes. [NIST IR 8547, calendario de migración](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf)

| Dato o activo | Primera pregunta |
|---|---|
| **Registros de pacientes o investigación** | ¿Durante cuánto tiempo revelaría información confidencial una transferencia grabada? |
| **Copias de seguridad y exportaciones** | ¿Qué mecanismo de clave pública protege las claves AES de los datos almacenados y quién conserva las copias anteriores? |
| **Confianza de firmware y arranque** | ¿Cuánto tiempo aceptarán los dispositivos desplegados la raíz de firma actual y cómo recibirán una nueva? |
| **Contenido público de corta duración** | ¿Qué sesión transporta credenciales o tráfico administrativo autenticado junto con el material público? |

### Las firmas tienen otro plazo

Una **clave de firma** protege la integridad y el origen. Si un atacante puede recuperar o imitar la operación de firma privada a partir de la clave pública, un verificador vulnerable podría aceptar una imagen de firmware o un certificado falsos. Los dispositivos que seguirán desplegados durante una década necesitan un método práctico para instalar nuevos algoritmos de verificación y anclas de confianza. La firma de firmware actual requiere atención aunque el firmware no contenga datos privados. [Hoja de ruta de transición del NIST](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf) · [Centro de recursos de la NSA sobre criptografía poscuántica](https://www.nsa.gov/Cybersecurity/Post-Quantum-Cryptography-Resource-Hub/)

**Ejemplo práctico:** una flota verifica el firmware con una clave fija en la primera etapa del cargador de arranque. Instalar un nuevo firmante en el servidor de compilación cambia la siguiente firma, pero la flota todavía necesita un verificador y un ancla de confianza compatibles. Diseña y prueba **la actualización del verificador antes de desactivar el firmante antiguo**. Guarda paquetes de recuperación firmados y comprueba el comportamiento de reversión, incluso si un dispositivo se salta varios ciclos de actualización.

{{< youtube id="TRp1TyHHvoI" title="¿La IA acaba de romper el cifrado?" enable="true" >}}

## Los estándares del NIST y qué reemplaza cada uno

**FIPS 203** especifica ML-KEM, un **mecanismo de encapsulación de claves** basado en retículas de módulos. Una parte usa la clave pública de encapsulación de su par para crear un texto cifrado y un secreto compartido. El par recupera el mismo secreto con su clave privada de desencapsulación. Después, un protocolo autenticado deriva claves de tráfico del material compartido y usa cifrado simétrico para los datos de la aplicación. [FIPS 203](https://csrc.nist.gov/pubs/fips/203/final) · [NIST SP 800-227, recomendaciones para KEM](https://csrc.nist.gov/pubs/sp/800/227/final)

| Conjunto de parámetros ML-KEM | Clave de encapsulación | Texto cifrado |
|---|---:|---:|
| **ML-KEM-512** | 800 bytes | 768 bytes |
| **ML-KEM-768** | 1.184 bytes | 1.088 bytes |
| **ML-KEM-1024** | 1.568 bytes | 1.568 bytes |

*Los tres conjuntos generan un secreto compartido de 32 bytes. El NIST recomienda ML-KEM-768 como opción general predeterminada en IR 8547. Sigue el perfil indicado si un contrato o política aplicable exige otro conjunto.* [FIPS 203, tabla 3](https://nvlpubs.nist.gov/nistpubs/FIPS/NIST.FIPS.203.pdf) · [NIST IR 8547](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf)

**FIPS 204** especifica ML-DSA para firmas. Un firmante usa una clave privada y publica una firma. Un verificador usa la clave pública para comprobar los bytes firmados. **FIPS 205** especifica SLH-DSA, que ofrece diversidad basada en hash con firmas más grandes. Elige según la política, el tamaño de la firma, el rendimiento de firma y verificación, el modelo de confianza y la disponibilidad de implementaciones. [FIPS 204](https://csrc.nist.gov/pubs/fips/204/final) · [FIPS 205](https://csrc.nist.gov/pubs/fips/205/final)

| Conjunto de parámetros ML-DSA | Clave pública | Firma |
|---|---:|---:|
| **ML-DSA-44** | 1.312 bytes | 2.420 bytes |
| **ML-DSA-65** | 1.952 bytes | 3.309 bytes |
| **ML-DSA-87** | 2.592 bytes | 4.627 bytes |

*Estos tamaños corresponden a claves y firmas sin procesar. Los certificados y las codificaciones de protocolo añaden más bytes.* [FIPS 204, tabla 2](https://nvlpubs.nist.gov/nistpubs/FIPS/NIST.FIPS.204.pdf) · [RFC 9881, identificadores de certificado ML-DSA](https://www.rfc-editor.org/rfc/rfc9881.html) · [RFC 9909, identificadores de certificado SLH-DSA](https://www.rfc-editor.org/rfc/rfc9909.html)

La **diversidad de algoritmos** importa porque un nuevo resultado sobre retículas estructuradas podría afectar a varios integrantes de una familia de algoritmos desplegada. El NIST seleccionó **HQC**, un KEM basado en códigos, para estandarizarlo como futura alternativa a ML-KEM. El anuncio de una selección es un paso hacia un estándar. Para compras de producción, usa los estándares publicados y las opciones validadas que permita tu política. [Selección de HQC por el NIST](https://www.nist.gov/news-events/news/2025/03/nist-selects-hqc-fifth-algorithm-post-quantum-encryption) · [NIST IR 8547](https://csrc.nist.gov/pubs/ir/8547/final)

## TLS híbrido, SSH, VPN y soporte de certificados

### Qué protege TLS híbrido

**RFC 10024** define tres grupos híbridos de acuerdo de claves para TLS 1.3. El grupo de uso común `X25519MLKEM768` combina Diffie-Hellman efímero X25519 con ML-KEM-768. TLS incorpora ambos secretos mediante la construcción descrita en RFC 9954. La protección prevista resiste la falla de un componente si el otro sigue siendo seguro y el protocolo y la implementación cumplen sus supuestos. También hay que probar la política de fallback híbrido. Una conexión que selecciona solo X25519 carece de la contribución de ML-KEM. [RFC 10024](https://www.rfc-editor.org/rfc/rfc10024.html) · [RFC 9954](https://www.rfc-editor.org/rfc/rfc9954.html) · [RFC 9794, terminología híbrida](https://www.rfc-editor.org/rfc/rfc9794.html)

**El establecimiento de claves y la autenticación se negocian por separado.** Un servicio con un certificado basado en RSA sigue obteniendo el beneficio del establecimiento híbrido de claves frente a la captura pasiva de una sesión. Una firma de handshake o una cadena de certificados clásica sigue siendo relevante al evaluar a un atacante futuro que interactúe con la conexión o suplante un servidor. Registra el grupo negociado, la firma del handshake y la cadena de certificados en campos separados. [TLS 1.3, RFC 9846](https://www.rfc-editor.org/rfc/rfc9846.html)

{{< figure src="tls-hybrid-key-share-bytes.webp" alt="Gráfico que compara participaciones X25519 de 32 bytes con participaciones X25519MLKEM768 de 1.216 bytes para el cliente y 1.120 bytes para el servidor" >}}

| Grupo de intercambio de claves TLS | Participación del cliente | Participación del servidor |
|---|---:|---:|
| **X25519** | 32 bytes | 32 bytes |
| **X25519MLKEM768** | 1.216 bytes | 1.120 bytes |
| **SecP256r1MLKEM768** | 1.249 bytes | 1.153 bytes |
| **SecP384r1MLKEM1024** | 1.665 bytes | 1.665 bytes |

*La comparación usa las longitudes sin procesar de la carga útil de las participaciones de claves.* Frente a una participación X25519 sola, el híbrido X25519 añade **1.184 bytes en el cliente** y **1.088 bytes en el servidor**. Las extensiones, las participaciones adicionales ofrecidas, las cadenas de certificados y las cabeceras de transporte añaden otros costes. [Codificación de participaciones TLS 1.3](https://www.rfc-editor.org/rfc/rfc9846.html) · [RFC 10024, tamaños de participaciones híbridas](https://www.rfc-editor.org/rfc/rfc10024.html)

### Dónde falla el despliegue

**El tamaño de la conexión y la latencia** requieren mediciones separadas. Un ClientHello mayor a veces ocupa varios segmentos TCP. Con QUIC, el tamaño del saludo interactúa con el tamaño del datagrama UDP y el límite de amplificación del servidor antes de validar la dirección. Algunos proxies o dispositivos de inspección antiguos podrían gestionar mal mensajes más grandes o grupos desconocidos. Mide **la tasa de éxito, el grupo negociado, la latencia del handshake, los reintentos y la CPU** en enlaces habituales y limitados. Una participación mayor no indica por sí sola el coste de ida y vuelta ni el rendimiento sostenido. [Transporte QUIC, RFC 9000](https://www.rfc-editor.org/rfc/rfc9000.html) · [TLS para QUIC, RFC 9001](https://www.rfc-editor.org/rfc/rfc9001.html)

Prueba por separado las **sesiones completas y reanudadas**, e incluye 0-RTT si tu servicio acepta datos tempranos. Los datos tempranos usan claves derivadas de la clave precompartida antes de que el servidor aporte una nueva participación. Un handshake completo con grupo híbrido muestra qué intercambio protegió el handshake completo. Revisa por separado el modo de reanudación al asignar cobertura. [TLS 1.3, handshake completo, reanudación y 0-RTT](https://www.rfc-editor.org/rfc/rfc9846.html)

**OpenSSL 3.5** incorporó ML-KEM, ML-DSA y SLH-DSA y cambió el comportamiento predeterminado de TLS para preferir grupos híbridos. Las notas de versión de OpenSSL describen que se ofrecen por defecto tanto `X25519MLKEM768` como `X25519`. Una aplicación podría incluir su propia biblioteca, fijar la lista de grupos, cargar otro proveedor o terminar las conexiones en un proxy. Comprueba el resultado del servicio en ejecución en conexiones representativas. [Notas de OpenSSL 3.5](https://www.openssl-library.org/news/openssl-3.5-notes/) · [Documentación de OpenSSL sobre grupos compatibles](https://docs.openssl.org/3.5/man3/SSL_CTX_set1_curves/)

**La compatibilidad del navegador es solo la mitad de un despliegue TLS.** Chrome 131 pasó del híbrido Kyber en borrador a la variante final de ML-KEM con otro identificador de grupo TLS. El 3 de diciembre de 2026, Mozilla informó de protección poscuántica en el **52 % de los handshakes TLS iniciados por Firefox** y señaló la escasa adopción en servidores como limitación. Mide el porcentaje de sesiones que negocian establecimiento híbrido de claves en tu servicio. [Transición de Chrome a ML-KEM](https://security.googleblog.com/2024/09/a-new-path-for-kyber-on-web.html) · [Actualización de Mozilla sobre el despliegue poscuántico](https://blog.mozilla.org/en/mozilla/post-quantum-transition/)

**OpenSSH 9.9** añadió `mlkem768x25519-sha256`, y **10.0** convirtió el esquema en la opción predeterminada. Ambos pares aún necesitan una configuración compatible. OpenSSH **10.1** avisa por defecto si el intercambio de claves seleccionado carece de protección poscuántica. [Compatibilidad poscuántica de OpenSSH](https://www.openssh.org/pq.html) · [RFC 10042, especificación informativa del intercambio híbrido de claves SSH](https://www.rfc-editor.org/rfc/rfc10042.html)

Comprueba por separado la **autenticación de host y usuario SSH**. OpenSSH 10.6 habilitó el algoritmo de firma híbrido `ssh-mldsa44-ed25519`, y 10.6p2 permitió su uso como algoritmo de firma de CA. Actualizar solo el intercambio de claves conserva la configuración existente de confianza de hosts y usuarios. [Notas de OpenSSH 10.6 y 10.6p2](https://www.openssh.org/releasenotes.html#10.6p2)

Los **despliegues de VPN** requieren comprobaciones independientes para el protocolo y los pares exactos. IKEv2 tiene un marco para varios intercambios de claves y otra extensión para combinar una clave precompartida poscuántica. Esos RFC describen las funciones del protocolo. Las opciones de la VPN dependen de la pasarela, el cliente, el aprovisionamiento, los algoritmos seleccionados, la descarga de trabajo al hardware y el módulo criptográfico propio de la plataforma. [RFC 9370, varios intercambios de claves IKEv2](https://www.rfc-editor.org/rfc/rfc9370.html) · [RFC 8784, claves precompartidas poscuánticas IKEv2](https://www.rfc-editor.org/rfc/rfc8784.html)

{{< youtube id="lpC1oMiHrYw" title="La NSA acaba de emitir una advertencia urgente sobre el cifrado" enable="true" >}}

### Un extremo que parece seguro podría ocultar un tramo clásico

**Ejemplo:** un portal de prestaciones negocia TLS híbrido entre un navegador y un nodo perimetral de una CDN. La CDN termina la conexión del navegador y abre otra conexión con el origen del portal. Una captura de la sesión entre el nodo perimetral y el origen, si usa solo ECDHE clásico, sigue siendo vulnerable al descifrado posterior si un atacante consigue las capacidades cuánticas necesarias. Comprueba los ajustes del nodo perimetral y el origen, e incluye el tráfico de bases de datos, las copias de seguridad y otras rutas posteriores cuando corresponda. [Ajustes de TLS de origen de Cloudflare](https://developers.cloudflare.com/ssl/post-quantum-cryptography/pqc-to-origin/) · [TLS 1.3](https://www.rfc-editor.org/rfc/rfc9846.html)

{{< figure src="post-quantum-edge-to-origin.webp" alt="Diagrama de sesiones TLS separadas entre navegador y nodo perimetral, y entre este nodo y el origen; solo la primera negocia establecimiento híbrido de claves" >}}

### El soporte de certificados necesita su propia migración

Los **identificadores de algoritmo X.509** permiten que el software codifique y reconozca el algoritmo de un certificado. RFC 9881 define identificadores para ML-DSA, RFC 9909 cubre SLH-DSA y RFC 9935 contempla claves ML-KEM usadas para encapsular claves. Un identificador publicado es solo una parte. Las políticas de emisión, los almacenes de confianza, las herramientas de CA, las partes que confían en los certificados, la comprobación de revocación, la infraestructura de pruebas y los clientes con sistemas operativos antiguos determinan el alcance real del despliegue. Demuestra el alta, la renovación, la revocación y la recuperación en toda la flota real antes de exigir un perfil de certificado nuevo. [RFC 9881](https://www.rfc-editor.org/rfc/rfc9881.html) · [RFC 9909](https://www.rfc-editor.org/rfc/rfc9909.html) · [RFC 9935](https://www.rfc-editor.org/rfc/rfc9935.html)

## Por qué la validación FIPS 140-3 tarda más que el soporte de software

**FIPS 203 quedó finalizado en agosto de 2024.** El soporte de la biblioteca, un certificado de validación del módulo que cubra la implementación y el soporte del producto en una configuración aprobada son hitos distintos. Si la política exige los tres, la fecha de despliegue depende del último. [FIPS 203](https://csrc.nist.gov/pubs/fips/203/final) · [FIPS 140-3](https://csrc.nist.gov/pubs/fips/140-3/final) · [NIST CMVP](https://csrc.nist.gov/projects/cryptographic-module-validation-program)

| Evidencia | Qué te indica |
|---|---|
| **FIPS 203, 204 o 205** | El algoritmo y los conjuntos de parámetros estandarizados por el NIST |
| **Programa de Validación de Algoritmos Criptográficos (CAVP)** | La implementación del algoritmo probada cumple los requisitos aplicables |
| **Certificado de módulo CMVP** | Un módulo criptográfico definido cumplió los requisitos de FIPS 140 bajo condiciones documentadas |
| **Guía de configuración del proveedor y pruebas en tiempo de ejecución** | La versión del producto utiliza el módulo y realiza la operación necesaria en la configuración aprobada |

Los **límites del módulo** explican gran parte de la diferencia. Un laboratorio examina un módulo específico, incluidos los roles, los servicios, la gestión de parámetros de seguridad sensibles, las pruebas automáticas y el entorno operativo. El Cryptographic Module Validation Program revisa el expediente del laboratorio. Un certificado podría incluir una salvedad, cubrir solo ciertas versiones o enumerar un servicio que la aplicación consumidora nunca invoca. La **Security Policy** del módulo define las condiciones de despliegue, y la documentación de integración del proveedor debe explicar cómo las cumple el producto. [NIST CAVP](https://csrc.nist.gov/projects/cryptographic-algorithm-validation-program) · [Manual de gestión de CMVP](https://csrc.nist.gov/Projects/cryptographic-module-validation-program/cmvp-fips-140-3-management-manual)

**El identificador del grupo híbrido importa en el modo aprobado.** RFC 10024 coloca primero el secreto compartido ML-KEM en `X25519MLKEM768`. Para `SecP256r1MLKEM768` y `SecP384r1MLKEM1024`, el secreto ECDHE va primero. La derivación híbrida aprobada que describe el RFC requiere una implementación certificada para el primer esquema. Comprueba la política de seguridad del módulo y cualquier requisito adicional de tu organización sobre ambos componentes. [RFC 10024, sección 5](https://www.rfc-editor.org/rfc/rfc10024.html#section-5)

### Qué muestran las fechas públicas

**OpenSSL 3.5** incluyó soporte PQC en abril de 2025. El certificado del NIST **OpenSSL FIPS Provider 3.5.9 n.º 5586** indica una fecha de validación inicial del **13 de noviembre de 2026** y enumera servicios aprobados para ML-KEM, ML-DSA y SLH-DSA. Pasaron unos 19 meses entre la primera versión de la biblioteca y este certificado de módulo. Para atribuir ese intervalo hacen falta pruebas separadas del desarrollo del proveedor, las pruebas del laboratorio y el tiempo que la solicitud pasó en revisión de CMVP. [Anuncio de OpenSSL 3.5](https://www.openssl-library.org/post/2025-04-08-openssl-35-final-release/) · [Certificado CMVP n.º 5586](https://csrc.nist.gov/projects/cryptographic-module-validation-program/certificate/5586) · [Política de seguridad del módulo](https://csrc.nist.gov/CSRC/media/projects/cryptographic-module-validation-program/documents/security-policies/140sp5586.pdf)

El **módulo criptográfico Sansec HSM, certificado n.º 5503**, indica una fecha de validación inicial del **25 de agosto de 2026** y enumera operaciones aprobadas para esas tres familias de algoritmos. El problema de adquisición consiste en encontrar un módulo validado que cubra la **operación, integración y entorno exactos** que necesita el producto. Por ejemplo, una operación de firma aprobada en un HSM sigue necesitando una autoridad certificadora compatible y suficiente soporte de la aplicación. [Certificado CMVP n.º 5503](https://csrc.nist.gov/projects/cryptographic-module-validation-program/certificate/5503)

El NIST utilizó un **programa de validación provisional con límite de tiempo** para solicitudes anteriores que cumplían los requisitos, con una caducidad de dos años para el certificado y un proceso de seguimiento definido. La fecha límite original de presentación era anterior al 1 de enero de 2024 y la de notificación anterior al 1 de octubre de 2024. Un nuevo módulo PQC en 2026 necesita una vía vigente según las reglas aplicables de CMVP. Solicita al proveedor el certificado o el estado real, el alcance esperado y la plataforma de destino. [Transiciones programáticas de CMVP](https://csrc.nist.gov/projects/cryptographic-module-validation-program/programmatic-transitions) · [Módulos en trámite](https://csrc.nist.gov/projects/cryptographic-module-validation-program/modules-in-process/modules-in-process-list)

{{< figure src="pqc-module-to-production-dependencies.webp" alt="Diagrama que conecta un estándar de algoritmo, una implementación probada, un certificado de módulo, la integración del producto y una conexión de producción negociada" >}}

### Qué preguntar al proveedor antes de comprar

1. **Identifica la compilación exacta.** Pide la compilación del producto, la versión del módulo criptográfico, el número de certificado y las plataformas que cubre la política de seguridad.
2. **Verifica el servicio concreto.** Pregunta qué operaciones aprobadas cubren la encapsulación y desencapsulación de ML-KEM, el establecimiento de claves en el grupo híbrido elegido, o la firma y la verificación.
3. **Solicita pruebas en tiempo de ejecución.** Pregunta cómo comprobar el modo aprobado y el grupo negociado. Revisa ambos extremos y cualquier terminador TLS intermedio.
4. **Revisa las salvedades.** Confirma las restricciones pertinentes sobre fuentes de entropía, claves externas, conjuntos de parámetros, entornos operativos aprobados y actualizaciones.
5. **Planifica los retrasos.** Si la combinación requerida sigue en trámite, registra la dependencia de adquisición o despliegue. Usa una configuración conforme en producción y prepara las pruebas de compatibilidad donde tu política lo permita.

**Ejemplo:** un cliente regulado exige FIPS 140-3 para una pasarela. El proveedor muestra un certificado de otra compilación del módulo y una captura de la negociación híbrida en una compilación de pruebas. Pide el certificado y la política de seguridad de la **compilación de producción entregada al cliente** y verifica el servicio híbrido real en modo aprobado.

## Qué significan los plazos del Gobierno en diciembre de 2026

El **NIST IR 8547 final** programa la retirada de determinados esquemas de firma y establecimiento de claves vulnerables a la computación cuántica después de **2030**, y su prohibición según las normas y directrices del NIST después de **2035**. El informe incluye objetivos anteriores para sistemas federales de mayor prioridad. Trata estas fechas como plazos de planificación y transición de normas. No predicen cuándo un ataque cuántico será práctico. [NIST IR 8547 final](https://csrc.nist.gov/pubs/ir/8547/final)

La **Executive Order 14412 y el memorando OMB M-26-15** fijan una vía de migración federal estadounidense más estricta. La orden ejecutiva establece el 31 de diciembre de **2030** para el establecimiento poscuántico de claves y el 31 de diciembre de **2031** para las firmas digitales poscuánticas en activos federales de alto valor y sistemas de gran impacto. El memorando de OMB aplica la migración a los sistemas cubiertos y excluye de su alcance los sistemas de seguridad nacional. Antes de usar una fecha en un plan de adquisición o corrección, comprueba qué autoridad se aplica. [Executive Order 14412](https://www.whitehouse.gov/presidential-actions/2026/06/securing-the-nation-against-advanced-cryptographic-attacks/) · [OMB M-26-15](https://www.whitehouse.gov/wp-content/uploads/2026/06/m-26-15-execution-of-the-migration-to-post-quantum-cryptography.pdf)

La sección 6 de la orden también instruye al NIST para que **revise los procesos de CMVP a fin de acelerar la validación** en los 180 días posteriores al 22 de junio de 2026. La instrucción de acelerar la validación no elimina la dependencia del proyecto mientras no estén disponibles el certificado del módulo y la configuración del producto requeridos. [Executive Order 14412, sección 6](https://www.whitehouse.gov/presidential-actions/2026/06/securing-the-nation-against-advanced-cryptographic-attacks/)

Los **National Security Systems** siguen las directrices aplicables de la NSA y el CNSS, incluida CNSA 2.0 para los usos cubiertos. El **2 de diciembre de 2026**, la NSA instó a los propietarios, operadores y proveedores de NSS a acelerar la migración de inmediato. Las directrices destacan los inventarios criptográficos, las dependencias de TLS y confianza, las adquisiciones, los productos validados y la compatibilidad con futuros cambios de algoritmos. Las demás organizaciones deben fijar las fechas según sus contratos, normativas y duración de los datos. [Aviso de la NSA de diciembre de 2026](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/) · [Centro de recursos PQC de la NSA](https://www.nsa.gov/Cybersecurity/Post-Quantum-Cryptography-Resource-Hub/)

{{< youtube id="8cGDQRjm8xE" title="Gigantes tecnológicos y la NSA emiten una advertencia urgente sobre el cifrado" enable="true" >}}

## Qué implican las investigaciones recientes para la seguridad general

### Qué ha cambiado la IA en la amenaza de RSA

**La IA ya ayuda a los investigadores a buscar mejores circuitos.** Un preprint de noviembre de 2026 de Li y sus colegas usa un LLM para buscar mejores diseños de la aritmética cuántica del algoritmo de Shor. El equipo informa de un circuito RSA-2048 proyectado que necesita menos de mil millones de operaciones Toffoli, un tipo de puerta cuántica que usan para contabilizar el coste del circuito. El trabajo verifica componentes del diseño y estima el trabajo lógico. No informa de la ejecución del circuito completo ni de la recuperación de una clave RSA-2048 real. [Li y colegas, compilación cuántica de RSA-2048](https://arxiv.org/abs/2611.31158)

**La investigación asistida por IA podría reducir los recursos cuánticos necesarios o ayudar a encontrar un atajo clásico.** El segundo resultado cambiaría la amenaza incluso sin un ordenador cuántico. En su evaluación del 3 de diciembre, el BSI alemán no encontró, a partir de la información disponible, una amenaza inmediata y generalizada para la criptografía de uso normal. La agencia advirtió que los avances en matemáticas asistidas por IA podrían acortar los calendarios de migración actuales. Ante una afirmación de ruptura de RSA, busca un módulo representativo de 2.048 bits, factores verificados de manera independiente o una demostración equivalente válida y un coste declarado. Las claves mal generadas y los casos de prueba reducidos responden preguntas más limitadas. [Evaluación de riesgos del BSI](https://www.bsi.bund.de/DE/Service-Navi/Presse/Pressemitteilungen/Presse2026/261203_Umstieg_quantensichere_Kryptografie.html)

El mismo límite de evidencia se aplica a otros primitivos. Anthropic informó en julio de 2026 de un ataque mejorado a **siete de las diez rondas de AES-128**. AES-128 completo usa las diez. Por separado, el NCSC del Reino Unido no encontró una amenaza práctica para **ML-KEM o ML-DSA** estandarizados a partir de los trabajos teóricos recientes sobre problemas de retículas y mantuvo sus recomendaciones de migración. Antes de cambiar una decisión de producción, revisa el algoritmo afectado, los parámetros y el modelo de cálculo. [Investigación de Anthropic sobre AES con rondas reducidas](https://www.anthropic.com/research/discovering-cryptographic-weaknesses) · [Evaluación del NCSC británico sobre investigación poscuántica](https://www.ncsc.gov.uk/news/ncsc-statement-on-recent-post-quantum-cryptography-research)

### ¿Qué ocurriría si P = NP?

**P vs. NP es una cuestión abierta sobre computación clásica.** En términos generales, P contiene los problemas de decisión que tienen soluciones en tiempo polinómico. NP contiene problemas de decisión cuyas soluciones propuestas pueden verificarse en tiempo polinómico. El problema de decisión de factorización pregunta si un número tiene un factor no trivial hasta un límite dado. Es fácil comprobar un factor propuesto mediante división. Un método eficiente para responder sí o no también permitiría acotar los límites hasta encontrar un factor. [Clay Mathematics Institute, P vs. NP](https://www.claymath.org/millennium/p-vs-np/) · [Planteamiento formal de Stephen Cook](https://www.claymath.org/wp-content/uploads/2022/06/pvsnp.pdf)

**Un resultado constructivo y práctico que demostrara P = NP tendría consecuencias más allá de RSA.** Una búsqueda general eficiente también amenazaría otros supuestos de clave pública y las claves simétricas, ya que una clave candidata es fácil de comprobar con texto plano y texto cifrado conocidos. El tiempo polinómico, por sí solo, no indica una duración práctica con los tamaños de parámetros habituales. Una prueba de P ≠ NP establecería una separación en el peor caso y aún permitiría una factorización eficiente o ataques a problemas criptográficos concretos. El algoritmo de Shor ya muestra por qué la amenaza cuántica para RSA no exige resolver esta cuestión clásica. [Clay Mathematics Institute, P vs. NP](https://www.claymath.org/millennium/p-vs-np/) · [Goldreich sobre complejidad en criptografía](https://www.wisdom.weizmann.ac.il/~oded/PDF/cc-cry.pdf) · [Artículo original de Shor](https://arxiv.org/abs/quant-ph/9508027)

**La seguridad depende de un inventario que cruce los límites de la organización.** Una transacción empresarial podría pasar por navegadores, pasarelas gestionadas, SaaS de terceros y almacenamiento. Los navegadores, servicios gestionados y dispositivos de red se publican con calendarios distintos. Registra al responsable y las pruebas en cada límite, e incluye en los contratos con proveedores los hitos de renovación y reemplazo.

**La agilidad algorítmica necesita una definición operativa.** Una lista configurable de algoritmos ayuda cuando aparece un nuevo primitivo. La flota sigue necesitando capacidad, bibliotecas, anclas de confianza, supervisión y recuperación para cambiar de forma segura. Define la agilidad como la **capacidad demostrada para probar, desplegar, medir y revertir un nuevo perfil aprobado**. Mantén los algoritmos antiguos solo donde lo permita la política y documenta cuándo se retirarán las excepciones. Un indicador de función sin pruebas de despliegue es una señal débil de preparación. [Hoja de ruta de transición del NIST](https://csrc.nist.gov/pubs/ir/8547/final) · [Centro de recursos PQC de la NSA](https://www.nsa.gov/Cybersecurity/Post-Quantum-Cryptography-Resource-Hub/)

**La concentración aumenta la urgencia sin exigir un reemplazo apresurado.** El establecimiento híbrido de claves reduce la exposición a una debilidad inesperada. Los enfoques matemáticos independientes, como las firmas basadas en hash, dan más opciones a los defensores cuando lo permiten la política y las limitaciones del producto. Cambiar varias dependencias de confianza a la vez aumenta el riesgo de interrupción. Migra por rutas de red y cadenas de verificación validadas, y asigna responsables para cada excepción. [RFC 9954](https://www.rfc-editor.org/rfc/rfc9954.html) · [FIPS 205](https://csrc.nist.gov/pubs/fips/205/final)

{{< youtube id="1rQEGKjcVEM" title="El cifrado bancario no está roto - Computerphile" enable="true" >}}

## Un plan de despliegue con comprobaciones medibles

### 1. Inventaría las decisiones criptográficas

Registra **cada endpoint, cliente, protocolo, biblioteca criptográfica, cadena de certificados, firmante, almacén de claves, límite de módulo y duración de los datos admitidos**. Incluye tareas fuera del tráfico interactivo, como exportaciones por lotes, cuentas de servicio, copias de seguridad sin conexión, incorporación de dispositivos y recuperación ante desastres. Identifica quién decide qué perfil criptográfico usa cada ruta. Recopila una referencia inicial antes de cambiar los valores predeterminados. [NIST IR 8547](https://csrc.nist.gov/pubs/ir/8547/final) · [OMB M-26-15, guía de inventario y migración](https://www.whitehouse.gov/wp-content/uploads/2026/06/m-26-15-execution-of-the-migration-to-post-quantum-cryptography.pdf)

### 2. Pilota la confidencialidad híbrida en una ruta controlada

Elige un servicio con **tráfico sensible de larga duración y endpoints que controles**. Observa si un cliente y servidor representativos negocian el grupo esperado y después comprueba cada tramo TLS. Añade al mismo test un cliente antiguo, un enlace limitado y un intermediario. Registra el grupo, la tasa de éxito, el tiempo p95 del handshake, los fallos y el comportamiento de recuperación. Indica qué mediste y con qué versiones del software. Prueba por separado la configuración aprobada cuando sea necesario. [RFC 10024](https://www.rfc-editor.org/rfc/rfc10024.html)

### 3. Prueba por separado la confianza y las firmas

Enumera los **firmantes y verificadores** de certificados, software, firmware, arranque, repositorios de paquetes y registros firmados internamente. Prueba las nuevas firmas en un entorno de ensayo en todos los verificadores previstos, incluido el hardware antiguo y las herramientas de recuperación sin conexión. Define un plan de transición para claves, anclas de confianza y objetos históricos firmados. Para las firmas hash con estado, sigue los requisitos de gestión de estado aplicables o usa una alternativa aprobada adecuada para el flujo de trabajo. [NIST SP 800-208](https://csrc.nist.gov/pubs/sp/800/208/final) · [NIST IR 8547](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf)

### 4. Establece un plan de salida para el software sin soporte

Para cada dependencia sin soporte, registra **responsable, hito del proveedor, impacto en la política, datos afectados y fecha de reemplazo**. Asigna a cada excepción un vencimiento y un motivo medible para cerrarla. Un límite criptográfico codificado de forma fija en un producto que seguirá en servicio durante años es una prioridad de adquisición.

| Comprobación de migración | Evidencia que conviene recoger |
|---|---|
| **Interoperabilidad** | Resultados de pruebas que muestren el grupo o la firma seleccionados para cada par de peers requerido |
| **Rendimiento** | Éxito de conexión, latencia p95, reintentos, CPU y comportamiento del transporte antes y después |
| **Cumplimiento** | Certificado activo exacto, política de seguridad, servicio, entorno operativo y resultado del modo aprobado |
| **Continuidad de confianza** | Comportamiento verificado del registro, la renovación, la revocación, la recuperación del firmware y la reversión |
| **Excepciones heredadas** | Responsable designado, perfil alternativo permitido, alcance y fecha de retirada |

**Siguiente paso:** elige la ruta de red que transporta los datos sensibles durante más tiempo. Localiza el grupo activo de establecimiento de claves en cada tramo. Si la ruta sigue usando criptografía clásica, averigua si el primer bloqueo es un peer, un ajuste del producto, un protocolo o un requisito de validación. Programa en paralelo la migración de firmas y anclas de confianza. Ambos planes necesitan pruebas del sistema en ejecución antes de cerrarlos.

Para conocer los fundamentos del hardware y del modelo de computación, lee la [introducción a los ordenadores cuánticos y la ciberseguridad](/articles/the-future-of-quantum-computing-in-cybersecurity/).

## Referencias

### Estándares NIST, validación y política de migración

- [FIPS 203, encapsulación de claves ML-KEM](https://csrc.nist.gov/pubs/fips/203/final)
- [FIPS 204, firmas digitales ML-DSA](https://csrc.nist.gov/pubs/fips/204/final)
- [FIPS 205, firmas digitales SLH-DSA](https://csrc.nist.gov/pubs/fips/205/final)
- [FIPS 140-3, requisitos de seguridad para módulos criptográficos](https://csrc.nist.gov/pubs/fips/140-3/final)
- [NIST SP 800-227, recomendaciones para mecanismos de encapsulación de claves](https://csrc.nist.gov/pubs/sp/800/227/final)
- [NIST IR 8547 final, transición a estándares de criptografía poscuántica](https://csrc.nist.gov/pubs/ir/8547/final)
- [Búsqueda de módulos validados de NIST CMVP](https://csrc.nist.gov/projects/cryptographic-module-validation-program/validated-modules/search)
- [Executive Order 14412, protección del país contra ataques criptográficos avanzados](https://www.whitehouse.gov/presidential-actions/2026/06/securing-the-nation-against-advanced-cryptographic-attacks/)
- [OMB M-26-15, ejecución de la migración a la criptografía poscuántica](https://www.whitehouse.gov/wp-content/uploads/2026/06/m-26-15-execution-of-the-migration-to-post-quantum-cryptography.pdf)

### Estándares de Internet

- [RFC 9846, TLS 1.3](https://www.rfc-editor.org/rfc/rfc9846.html)
- [RFC 9954, intercambio híbrido de claves en TLS 1.3](https://www.rfc-editor.org/rfc/rfc9954.html)
- [RFC 10024, grupos TLS híbridos poscuánticos y tradicionales](https://www.rfc-editor.org/rfc/rfc10024.html)
- [RFC 10042, intercambio híbrido ML-KEM y tradicional de claves SSH](https://www.rfc-editor.org/rfc/rfc10042.html)
- [RFC 9881, ML-DSA en X.509](https://www.rfc-editor.org/rfc/rfc9881.html)
- [RFC 9909, SLH-DSA en X.509](https://www.rfc-editor.org/rfc/rfc9909.html)
- [RFC 9935, ML-KEM en X.509](https://www.rfc-editor.org/rfc/rfc9935.html)

### Hardware cuántico y criptoanálisis

- [Algoritmos cuánticos polinómicos de Shor para factorización y logaritmos discretos](https://arxiv.org/abs/quant-ph/9508027)
- [Estimación de Gidney para factorizar RSA-2048](https://research.google/pubs/how-to-factor-2048-bit-rsa-integers-with-less-than-a-million-noisy-qubits/)
- [Pappalardo y colegas, estimaciones de recursos de RSA-2048 con cat qubits](https://arxiv.org/abs/2610.37839v2)
- [Brown y colegas, decodificación de errores en tiempo real en un procesador cuántico](https://arxiv.org/abs/2612.02257)
- [Li y colegas, compilación asistida por IA para la factorización de RSA-2048](https://arxiv.org/abs/2611.31158)
- [Clay Mathematics Institute, P vs. NP](https://www.claymath.org/millennium/p-vs-np/)

### Otros videos

- [¿La IA acaba de romper el cifrado?](https://www.youtube.com/watch?v=TRp1TyHHvoI)
- [Gigantes tecnológicos y la NSA emiten una advertencia URGENTE sobre el cifrado: «NO LA IGNORES»](https://www.youtube.com/watch?v=8cGDQRjm8xE)
- [La NSA acaba de emitir una advertencia urgente sobre el cifrado…](https://www.youtube.com/watch?v=lpC1oMiHrYw)
- [El cifrado bancario no está roto - Computerphile](https://www.youtube.com/watch?v=1rQEGKjcVEM)
