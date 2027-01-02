---
title: "Lección 2: Ollama, vLLM, llama.cpp y Strata: cómo elegir un backend de inferencia local en 2026"
date: 2026-10-21
lastmod: 2027-01-02
toc: true
draft: false
description: "Compara Ollama, vLLM, llama.cpp y Strata como backend de inferencia detrás de un broker compatible con OpenAI. Ciclo de carga, comprobaciones de estado, multi-GPU y una tabla de decisión para 2026."
genre: ["IA local", "IA autohospedada", "Herramientas para desarrolladores", "Infraestructura de IA"]
tags: ["comparación entre Ollama y vLLM", "comparación entre llama.cpp y Ollama", "comparación entre vLLM y llama.cpp", "motor de inferencia strata", "backend de inferencia local", "backend compatible con openai", "backend de broker de ia", "llm autohospedado", "entorno de ejecución de llm local", "ciclo de carga de modelos", "keep_alive ollama", "paralelismo de tensores vllm", "división de tensores llama.cpp", "n-gpu-layers", "cuantización gguf", "awq gptq fp8", "cuantización de caché kv", "estado de llama-server", "comprobación de estado sin carga", "api ps ollama", "broker independiente del backend", "enrutamiento pegajoso", "descarga por inactividad", "inferencia multi gpu", "descarga de mezcla de expertos", "qwen3.8", "16gb vram", "agente de programación local", "hermes agent", "flujo de trabajo agéntico con broker"]
cover: "/img/cover/ollama-vllm-llamacpp-strata-backend-comparison-2026.webp"
coverAlt: "Una ilustración que compara cuatro backends de inferencia local que alimentan un único broker compatible con OpenAI sobre un fondo oscuro."
coverCaption: ""
archive-tags: ["llama.cpp vs ollama", "ollama vs vllm", "vllm vs llama.cpp"]
---
[Volver al curso de Hermes Agent e IA local (en inglés)](https://simeononsecurity.com/hermes-local-ai-broker-course-start/)

**El backend es el entorno de ejecución que carga los pesos de tu modelo y responde con tokens.** En una configuración con broker, tus agentes nunca hablan directamente con él. Llegan a un broker compatible con OpenAI, y el broker reenvía cada solicitud a uno de varios backends en un host con GPU. Esta página compara los cuatro backends que vale la pena ejecutar ahí en 2026: **Ollama**, **vLLM**, **llama.cpp** y **Strata**.

**La pregunta que se responde aquí es concreta.** No "qué entorno de ejecución es el mejor" en abstracto, sino "qué entorno de ejecución va detrás de mi broker para una GPU y una carga de trabajo dadas". La fecha de evaluación es el 21 de octubre de 2026, frente a la documentación de los entornos de ejecución verificada el 20 de octubre de 2026. El dimensionamiento del hardware está en guías separadas, enlazadas abajo. Este artículo se queda en la capa de backend.

## Puntos clave

- **Ollama es el único backend que el broker nunca lanza.** Carga de forma diferida por solicitud y descarga con `keep_alive`, y es el único con una vista real de residencia sin carga.
- **vLLM sirve la superficie de OpenAI más amplia y el mayor rendimiento concurrente**, a cambio de una carga lenta al iniciar el proceso y de configurar el paralelismo de tensores.
- **llama.cpp ofrece la mayor flexibilidad con GGUF en hardware limitado**, con descarga de GPU por capas, divisiones fraccionarias y cuantización de la caché KV.
- **Strata apunta a un modelo de mezcla de expertos mucho más grande que la GPU**, y mantiene los expertos activos en la tarjeta y el resto en la RAM del sistema.
- **El broker, no el backend, suele ser dueño del ciclo de vida del proceso** en vLLM, llama.cpp y Strata, así que liberar por inactividad significa que el broker detiene el proceso.

**Requisitos previos:** un host con GPU, un broker compatible con OpenAI en funcionamiento delante de él y familiaridad con la ejecución de un modelo local. Lee primero las guías de hardware si no has dimensionado la VRAM para tu modelo objetivo.

**Tiempo y dificultad:** intermedio. Leer y elegir un backend lleva unos quince minutos. Instalar y ajustar el entorno de ejecución elegido lleva más tiempo y depende del tamaño del modelo.

## Dónde se ejecuta la inferencia {#dónde-se-sitúa-el-backend}

Este artículo forma parte de la serie **Hermes Agent e IA local: un flujo de trabajo agéntico con broker**. El apilamiento va en una sola dirección:

- **Los agentes** envían solicitudes de chat al estilo de OpenAI.
- **Un borde privado de Tailscale** transporta esas solicitudes dentro de tu tailnet. El patrón de borde público queda fuera de alcance aquí.
- **Un broker compatible con OpenAI** autentica, enruta por nombre de modelo y gestiona los procesos de los backends.
- **Los backends** cargan los pesos y generan tokens. Este artículo cubre los backends.

El broker expone un endpoint y un espacio de nombres de modelos. Detrás, cada backend se comporta distinto cuando se le pide cargar, descargar, informar su estado, repartirse entre GPU y servir la superficie de OpenAI. Esas diferencias deciden qué entorno de ejecución fijas a qué modelo.

______

## Los cuatro motores de inferencia {#los-cuatro-backends-de-un-vistazo}

**Elige el backend por el formato del modelo y las necesidades del ciclo de vida, no por lealtad a una marca.** Cada uno es compatible con OpenAI en la ruta del broker, así que el agente ve la misma API sin importar cuál se ejecute debajo.

| Backend | Papel detrás del broker |
|---|---|
| **Ollama** | Sin gestión de procesos por parte del broker, carga diferida y descarga por inactividad nativas, almacén de modelos GGUF |
| **vLLM** | Máximo rendimiento concurrente y la superficie de OpenAI más amplia en un solo modelo |
| **llama.cpp** | Flexibilidad con GGUF en hardware limitado o mixto, descarga de GPU de grano fino |
| **Strata** | Un modelo de mezcla de expertos mucho más grande que la GPU, con descarga a la RAM del sistema |

*Para la mayoría de configuraciones de agente de un solo usuario en una GPU de consumo, Ollama o llama.cpp son el punto de partida. Recurre a vLLM cuando importe la concurrencia y a Strata cuando el modelo sea mucho más grande que la tarjeta.*

## Cómo gestiona los motores el servicio intermediario {#cómo-el-broker-maneja-cada-backend}

**El ciclo de vida de carga es la primera diferencia real.** Ollama gestiona su propia residencia de modelos. Los otros tres cargan un modelo al iniciar el proceso, así que un broker los levanta en la primera solicitud y los baja cuando están inactivos.

| Backend | Carga del modelo y ciclo de vida |
|---|---|
| **Ollama** | Carga diferida nativa en la primera solicitud. El broker nunca lo lanza. La descarga ocurre con `keep_alive` |
| **vLLM** | Carga un modelo al iniciar el proceso. El broker inicia el proceso en la primera solicitud y lo detiene cuando está inactivo |
| **llama.cpp** | Carga un GGUF al iniciar el proceso. El broker inicia y detiene el proceso `llama-server` |
| **Strata** | Carga al iniciar el proceso. El broker gestiona el inicio y la parada. El comportamiento de inactividad nativo no está documentado |

La carga diferida de Ollama sigue la [API de Ollama](https://github.com/ollama/ollama/blob/main/docs/api.md), donde `keep_alive` vale `5m` por defecto y un valor de `0` descarga el modelo de inmediato. El broker maneja esto de forma nativa en lugar de matar un proceso. Para vLLM, llama.cpp y Strata, "descarga por inactividad" significa que el broker detiene el proceso hijo en su barrido de inactividad y libera la VRAM que el proceso ocupaba.

**Una advertencia sobre el comportamiento de inactividad de vLLM.** vLLM expone endpoints nativos de modo de suspensión para liberar y recargar la memoria del motor sin un reinicio completo. Un broker que detiene el proceso no usa esos endpoints. Limita cualquier afirmación de que "la inactividad libera VRAM" en vLLM al comportamiento de parada del proceso, a menos que tu broker maneje el modo de suspensión.

______

## Comprobaciones de estado sin carga

**Una sonda de estado debe decirte que un modelo está vivo sin forzar una carga en frío.** Solo Ollama ofrece una sonda desacoplada de la carga. Los entornos de ejecución gestionados por el broker se comprueban en cuanto a actividad mientras su proceso se ejecuta, y un backend descargado informa que no está cargado en lugar de lanzarse para responder a un ping.

| Backend | Sonda de actividad sin cargar un modelo |
|---|---|
| **Ollama** | `GET /api/tags` enumera los modelos sin cargarlos. La residencia se muestra con `GET /api/ps` |
| **vLLM** | `GET /health` mientras el proceso se ejecuta. Si está descargado, se muestra como no cargado, sin lanzarlo |
| **llama.cpp** | `GET /health` devuelve 503 durante la carga y 200 cuando está listo. Solo se comprueba mientras se ejecuta |
| **Strata** | Una ruta de estado predeterminada responde 200 mientras el proceso propiedad del broker se ejecuta |

El `GET /api/ps` de Ollama es lo más destacado. Informa qué está residente en VRAM y RAM en ese momento, una vista que los otros tres no ofrecen sin cargar.

**Trata `/health` de llama.cpp como una compuerta de disponibilidad, no como un ping puro de actividad.** Su [README del servidor](https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md) documenta una respuesta 503 que informa "Loading model" durante la carga de pesos y una respuesta 200 que informa `{"status":"ok"}` cuando está listo. Ten en cuenta la ventana de 503 cuando ajustes los tiempos de espera de disponibilidad.

Un par mínimo de sondas se ve así. Ambos comandos no están probados y son ilustrativos, y el host y el puerto son marcadores de posición según la regla de redacción.

```bash
curl http://<backend-host>:<port>/api/tags
```

```bash
curl http://<backend-host>:<port>/health
```

Comportamiento documentado de `/health` de llama.cpp, del README del servidor consultado el 20 de octubre de 2026, no de una salida capturada:

```text
Cargando: HTTP 503, el cuerpo informa "Loading model"
Listo:    HTTP 200, el cuerpo informa {"status":"ok"}
```

## Control de varias GPU {#control-multi-gpu}

**Cada backend reparte un modelo entre tarjetas con un control diferente.** llama.cpp usa divisiones fraccionarias, vLLM usa un grado de paralelismo entero, Ollama define la colocación en el demonio y Strata mantiene la división específica del despliegue.

| Backend | Mecanismo multi-GPU |
|---|---|
| **Ollama** | Se define en el demonio con `CUDA_VISIBLE_DEVICES` y `OLLAMA_*`, no en el broker |
| **vLLM** | `--tensor-parallel-size` (entero) y `--pipeline-parallel-size`, además de `--gpu-memory-utilization` |
| **llama.cpp** | `--split-mode {layer,row,tensor}` con fracciones `--tensor-split` y descarga `--n-gpu-layers` |
| **Strata** | Dos o tres tarjetas del mismo fabricante comparten un modelo. Las marcas exactas de división dependen del despliegue |

La división práctica es esta. vLLM quiere GPU enteras y un grado de paralelismo, así que dos tarjetas significan `--tensor-parallel-size 2`. llama.cpp acepta fracciones mediante `--tensor-split` y descarga un número de capas elegido con `--n-gpu-layers`, lo que conviene a tarjetas desiguales o a una mezcla de tarjeta y CPU. La documentación pública de Strata indica que dos o tres tarjetas de un mismo fabricante comparten un modelo y no publica una marca de división al estilo del broker, así que trata su asignación multi-GPU como específica del despliegue en lugar de como una CLI confirmada.

______

## Interfaz según el protocolo de OpenAI {#superficie-compatible-con-openai}

**Los cuatro sirven `POST /v1/chat/completions` a través del broker**, con streaming y sin streaming, con el modelo ascendente fijado al id de modelo del entorno de ejecución. Más allá de este piso compartido, las superficies divergen.

| Backend | Endpoints expuestos |
|---|---|
| **Ollama** | `/v1/chat/completions` compatible con OpenAI, además de `/api/*` nativo. Chat y streaming |
| **vLLM** | La más amplia: `/v1/completions`, `/v1/chat/completions`, `/v1/responses`, `/v1/embeddings`, `/v1/models`, `/v1/messages` de Anthropic |
| **llama.cpp** | Chat, completions y embeddings de OpenAI, `/v1/messages` de Anthropic, una ruta de reranking y JSON restringido a esquema |
| **Strata** | `/v1` compatible con OpenAI, `/v1/messages` de Anthropic y `/v1/responses` de OpenAI Responses |

**Un detalle de vLLM afecta al enrutamiento.** vLLM ignora el campo `user` de OpenAI, como se señala en la [referencia de servicio en línea de vLLM](https://docs.vllm.ai/en/latest/serving/online_serving/). Si dependes del enrutamiento de sesión pegajosa, manéjalo con la cabecera de sesión propia del broker en lugar del valor de `user`, ya que vLLM no respetará `user`.

**llama.cpp añade salida restringida a esquema.** Su servidor admite restricciones de gramática GBNF, así que fuerzas una estructura JSON válida en el backend. Ten en cuenta que la ruta nativa `/completion` no es compatible con OpenAI. Usa `/v1/completions` para los clientes de OpenAI.

## Cuantización y formato de pesos

**El formato del modelo decide qué backend consideras siquiera.** Tres de los cuatro viven en el mundo GGUF. vLLM es la excepción.

| Backend | Cuantización y formato de pesos |
|---|---|
| **Ollama** | Almacén de modelos GGUF, cuantización elegida por `model:tag`, como `q4_0` o `q8_0` |
| **vLLM** | Pesos en formato de Hugging Face, FP16 y BF16 además de AWQ, GPTQ y FP8, según la versión |
| **llama.cpp** | GGUF, F16 y cuantizado, con cuantización de caché KV seleccionable mediante `--cache-type-k` y `--cache-type-v` |
| **Strata** | GGUF, construido sobre llama.cpp y ggml, con variantes IQ3_S, Q2_0 e IQ2_XS |

*La compatibilidad de cuantización de vLLM depende de la versión. Fija cualquier afirmación sobre AWQ, GPTQ o FP8 a tu versión instalada de vLLM en lugar de suponer una matriz fija.*

## La realidad de la VRAM antes de comprometerte

**El tamaño del archivo de pesos es un piso, no un presupuesto.** El tamaño de un archivo GGUF en GB decimales te dice los pesos, no la memoria en ejecución. Añade la caché KV, que crece con la longitud del contexto, más los búferes del entorno de ejecución.

Para tener una idea de escala en un modelo de clase 27B, las tablas publicadas de archivos GGUF muestran un peso Qwen3.8 27B Q4_K_M de **17,44 GB** y un peso ISTA-DASLab GSQ-RCO IQ3_S de **11,8 GB**. Una tarjeta de 16 GiB contiene unos 17,18 mil millones de bytes, así que los pesos Q4_K_M no dejan espacio antes de la caché KV, mientras que IQ3_S sí. Estos son solo tamaños de pesos y no incluyen la memoria en ejecución.

No vuelvas a deducir aquí los presupuestos completos. Las guías de hardware ya hacen la aritmética:

- [¿Bastan 16 GB de VRAM para un LLM local?](/articles/is-16gb-vram-enough-local-llm/) para el caso de 16 GiB.
- [Guía de modelos, GPU y contexto para IA local](/articles/local-ai-model-gpu-context-guide/) para ajustar el tamaño del modelo a la tarjeta y al contexto.
- [Curso de servidor seguro de IA local (en inglés)](https://simeononsecurity.com/local-ai-secure-server-course-start/) para la compilación de extremo a extremo.

### Calcula el espacio restante

En el ejemplo de **11,8 GB**, divide 11,8 mil millones de bytes por 1.073.741.824 para obtener unos **10,99 GiB**. Al cargar todos esos datos en un dispositivo de 16 GiB, quedan unos **5,01 GiB** antes de otras asignaciones. Si la pantalla y otras tareas ya ocupan 2 GiB, quedan unos **3,01 GiB** para el contexto, los búferes de ejecución y el margen de reserva.

Compara el pico de uso durante la solicitud más larga que planeas ejecutar con la capacidad disponible. Una respuesta breve de chat no verifica la solicitud larga.

## Strata y el caso del modelo sobredimensionado

**Strata existe para un solo trabajo: ejecutar un modelo mucho más grande que la GPU.** El [proyecto Strata](https://github.com/Niko1221/Strata) ejecuta Qwen3.8-Flash-Next, un modelo de mezcla de expertos de 125 mil millones de parámetros, en un PC de juegos manteniendo los expertos usados con frecuencia en la tarjeta y el conjunto completo de expertos en la RAM del sistema. El proyecto tiene licencia MIT y está construido sobre llama.cpp y ggml.

Una ejecución publicada de terceros ilustra la división de memoria. En una RTX 4060 Ti con 16 GB de VRAM y 64 GB de RAM, la configuración reportada cargó 46,84 GiB de pesos de expertos y mantuvo 4431 expertos residentes en 8,45 GiB de memoria de GPU, usando IQ3_S con un contexto de 65 536. Esas cifras describen una ejecución reportada en un modelo de mezcla de expertos. No las generalices a un modelo denso de 7B o 27B. El [artículo sobre programación local con Strata y OpenCode](/articles/strata-opencode-local-coding-agent-16gb/) cubre esta configuración en detalle.

**Trata los detalles del ciclo de vida de Strata como gestionados por el broker.** Su documentación pública describe la aplicación en localhost y las superficies de OpenAI, Anthropic y Responses, pero no publica una ruta de estado al estilo del broker, un mecanismo de apagado por inactividad ni marcas exactas de multi-GPU. Deja que el broker sea dueño del inicio y la parada, y verifica cualquier comportamiento nativo de inactividad o de división contra tu versión instalada.

______

## Qué motor conviene para tu despliegue {#qué-backend-detrás-de-tu-broker}

**Ajusta el backend al formato del modelo, a la GPU y a la concurrencia que esperas.** Las reglas de abajo se corresponden directamente con las diferencias anteriores.

- **Elige Ollama cuando quieras cero gestión de procesos por parte del broker y descarga por inactividad nativa.** Es el único backend que el broker no lanza. Carga de forma diferida por solicitud, descarga con `keep_alive` y ofrece una vista real de residencia sin carga mediante `/api/ps`.
- **Elige vLLM cuando necesites rendimiento concurrente y la superficie de OpenAI más amplia en un solo modelo.** Espera una primera solicitud lenta mientras carga al inicio, dimensiona con holgura los tiempos de espera de disponibilidad y maneja el enrutamiento pegajoso con la cabecera de sesión del broker, ya que vLLM ignora `user`.
- **Elige llama.cpp cuando quieras flexibilidad con GGUF en hardware limitado o mixto.** Descarga por capas, divisiones fraccionarias de GPU, cuantización de caché KV, JSON restringido a GBNF y superficies tanto de OpenAI como de Anthropic. Recuerda la ventana de 503 en `/health` durante la carga.
- **Elige Strata cuando el objetivo sea un modelo de mezcla de expertos mucho más grande que la GPU.** Mantiene los expertos activos en la tarjeta y el resto en RAM. Deja que el broker gestione el proceso y trata los detalles de inactividad, estado y división como específicos del despliegue.

| Si quieres | Empieza con |
|---|---|
| **Cero supervisión de procesos y descarga nativa** | Ollama |
| **Alta concurrencia y la superficie de API más amplia** | vLLM |
| **Descarga de grano fino en una GPU pequeña o mixta** | llama.cpp |
| **Un modelo MoE de más de 100B en una tarjeta de consumo** | Strata |

## Pon cualquiera de ellos detrás de un grupo

**Cuando un nombre de modelo público necesita capacidad o conmutación por error, agrupa varios backends en un grupo del broker.** El enrutamiento pegajoso mantiene una conversación activa en un miembro del grupo por la localidad de la KV, y la conmutación por error reintenta otro miembro ante un error antes del primer byte de un flujo. La conmutación por error nunca cambia de modelo en silencio. Un miembro desaparecido se marca como fallido mediante la comprobación de estado sin carga, en lugar de lanzarse para responder.

Aquí es donde el broker se gana su lugar. El agente mantiene un endpoint y un nombre de modelo mientras la capa de backend escala, se vacía y se recupera por debajo.

## Próximos pasos

- Lee [Un endpoint para cada modelo: construir un broker de IA compatible con OpenAI (en inglés)](https://simeononsecurity.com/hermes-local-ai-broker-course/03-openai-compatible-broker/) para la capa que enruta a estos backends.
- Lee [Enrutamiento automático de IA local y en la nube en una sola mezcla (en inglés)](https://simeononsecurity.com/hermes-local-ai-broker-course/04-auto-routing-local-and-cloud/) para combinar backends locales con modelos alojados.
- Lee el maestro de la serie, [Hermes Agent e IA local: un flujo de trabajo agéntico con broker (en inglés)](https://simeononsecurity.com/hermes-local-ai-broker-course-start/), para la pila completa.
- Dimensiona tu hardware con la [Guía de modelos, GPU y contexto para IA local](/articles/local-ai-model-gpu-context-guide/) antes de comprometerte con un modelo.

Continúa con [Lección 3: el broker compatible con OpenAI (en inglés)](https://simeononsecurity.com/hermes-local-ai-broker-course/03-openai-compatible-broker/).
