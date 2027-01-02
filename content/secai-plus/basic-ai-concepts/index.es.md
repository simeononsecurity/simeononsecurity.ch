---
title: "CompTIA SecAI+ CY0-001: Fundamentos de IA y verificación de procedencia"
date: 2025-01-01
lastmod: 2027-01-01
toc: true
draft: false
description: "Verifica las revisiones de las fuentes recuperadas y qué acredita un registro de procedencia firmado para un vídeo."
genre: ["Curso CompTIA SecAI+", "Conceptos de IA", "Aprendizaje automático", "Aprendizaje profundo", "Modelos de lenguaje grandes", "IA generativa", "Gestión de datos", "Seguridad de IA", "CY0-001", "Inteligencia artificial"]
tags: ["CompTIA SecAI+", "CY0-001", "aprendizaje automático", "aprendizaje profundo", "transformadores", "IA generativa", "modelos de lenguaje grandes", "modelos de lenguaje pequeños", "ingeniería de prompts", "prompts de sistema", "ajuste fino", "cuantización", "poda", "generación aumentada por recuperación", "representaciones vectoriales", "almacenamiento vectorial", "linaje de datos", "procedencia de datos", "integridad de datos", "ciclo de vida de la IA", "humano en el bucle", "fundamentos de IA"]
cover: "/img/cover/futuristic-data-center-cloud-computing-illustration.webp"
coverAlt: "Un centro de datos futurista lleno de hileras de bastidores de servidores luminosos y pantallas holográficas, sobre un fondo oscuro con acentos vibrantes en azul y verde."
coverCaption: "Domina los fundamentos de IA que hay detrás del examen CY0-001"
---

