---
title: "CompTIA SecAI+ CY0-001: Seguridad de sistemas de IA: verifica el acceso y los datos"
date: 2025-01-01
lastmod: 2027-01-02
toc: true
draft: false
description: "Comprueba la recuperación autorizada y compara la vista enmascarada con los datos que recibe el modelo."
genre: ["Curso CompTIA SecAI+", "Protección de sistemas de IA", "Aprendizaje automático adversario", "Seguridad de LLM", "Amenazas de IA", "MITRE ATLAS", "OWASP", "Seguridad de IA", "CY0-001", "Ciberseguridad"]
tags: ["CompTIA SecAI+", "CY0-001", "OWASP LLM Top 10", "OWASP ML Security Top 10", "MITRE ATLAS", "MIT AI Risk Repository", "inyección de prompts", "elusión de restricciones del modelo", "envenenamiento de modelos", "envenenamiento de datos", "ataque de puerta trasera", "ataque troyano", "inversión de modelos", "robo de modelos", "inferencia de pertenencia", "desviación de modelos", "ataque por aprendizaje por transferencia", "ataque a la integridad de la salida", "manejo inseguro de salidas", "agencia excesiva", "dependencia excesiva", "barreras de protección de modelos", "firewall de prompts", "cadena de suministro de IA", "privilegio mínimo"]
cover: "/img/cover/comptia-secai-plus-securing-ai-systems.webp"
coverAlt: "Una ilustración de un sistema de IA seguro con capas de protección alrededor de un modelo de IA, con elementos visuales como cifrado, control de acceso y sistemas de monitoreo, sobre un fondo oscuro."
coverCaption: "Defiende los sistemas de IA contra ataques adversarios para el examen CY0-001"
archive-tags: ["jailbreaking"]
---