[Haz clic aquí para volver a la página del curso CompTIA SecAI+ (en inglés)](https://simeononsecurity.com/secai-plus-start/)

**Los conceptos básicos de IA relacionados con la ciberseguridad** representan el **17 %** del examen **CompTIA SecAI+ (CY0-001)**. Este dominio construye el vocabulario compartido que necesitas antes de poder proteger la IA o usarla para defender una red. *No puedes proteger un sistema que no entiendes, así que domina estos términos primero. Todos los dominios posteriores los dan por sentados.*

La IA no es magia. Es estadística, datos y capacidad de cálculo trabajando juntos. Una vez que ves cómo aprenden los modelos, cómo los prompts los guían, cómo la calidad de los datos moldea su comportamiento y cómo un modelo recorre su ciclo de vida, los riesgos de seguridad se vuelven evidentes y las defensas tienen sentido. Este dominio tiene tres objetivos: comparar tipos y técnicas de IA, explicar la seguridad de datos para la IA y explicar la seguridad a lo largo del ciclo de vida de la IA.

## Fundamentos de IA y aprendizaje automático

El campo se organiza en capas. Cada capa interna es un enfoque más específico para construir sistemas que imitan el razonamiento humano.

| Término | Qué significa |
|------|---------------|
| **Inteligencia artificial (IA)** | Cualquier sistema que imita el razonamiento o la toma de decisiones humana |
| **Aprendizaje automático (ML)** | Sistemas que aprenden patrones a partir de datos en lugar de seguir reglas explícitas |
| **Aprendizaje profundo** | Aprendizaje automático que usa redes neuronales de muchas capas para modelar patrones complejos |
| **IA generativa** | IA que crea contenido nuevo, como texto, imágenes, audio o código |
| **Aprendizaje estadístico** | Obtener inferencias a partir de datos con métodos estadísticos en lugar de lógica escrita a mano |

*El aprendizaje estadístico sustenta todo el aprendizaje automático. Cuando veas una pregunta sobre cómo "aprende" un modelo, la respuesta casi siempre es la extracción de patrones a partir de datos, no reglas programadas.*

## Arquitecturas clave de modelos

Unos pocos diseños específicos impulsan la IA moderna, y el examen espera que sepas distinguirlos.

- Un **transformador** es la arquitectura de red neuronal que hay detrás de los modelos de lenguaje modernos. Usa un mecanismo de atención para ponderar cómo se relacionan entre sí las partes de la entrada, lo que le permite manejar bien contextos largos.
- Una **red generativa antagónica (GAN)** empareja dos redes que compiten. Un generador crea datos falsos y un discriminador los juzga, y el generador mejora hasta que el discriminador ya no puede distinguir su salida de los datos reales.
- El **procesamiento de lenguaje natural (PLN)** es el conjunto de técnicas que permiten a las máquinas entender, interpretar y producir lenguaje humano.
- Un **modelo de lenguaje grande (LLM)** es un modelo de PLN entrenado con enormes corpus de texto para generar y razonar sobre el lenguaje.
- Un **modelo de lenguaje pequeño (SLM)** es un modelo compacto ajustado para la eficiencia y el uso en el dispositivo, donde importan el costo, la latencia y la privacidad.

*Las GAN son el motor detrás de los deepfakes, que reaparecen en el Dominio 3. Recuerda el emparejamiento generador frente a discriminador.*

## Técnicas de entrenamiento de modelos

Cómo aprende un modelo determina qué datos necesita y dónde puede fallar.

| Método | Cómo entrena |
|--------|---------------|
| **Aprendizaje supervisado** | Aprende de pares de entrada y salida etiquetados |
| **Aprendizaje no supervisado** | Encuentra estructura y agrupaciones en datos sin etiquetar |
| **Aprendizaje por refuerzo** | Aprende de recompensas y penalizaciones mientras interactúa con un entorno |
| **Aprendizaje federado** | Entrena localmente y comparte actualizaciones del modelo para agregarlas en lugar de agrupar de forma rutinaria registros de entrenamiento sin procesar |

El aprendizaje federado reduce las transferencias rutinarias de datos sin procesar, pero no garantiza la privacidad. Las actualizaciones del modelo y el modelo entrenado podrían revelar información sobre los participantes. Evalúa el flujo de datos, aplica protecciones adecuadas como la agregación segura cuando sea necesario y prueba el riesgo de privacidad. Consulta el [análisis de NIST sobre ataques a la privacidad en el aprendizaje federado](https://www.nist.gov/blogs/cybersecurity-insights/privacy-attacks-federated-learning).

Después de la ejecución de entrenamiento base, adaptas y reduces el modelo para producción:

- El **ajuste fino** añade entrenamiento adicional para adaptar un modelo preentrenado a una tarea o dominio específico.
- La **poda** elimina pesos innecesarios para reducir un modelo sin una pérdida importante de precisión.
- La **cuantización** reduce la precisión numérica de los pesos para ahorrar memoria y ejecutarse más rápido.
- La **validación de modelos** prueba un modelo entrenado con datos reservados para confirmar que generaliza en lugar de memorizar.
- Una **época** es una pasada completa de todo el conjunto de datos de entrenamiento por el modelo.

### Compara un modelo más pequeño con uno de referencia

Un equipo quiere clasificar incidencias más rápido. La **poda** elimina ciertos parámetros o estructuras. La **cuantización** reduce la precisión numérica. Mide ambas técnicas en el equipo de destino. Ninguna garantiza mayor velocidad ni conserva necesariamente la exactitud en clases raras.

Para el **objetivo 1.1**, compara ambos modelos con los mismos casos reservados. Si el de referencia detecta 19 de 20 incidencias urgentes y el pequeño detecta 15, la sensibilidad baja del 95 % al 75 %. *Si exiges una sensibilidad mínima del 90 % para incidencias urgentes, descarta el modelo pequeño aunque mejore la exactitud global.*

## Ingeniería de prompts

Guías el comportamiento de un modelo mediante los prompts y roles que le das, sin reentrenarlo.

- Un **prompt de sistema** establece el rol, las reglas y las restricciones del modelo antes de que llegue cualquier entrada del usuario.
- Un **prompt de usuario** es la entrada que proporciona una persona durante la conversación.
- Un **rol de sistema** asigna la persona o función que el modelo debe adoptar, como un revisor de seguridad estricto o un tutor servicial.
- Una **plantilla de prompt** es una estructura reutilizable y parametrizada para obtener entradas y salidas coherentes. No es una frontera de autorización.

El número de ejemplos que incluyes en el prompt también moldea la respuesta:

| Técnica | Ejemplos proporcionados |
|-----------|----------------|
| **Prompting de cero ejemplos** | Ninguno, el modelo se apoya en su entrenamiento previo |
| **Prompting de un ejemplo** | Un único ejemplo a seguir |
| **Prompting de varios ejemplos** | Varios ejemplos para establecer el patrón |

Las plantillas de prompt y los prompts de sistema guían el comportamiento. Aplica los permisos de acceso y de herramientas fuera del modelo. Prueba las entradas no confiables en busca de anulación de instrucciones.

### Comprueba qué copia el modelo de los ejemplos (objetivo 1.1)

El resumen de un ticket requiere el campo `owner`. La instrucción del sistema pide `unknown` si el ticket no indica un responsable. Usa el mismo modelo, la misma regla y el mismo ticket inédito en cada comparación. Entre las respuestas dadas, el prompt sin ejemplos devuelve `unknown`. Con un ejemplo el modelo copia `NetOps` aunque el ticket carece de responsable. Con dos ejemplos, uno con responsable y otro sin él, devuelve `unknown` para este registro. Da por correctas la primera y la tercera respuesta. Prueba tickets nuevos de ambos tipos antes de adoptar la plantilla.

## Procesamiento de datos para IA

Los modelos son tan buenos como sus datos, así que los gestionas y verificas en cada paso.

- La **limpieza de datos** corrige o elimina registros inexactos, incompletos y duplicados.
- La **verificación de datos** confirma que los datos son correctos y adecuados para el propósito antes del entrenamiento.
- El **linaje de datos** documenta el recorrido de los datos desde el origen a través de cada transformación.
- La **procedencia de datos** establece de dónde provienen originalmente los datos y cómo se produjeron.
- La **integridad de datos** asegura que los datos son exactos y no se han alterado a lo largo de su vida.
- El **aumento de datos** amplía un conjunto de datos creando copias modificadas de registros existentes.
- El **equilibrado de datos** ajusta las proporciones de las clases para que el modelo no esté sesgado hacia las clases mayoritarias.

*El linaje frente a la procedencia confunde a mucha gente. La procedencia es el origen, el linaje es el recorrido completo, incluidos todos los cambios del camino.*

**Evita fugas de datos entre conjuntos (1.2 y 1.3).** Agrupa los registros por incidente antes de separar entrenamiento, validación y prueba. Para esta comparación, aplica el aumento de datos y el equilibrado de clases solo al entrenamiento. Conserva frecuencias de clase realistas en la evaluación final. Si dos versiones de una incidencia quedan en conjuntos distintos, vuelve a agrupar y repite la evaluación.

## Tipos de datos

Los datos adoptan tres formas, y la forma determina cómo los almacenas y procesas.

| Tipo | Estructura | Ejemplo |
|------|-----------|---------|
| **Estructurados** | Esquema rígido de filas y columnas | Una tabla de base de datos relacional |
| **Semiestructurados** | Etiquetas o claves, pero sin esquema fijo | JSON, XML o archivos de registro |
| **No estructurados** | Sin modelo predefinido | Texto libre, imágenes, audio o vídeo |

## Fundamentación con RAG

Para mantener las salidas exactas y actualizadas, fundamentas un modelo en conocimiento externo confiable en lugar de depender solo de lo que memorizó durante el entrenamiento.

- La **generación aumentada por recuperación (RAG)** recupera documentos relevantes en el momento de la consulta y los entrega al modelo para que su respuesta se base en tus fuentes confiables.
- Los **embeddings** son representaciones vectoriales numéricas de los datos que capturan el significado, de modo que los elementos similares quedan cerca unos de otros en el espacio vectorial.
- El **almacenamiento vectorial** es una base de datos de embeddings que permite una búsqueda de similitud rápida para encontrar el contenido más relevante para una consulta.
- La **marca de agua** incrusta un marcador oculto y detectable para identificar contenido generado por IA o para tomar la huella de un modelo.

**¿Qué indica la ausencia de marca de agua (1.2)?** Un detector no encuentra la marca en una copia comprimida de un vídeo de formación. Anota «marca no detectada» y solicita el original y el registro de procedencia. Un generador ajeno al sistema de marcado y un fallo de detección darían el mismo resultado. [Guía del NIST sobre procedencia firmada](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-4.pdf) explica cómo afecta la edición a la detección.

*RAG reduce las alucinaciones al darle al modelo hechos que citar, pero los documentos recuperados se convierten en una nueva superficie de ataque. Los documentos de origen envenenados llegan directamente a la respuesta.*

### Comprueba qué acredita la procedencia firmada {#verify-signed-media-provenance}

Una persona revisora recibe dos copias de un vídeo de entrenamiento sintético. En la copia A, el validador confirma que el registro de procedencia firmado corresponde al archivo y que el firmante figura en la lista de publicadores autorizados. El registro describe una escena escenificada. La copia B es una carga comprimida aparte y no tiene un registro de procedencia disponible.

Para A, documenta la vinculación verificada, el firmante autorizado y la escena escenificada que declara el registro. Para B, deja la procedencia sin verificar y solicita el original o una relación documentada con la versión aprobada. Exige evidencia independiente antes de considerar cualquiera de los dos vídeos una prueba de un hecho real. [Guía del NIST sobre procedencia firmada](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-4.pdf)

## El ciclo de vida seguro de la IA

La seguridad no es un paso que añades al final. La integras en cada etapa del ciclo de vida de desarrollo del modelo, desde la primera pregunta de negocio hasta el mantenimiento continuo.

| Etapa | Qué ocurre | Enfoque de seguridad |
|-------|--------------|----------------|
| **Caso de uso de negocio** | Define el problema y confirma que encaja con necesidades reales | Alinea el proyecto con los objetivos corporativos antes de gastar |
| **Recopilación de datos** | Reúne los datos con los que aprenderá el modelo | Verifica la confiabilidad y autenticidad de cada fuente |
| **Preparación de datos** | Limpia, etiqueta, equilibra y transforma los datos | Protege la integridad y elimina los campos sensibles de forma temprana |
| **Desarrollo o selección del modelo** | Construye o elige el modelo | Examina los modelos y bibliotecas de terceros en busca de riesgos de cadena de suministro |
| **Evaluación del modelo** | Mide la precisión, el sesgo y la robustez | Prueba con entradas adversarias, no solo con datos limpios |
| **Despliegue** | Publica el modelo en producción | Aplica controles de acceso, barreras de protección y cifrado |
| **Validación** | Confirma que el modelo desplegado se comporta como se espera | Comprueba que generaliza y cumple los requisitos en producción |
| **Monitoreo y mantenimiento** | Vigila el modelo en vivo a lo largo del tiempo | Detecta deriva, abuso, picos de costo y precisión degradada |
| **Comentarios e iteración** | Devuelve los resultados del mundo real a la mejora | Protege el bucle de comentarios contra el envenenamiento y la desviación |

*El examen plantea muchas preguntas como "¿en qué etapa debería aplicarse este control?". Ancla cada control a su etapa del ciclo de vida en lugar de memorizar controles de forma aislada.*

Cuando eliges tus fuentes de datos, dos cualidades importan sobre todo:

- La **confiabilidad** significa que la fuente es fiable y está libre de registros maliciosos o de baja calidad.
- La **autenticidad** significa que los datos son genuinos y no se han falsificado ni manipulado en tránsito.

## Diseño de IA centrado en las personas

La IA responsable mantiene a las personas en control de las decisiones trascendentales. Los objetivos enumeran tres niveles de participación humana.

- El **humano en el bucle** sitúa a una persona dentro del camino de decisión para revisar o aprobar salidas específicas de IA antes de que surtan efecto.
- La **supervisión humana** es la vigilancia más amplia y continua del comportamiento y los resultados generales del sistema.
- La **validación humana** hace que una persona confirme que la salida de un modelo es correcta antes de confiar en ella o actuar en consecuencia.

*Usa el humano en el bucle cuando una decisión individual necesita aprobación, y la supervisión humana cuando gobiernas el sistema en su conjunto. La distinción aparece tanto en este dominio como en el Dominio 4.*

## Interpreta los resultados de la IA sin exagerar

Los conceptos se solapan y no forman una jerarquía estricta. El aprendizaje estadístico abarca numerosos métodos y suele incluir el aprendizaje automático. La IA generativa designa una familia de tareas. Los transformadores y las GAN son arquitecturas. Un sistema generativo puede prescindir de ambas.

Un LLM genera una continuación probable a partir de la entrada y los parámetros aprendidos. La fluidez no demuestra razonamiento correcto, datos actuales ni acceso a una fuente autorizada. Contrasta la respuesta con la tarea, las pruebas y el impacto antes de confiar en ella. El prompt o rol modifica las instrucciones sin imponer permisos ni confidencialidad.

RAG añade material recuperado al contexto sin garantizar datos correctos ni citas. Comprueba quién controla la fuente, su vigencia, los permisos y la calidad de la recuperación. Trata el texto como entrada no fiable por posibles instrucciones maliciosas o datos manipulados. Comprueba la autorización al recuperar documentos y exige referencias a pasajes concretos cuando necesites pruebas.

La validación con datos reservados mide la generalización antes del lanzamiento. En producción, verifica si la configuración corresponde al modelo aprobado, si cambia el comportamiento y si los usuarios logran generar respuestas inseguras. Documenta la partición de datos, las condiciones de prueba y el umbral de aceptación para delimitar el resultado.

## Matices sobre ultrafalsificaciones y formatos estructurados (objetivos 1.1 y 1.2)

Las redes generativas antagónicas (GAN) producen contenido sintético y ultrafalsificaciones. Los modelos de difusión y otros modelos generativos también crean o modifican contenido. La familia del modelo aporta contexto sin demostrar la autenticidad de una imagen, voz o grabación de vídeo.

JSON y XML admiten esquemas y validación sin exigir un esquema universal. JSON Schema y XML Schema permiten imponer estructura, tipos y restricciones por aplicación. Valida con el esquema esperado por el sistema receptor y conserva de forma segura las entradas inesperadas o mal formadas para analizarlas.

## Verifica la versión de la fuente recuperada (1.2)

En el [laboratorio de publicación sin conexión (en inglés)](https://simeononsecurity.com/secai-plus-start/#offline-release-lab), compara la solicitud `public-guide` con el inventario de documentos aprobados. La respuesta parece plausible, pero el modelo recibió la revisión r2 de la guía de soporte. La política exige la r3.

Anota la solicitud, el identificador del documento y las revisiones observada y aprobada. Pide a la persona responsable de la recuperación que confirme qué versión recibió el modelo. El identificador distingue el documento y la revisión distingue la copia. En la repetición de la prueba, espera `support-guide` en la revisión r3 y una respuesta por la vía autorizada.

## Próximos pasos

Con los fundamentos establecidos, continúa con [Proteger los sistemas de IA](/secai-plus/securing-ai-systems/) para defender los modelos frente a ataques adversarios, y luego con [Seguridad asistida por IA (en inglés)](https://simeononsecurity.com/secai-plus/ai-assisted-security/) para poner la IA a trabajar en la defensa. Vuelve al [curso CompTIA SecAI+ (en inglés)](https://simeononsecurity.com/secai-plus-start/) y revisa los [consejos para aprobar los exámenes CompTIA](/articles/tips-and-tricks-for-passing-comptia-exams/).