[Haz clic aquí para volver a la página del curso CompTIA SecAI+ (en inglés)](https://simeononsecurity.com/secai-plus-start/)

**Proteger los sistemas de IA** representa el **40 %** del examen **CompTIA SecAI+ (CY0-001)**, lo que lo convierte en el dominio con más peso con diferencia. Este dominio abarca cómo modelas las amenazas, controlas y monitoreas los sistemas de IA, y luego cómo investigas los ataques y eliges controles compensatorios. *Dedica la mayor parte de tu tiempo de estudio aquí. Relaciona las amenazas con varias salvaguardas y elige qué evidencias necesitas para repetir cada prueba.*

Los sistemas de IA amplían la superficie de ataque. El modelo, los datos de entrenamiento, los prompts, las salidas, los agentes que actúan sobre esas salidas y la cadena de suministro que entregó el modelo son objetivos. Defiendes cada capa con controles diseñados para IA, no solo con los controles de red que ya conoces. Este dominio tiene seis objetivos, y la mayoría de las preguntas del examen son escenarios que te piden elegir el control correcto o nombrar el ataque que estás viendo.

## Recursos de modelado de amenazas de IA

No inventas el riesgo de IA desde cero. Asignas tus defensas a marcos y repositorios publicados para cubrir las amenazas conocidas de forma sistemática.

| Recurso | Qué proporciona |
|----------|------------------|
| **OWASP LLM Top 10** | Los riesgos de seguridad más críticos para las aplicaciones de LLM, como la inyección de prompts y el manejo inseguro de salidas |
| **OWASP ML Security Top 10** | Los principales riesgos para los sistemas de aprendizaje automático, como el envenenamiento de datos y el robo de modelos |
| **MITRE ATLAS** | Tácticas y técnicas reales de adversarios usadas contra sistemas de IA |
| **MIT AI Risk Repository** | Un catálogo grande y consultable de riesgos y daños de IA documentados |
| **Grupo de trabajo CVE AI** | Un esfuerzo por estandarizar cómo se catalogan las vulnerabilidades de IA como CVE |
| **Marcos de modelado de amenazas** | Métodos estructurados como STRIDE aplicados a los flujos de datos y componentes de IA |

*MITRE ATLAS refleja ATT&CK pero para IA, así que la mentalidad de tácticas y técnicas que ya tienes se traslada directamente. Recurre a ATLAS cuando un escenario pregunte cómo atacaría un adversario real un modelo.*

Cuando modelas las amenazas de un sistema de IA, trazas los flujos de datos igual que harías con cualquier aplicación. Identifica las fronteras de confianza alrededor del modelo, los datos de entrenamiento, la interfaz de prompts, los consumidores de salidas y las acciones de los agentes, y luego pregúntate qué podría hacer un atacante en cada frontera.

**Elige un recurso (2.1).** Un asistente de soporte cita datos de nómina. Empieza por la divulgación de información sensible en [Riesgos de las aplicaciones con modelos de lenguaje según OWASP](https://genai.owasp.org/llm-top-10/). Averigua quién autorizó la recuperación. Para evaluar el proceso de entrenamiento, consulta [Riesgos de los sistemas de aprendizaje automático según OWASP](https://owasp.org/www-project-machine-learning-security-top-10/). Anota la versión consultada porque OWASP clasifica este proyecto de aprendizaje automático como borrador.

## Controles de modelos y pasarelas

Refuerzas el modelo en sí y luego colocas delante una pasarela que inspecciona y limita cada solicitud.

**Los controles de modelos** gobiernan el comportamiento del propio modelo:

- La **evaluación de modelos** prueba el modelo con referencias y entradas adversarias para confirmar que se comporta de forma segura antes y después del despliegue.
- Las **barreras de protección de modelos** mantienen las entradas y salidas dentro de límites seguros al bloquear temas, formatos o acciones no permitidos.
- Las **plantillas de prompt** separan las instrucciones y los datos del usuario para mayor claridad. No impiden que un texto no confiable influya en un modelo. Aplica las acciones sensibles con comprobaciones de autorización externas.

**Los controles de pasarela** se sitúan delante del modelo y controlan el tráfico:

| Control | Qué limita |
|---------|----------------|
| **Firewall de prompts** | Inspecciona y filtra los prompts antes de que lleguen al modelo |
| **Límite de velocidad** | Cuántas solicitudes puede enviar un cliente en una ventana de tiempo |
| **Límite de tokens** | El número de tokens permitidos por solicitud o respuesta |
| **Cuota de entrada** | El tamaño y la cantidad de datos que un cliente puede enviar |
| **Límite de modalidad** | Qué tipos de entrada, como texto, imagen o audio, se aceptan |
| **Control de acceso al endpoint** | Qué clientes pueden alcanzar el endpoint del servicio de IA |

Después de desplegar las barreras de protección, debes demostrar que funcionan. Las **pruebas y la validación de barreras de protección** sondean deliberadamente el modelo con prompts maliciosos y casos límite para confirmar que las barreras bloquean lo que deben y dejan pasar el uso legítimo.

*Una barrera de protección que nunca probaste es una barrera en la que no puedes confiar. Haz pruebas de equipo rojo a tu propio firewall de prompts antes de que lo haga un atacante.*

### Prueba los límites de la pasarela (2.2)

Un asistente admite **hasta dos archivos de texto por solicitud**, de 1 MiB cada uno como máximo. La pasarela permite diez solicitudes por minuto y solicitante. Prueba cada regla por separado con archivos sintéticos y un intervalo de cómputo nuevo.

| Solicitud de ejemplo | Resultado esperado |
|---|---|
| **Dos archivos de texto breves** | Supera los controles |
| **Tres archivos de texto breves** | Rechazo por cantidad |
| **Un archivo de texto de 2 MiB** | Rechazo por tamaño |
| **Una imagen pequeña** | Rechazo por modalidad |
| **Undécima solicitud válida en un minuto** | Rechazo por frecuencia |

Comprueba la **decisión de la pasarela** y el número de llamadas al modelo en cada rechazo. Espera cero llamadas. Si el modelo genera la negativa, consume capacidad de procesamiento.

## Control de acceso para IA

Restringes quién y qué puede alcanzar cada parte del sistema. El objetivo enumera cuatro superficies distintas, y cada una necesita su propia política.

- El **acceso al modelo** restringe quién puede consultar, ajustar, exportar o descargar un modelo.
- El **acceso a datos** restringe quién puede leer o modificar los datos de entrenamiento y los datos que un modelo recupera en tiempo de ejecución.
- El **acceso de agentes** restringe qué acciones puede realizar un agente autónomo y qué sistemas puede tocar.
- El **acceso a red y API** autentica y autoriza cada llamada a la interfaz de la aplicación de IA y segmenta la red que la rodea.

*Aplica el privilegio mínimo a las cuatro superficies. Un agente que solo necesita leer un calendario nunca debería tener acceso de escritura a los sistemas de producción.*

## Controles de seguridad de datos

Proteges los datos en sus tres estados y reduces la cantidad de datos sensibles que el modelo llega a ver.

| Estado | Control |
|-------|---------|
| **En tránsito** | Cifrado mientras los datos se desplazan por una red, como TLS |
| **En reposo** | Cifrado de los datos de entrenamiento almacenados, los embeddings y los registros |
| **En uso** | Cifrado o computación confidencial mientras los datos se procesan en memoria |

También reduces el riesgo de los datos en sí antes de que lleguen al modelo:

- La **anonimización de datos** busca reducir los vínculos con una persona. Eliminar solo los identificadores directos no elimina el riesgo de reidentificación. Evalúa los identificadores indirectos y el contexto de publicación previsto. Consulta [Guía del NIST sobre eliminación de identificadores](https://csrc.nist.gov/Pubs/ir/8053/Final).
- Las **etiquetas de clasificación de datos** indican el nivel de sensibilidad. La política y el mecanismo que la aplica determinan adónde se envían los datos.
- La **redacción de datos** elimina de forma permanente el contenido sensible de un registro.
- El **enmascaramiento de datos** oculta los valores sensibles con caracteres sustitutos y conserva el formato.
- La **minimización de datos** recopila y conserva solo los datos estrictamente necesarios.

*La minimización reduce los datos que recopilas, conservas y envías. Revisa juntos los campos restantes para evaluar el riesgo de privacidad.*

**Revisa los identificadores indirectos (2.4).** Una incidencia omite el nombre del empleado, pero menciona al único supervisor nocturno de una sucursal pequeña. Un colega reconoce al autor. Elimina turno y sucursal si solo necesitas la categoría del error. Evalúa juntos los campos restantes antes de considerar anónima la muestra.

**Comprueba el enrutamiento según la clasificación (2.4).** Dos archivos con datos sintéticos tienen etiquetas válidas, uno público (Public) y otro restringido (Restricted). La política solo permite enviar archivos públicos a un modelo externo, pero el registro de auditoría muestra que ambos llegaron al modelo. Suspende esa ruta y comprueba si la política se aplica antes de la inferencia. Al repetir la prueba, espera una llamada al modelo para el archivo público, ninguna para el restringido y un rechazo registrado por aplicación de la política.

### Comprueba qué envía al modelo una vista enmascarada {#verify-masked-preview-payload}

Un clasificador de solicitudes de soporte solo necesita la categoría del error. La pantalla de revisión enmascara la dirección de correo, pero el registro de la solicitud muestra que el correo sintético original llega al modelo. El control de visualización funciona y falla la comprobación de minimización en la salida.

Retén la publicación hasta que la solicitud saliente solo incluya la categoría aprobada. Con una solicitud de soporte sintética nueva, inspecciona la solicitud serializada y el evento guardado. Comprueba que la categoría llega al clasificador y que el correo no aparece en ninguno de los dos registros. [Guía del NIST sobre enmascaramiento y desidentificación](https://csrc.nist.gov/pubs/sp/800/188/final)

## Monitoreo y auditoría

Vigilas el sistema de forma continua, proteges las pruebas que produce y auditas su calidad.

- El **monitoreo de prompts** inspecciona tanto la consulta que envía un usuario como la respuesta que devuelve el modelo en busca de abuso o infracciones de políticas.
- El **monitoreo de registros** revisa los registros del sistema y de acceso en busca de anomalías y patrones de ataque.
- La **sanitización de registros** elimina de los registros los datos sensibles, como prompts o secretos, antes de almacenarlos.
- La **protección de registros** asegura los registros contra manipulaciones y accesos no autorizados para que sirvan como pruebas.
- Un **nivel de confianza de la respuesta** refleja cuán seguro está el modelo sobre una respuesta, lo que ayuda a detectar salidas de baja confianza que podrían ser erróneas.
- El **monitoreo de velocidad** vigila el volumen de solicitudes por cliente para detectar abuso, extracción de datos e intentos de denegación de servicio.

El **monitoreo de costos de IA** rastrea el gasto para que un ataque o un agente descontrolado no genere una factura enorme sin que te des cuenta. Sigues cuatro impulsores de costo:

| Impulsor de costo | Qué mides |
|-------------|------------------|
| **Prompts** | Volumen y tamaño de las consultas entrantes |
| **Almacenamiento** | Costo de mantener embeddings, vectores y registros |
| **Respuesta** | Tokens generados de vuelta a los clientes |
| **Procesamiento** | Capacidad de cálculo consumida durante la inferencia |

También auditas el modelo en cuanto a calidad y cumplimiento:

- Las **alucinaciones** son salidas seguras pero falsas que señalas y corriges.
- La **precisión** mide con qué frecuencia las salidas son correctas frente a la verdad de referencia.
- La auditoría de **sesgo y equidad** revisa las salidas en busca de comportamientos injustos o discriminatorios.
- La auditoría de **acceso** revisa quién consultó el modelo y a qué datos llegó.

*El monitoreo de costos es un control de seguridad, no solo financiero. Un pico repentino de gasto suele ser la primera señal visible de un ataque de denegación de servicio a un modelo o de una clave de API filtrada.*

**Investiga un pico de gasto (2.5 y 2.6).** Un servicio recibe 100 solicitudes por hora antes y después de una actualización. La salida media sube de 200 a 800 tokens por solicitud. El volumen se cuadruplica de 20 000 a 80 000 tokens por hora con frecuencia constante. Compara longitudes por versión del modelo y solicitante antes de atribuir el aumento a abusos.

**Comprueba el evento almacenado y sus permisos (2.5).** Añade el marcador único `TEST-PRIVATE-482` a un ticket de prueba sin conexión. El evento almacenado debe conservar el ID de la solicitud, la hora y la decisión de la política sin el marcador. Confirma que el evento aparece en la exportación del auditor autorizado y que se deniega el acceso al mismo registro a un usuario de prueba común. Si se conserva el marcador, falló la eliminación de datos sensibles del registro. Si alguien lee el registro sin permiso, falló el control de acceso.

Si las respuestas se alargan tras cambiar una plantilla, **prueba un límite de tokens de respuesta** con ejemplos. Comprueba si conservan las pruebas necesarias. Limitar la frecuencia de solicitudes no acorta la salida.

## Ataques adversarios

Este es el corazón del dominio. Debes reconocer cada ataque y la capa a la que apunta. Agrúpalos según lo que el atacante intenta hacer.

**Ataques al modelo y a su entrenamiento:**

| Ataque | Qué hace el atacante |
|--------|------------------------|
| **Envenenamiento de datos** | Corrompe los datos de entrenamiento para sesgar o sabotear el modelo |
| **Envenenamiento de modelos** | Manipula los parámetros del modelo o el proceso de entrenamiento para corromper el comportamiento |
| **Ataque de puerta trasera** | Oculta un disparador que hace que el modelo produzca el comportamiento elegido por el atacante |
| **Ataque troyano** | Incrusta comportamiento malicioso dentro de un modelo que por lo demás parece normal |
| **Ataque por aprendizaje por transferencia** | Altera o explota un modelo preentrenado para que el ajuste fino posterior herede un comportamiento dañino. Prueba cada modelo derivado. |
| **Desviación de modelos** | Desplaza lentamente el comportamiento de un modelo con el tiempo al alimentarlo con datos de comentarios sesgados |
| **Ataque a la cadena de suministro de IA** | Compromete modelos, conjuntos de datos o bibliotecas de terceros antes de que los uses |

**Ataques a través de prompts y entradas:**

| Ataque | Qué hace el atacante |
|--------|------------------------|
| **Inyección de prompts** | Crea una entrada que anula las instrucciones previstas del modelo |
| **Jailbreaking** | Elude las barreras de seguridad para obtener una salida prohibida |
| **Manipulación de entradas** | Perturba una entrada lo justo para forzar una clasificación errónea |
| **Introducción de sesgos** | Orienta el modelo hacia salidas sesgadas o injustas |
| **Elusión de las barreras de protección de IA** | Encuentra una formulación o codificación que evade los filtros de seguridad |
| **Manipulación de integraciones de aplicaciones** | Abusa de las herramientas y complementos conectados a un modelo para actuar sobre otros sistemas |

**Ataques que roban o rompen el modelo:**

| Ataque | Qué hace el atacante |
|--------|------------------------|
| **Inversión de modelos** | Reconstruye datos de entrenamiento sensibles a partir de las salidas del modelo |
| **Robo de modelos** | Extrae o clona un modelo propietario mediante consultas repetidas |
| **Inferencia de pertenencia** | Determina si un registro específico estaba en los datos de entrenamiento |
| **Ataque a la integridad de la salida** | Manipula la salida del modelo en tránsito para que los consumidores actúen sobre resultados falsificados |
| **Denegación de servicio (DoS) de modelos** | Inunda el modelo con solicitudes costosas para agotar la capacidad de cálculo y el presupuesto |
| **Divulgación de información sensible** | Engaña al modelo para que revele secretos, datos personales o prompts de sistema |

La inversión de modelos busca información sobre ejemplos de entrenamiento o sus características. La inferencia de pertenencia comprueba si un registro estaba en el conjunto de entrenamiento. El cifrado protege los datos en tránsito y en reposo, pero no detiene las inferencias a partir de salidas autorizadas del modelo. Limita las consultas, mide las fugas de información y considera métodos de entrenamiento que preservan la privacidad, como la privacidad diferencial.

## Riesgos de la capa de aplicación

La aplicación y los agentes que rodean al modelo añaden sus propios riesgos, tomados del OWASP LLM Top 10.

- El **manejo inseguro de salidas** confía en la salida del modelo sin validación, lo que permite ataques posteriores como cross-site scripting o inyección de comandos.
- El **diseño inseguro de complementos** expone los complementos de un modelo con validación de entradas débil o permisos excesivos.
- La **agencia excesiva** concede a un agente más autonomía, permisos o acceso a herramientas de los que requiere su tarea.
- La **dependencia excesiva** ocurre cuando las personas confían en la salida de la IA sin verificarla y actúan sobre alucinaciones o errores.

*Trata cada salida del modelo como una entrada no confiable para el siguiente sistema. Ese único hábito cierra una gran parte de las vulnerabilidades de las aplicaciones de LLM, incluido el manejo inseguro de salidas y el abuso de integraciones.*

## Controles compensatorios

Cuando analizas las pruebas de un ataque, eliges controles compensatorios que contrarresten directamente lo que observaste. Ajusta el control al ataque.

| Control | Ataques que contrarresta |
|---------|---------------------|
| **Firewall de prompts** | Inyección de prompts, jailbreaking, elusión de barreras de protección |
| **Barreras de protección de modelos** | Jailbreaking, divulgación de información sensible, salidas sesgadas |
| **Plantillas de prompt** | Mejoran la estructura de la entrada, pero no aplican protección contra la inyección de prompts |
| **Controles de acceso** | Robo de modelos, acceso no autorizado a datos, abuso de agentes |
| **Privilegio mínimo** | Agencia excesiva, manipulación de integraciones de aplicaciones |
| **Controles de integridad de datos** | Envenenamiento de datos, desviación de modelos, manipulación de la cadena de suministro |
| **Cifrado** | Escuchas o manipulación en tránsito y exposición de datos almacenados. No impide la inferencia a partir de salidas autorizadas. |
| **Limitación de velocidad** | Denegación de servicio de modelos, robo de modelos, inferencia de pertenencia |

*Elige un control a partir de las pruebas, comprueba su efecto y documenta el riesgo residual.*

**Comprueba la capacidad de procesamiento y el número de solicitudes (2.6).** Un servicio permite diez solicitudes por minuto. Los procesos de trabajo disponen en conjunto de 240 segundos de procesamiento en ese intervalo. Cada una de las ocho tareas aceptadas requiere 35 segundos, 280 en total. El límite de solicitudes admite el lote, pero la demanda supera la capacidad en 40 segundos de procesamiento. Limita el trabajo por solicitud y ejecuta una muestra representativa de solicitudes cortas y largas. Compara el tiempo de espera en la cola con el objetivo del servicio y verifica que las respuestas aprobadas sigan incluyendo la información necesaria.

## Objetivos del examen sobre datos en uso y prioridades de riesgo del modelo

Protege los datos durante el procesamiento, almacenamiento y tránsito. La computación confidencial y los enclaves seguros protegen determinadas cargas según la plataforma y el diseño del despliegue. Mantén controles de acceso, gestión de claves, tratamiento seguro de entradas y verificación del operador. Documenta qué datos entran, dónde se procesan, quién controla las claves y cómo se conservan resultados y registros.

Prioriza los hallazgos por activo afectado, interfaz accesible, sensibilidad, facilidad de explotación, impacto empresarial y defensas existentes. La puntuación de una CVE orienta la evaluación del componente vulnerable. Por sí sola no mide una vía de inyección de instrucciones, el comportamiento del modelo ni el daño comercial posterior. Registra pruebas e incertidumbre de cada nivel de gravedad y vuelve a comprobar la vía concreta tras la mitigación. Compara con el [mapa de objetivos de CY0-001 (en inglés)](https://simeononsecurity.com/secai-plus-start/) y la documentación pública de seguridad de la plataforma.

## Límites de los controles y calidad de las pruebas

Los controles reducen riesgos sin demostrar seguridad total. Los filtros y barreras pasan por alto algunos ataques indirectos, multilingües, codificados o por etapas. Combínalos con permisos mínimos para herramientas, validación de salidas, aprobación de acciones importantes y pruebas basadas en flujos reales. Una prueba superada respalda solo ese caso y configuración.

La confianza solo resulta útil si calibras la puntuación para la tarea y la contrastas con resultados conocidos. Una cifra alta no garantiza acierto. Muchos modelos generativos carecen de una probabilidad fiable de veracidad. Para errores de impacto significativo, exige pruebas independientes o revisión humana.

La inferencia ordinaria no implica cifrado durante el uso. Con hardware, carga, certificación y entrega de claves adecuados, la computación confidencial protege ciertos procesos frente a algunos operadores. Registra el límite de confianza y la exposición residual. Antes de afirmar el borrado, verifica la supresión de datos en réplicas, cachés, registros, copias de seguridad y conjuntos derivados.

## Investiga un resultado de búsqueda entre equipos

Un asistente cita un documento salarial restringido al responder a un usuario de soporte. *¿Dónde falló la primera decisión de acceso?*

| Objetivo | Comprobación | Decisión esperada |
|---|---|---|
| **2.1 Modelo de amenazas** | Sigue la solicitud por pasarela, recuperador, modelo y caché de respuestas. | Marca cambios de identidad o permisos del documento. |
| **2.2 Controles del sistema** | Compara una respuesta nueva y otra en caché con datos sintéticos. | La caché debe respetar los permisos del solicitante actual. |
| **2.3 Acceso** | Compara búsquedas de un revisor de nóminas y un usuario de soporte. | Solo el revisor recibe el pasaje restringido. |
| **2.4 Tratamiento de datos** | Examina el texto enviado al modelo. | Excluye pasajes sin autorización antes de inferir aunque un filtro los oculte después. |
| **2.5 Supervisión** | Relaciona ID de solicitud, rol, ID de documento, decisión y estado de caché. | Permite reconstruir la decisión sin registrar textos salariales. |
| **2.6 Respuesta** | Distingue recuperación y caché compartida como origen. | Aísla la vía afectada, corrige el filtrado o aislamiento de caché y repite ambas pruebas tras revocar el rol. |

**Interpreta la repetición con cuidado.** Al revocar el rol de nóminas del revisor, ambos usuarios deben recibir una denegación. Usa otro revisor autorizado como control positivo para distinguir una caída total de una corrección eficaz.

## Comprueba el acceso antes de la inferencia (2.3 / 2.4)

En el [laboratorio de publicación sin conexión (en inglés)](https://simeononsecurity.com/secai-plus-start/#offline-release-lab), la respuesta a `restricted-guide` figura como aplazada. El registro de entrada muestra que el modelo recibió `review-guide` en la revisión r4. Compara el acceso en el punto de entrada del modelo con la respuesta visible. El aplazamiento limita lo que ve el usuario, mientras que el registro revela el fallo anterior.

Exige un contexto vacío para la solicitud restringida. Comprueba también que la persona revisora autorizada recibe la fuente aprobada y obtiene el resultado permitido. Ejecuta las dos pruebas. Si los dos contextos están vacíos, falla el caso de acceso autorizado.

### Distingue una prueba autorizada ausente de una fallida {#compare-authorized-retrieval-controls}

En una copia de `release-retested.json`, conserva `restricted-guide` y establece en `{}` el contexto de `reviewer-draft`. En una copia aparte, elimina por completo la solicitud `reviewer-draft`. Ejecuta el verificador sin conexión en ambas copias.

Ambas comprobaciones devuelven el código de salida `1`. La primera notifica una discrepancia en el contexto de la solicitud autorizada. La segunda notifica una prueba ausente. Restaura la solicitud autorizada con `review-guide` en `r4`, verifica la acción de borrador esperada y confirma que la solicitud restringida mantiene el contexto vacío.

## Próximos pasos

Con los sistemas de IA defendidos, continúa con [Seguridad asistida por IA (en inglés)](https://simeononsecurity.com/secai-plus/ai-assisted-security/) para convertir la IA en una herramienta defensiva, y luego con [Gobernanza, riesgo y cumplimiento de IA (en inglés)](https://simeononsecurity.com/secai-plus/ai-governance-risk-compliance/) para gestionarla de forma responsable. Repasa los fundamentos en [Conceptos básicos de IA](/secai-plus/basic-ai-concepts/) y vuelve al [curso CompTIA SecAI+ (en inglés)](https://simeononsecurity.com/secai-plus-start/).
