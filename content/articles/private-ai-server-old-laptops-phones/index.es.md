---
title: "¿Qué portátiles, PC y teléfonos antiguos merece la pena usar para ejecutar IA de forma privada?"
date: 2026-11-28
lastmod: 2026-11-28
toc: true
draft: false
description: "Usa llama.cpp RPC para alojar un modelo entre dos ordenadores, compara las opciones de Ollama y mide la velocidad de procesamiento de la entrada, la memoria libre y la potencia eléctrica consumida en equipos que tengas de sobra."
genre: ["IA local", "Laboratorio doméstico"]
tags: ["inferencia local", "reutilización de hardware", "llama.cpp", "PhoneBorg", "Distributed Llama", "Raspberry Pi 5"]
cover: "/img/cover/private-ai-spare-device-roles.webp"
coverAlt: "Un teléfono envía una consulta de chat a un ordenador de sobremesa mientras un portátil se encarga de una tarea de transcripción independiente."
coverCaption: ""
---

**¿Un solo modelo entre dos ordenadores?** Ejecuta `llama-server` en el equipo que tiene el archivo del modelo y un nodo de trabajo de llama.cpp RPC en el otro. El nodo aloja parte del modelo y realiza cálculos con su propio hardware. Con la versión estándar de Ollama, un segundo servidor te permite enviarle una solicitud completa. Para elegir, pregúntate qué te falta: memoria para alojar un modelo, tiempo para procesar una entrada larga o capacidad para atender a un segundo usuario.

**Empieza por el ordenador más rápido que ya tengas.** Prueba una consulta real con un modelo local y luego decide qué problema resolvería un segundo dispositivo. Un portátil que tienes de sobra justifica su consumo si completa transcripciones mientras el ordenador de sobremesa se encarga del chat. Repartir un modelo entre los dos equipos tiene sentido si ninguno dispone de suficiente memoria utilizable y el modelo repartido sigue respondiendo con la rapidez que exige tu tarea. Un teléfono antiguo suele resultar útil como cliente.

## Comprueba qué cabe en un solo dispositivo

Tres teléfonos de 8 GB y un portátil de 16 GB suman **40 GB de RAM instalada**. Una aplicación que se ejecuta en el portátil solo tiene acceso a la memoria de ese equipo. El sistema operativo y los demás programas necesitan parte de esa memoria. El motor de inferencia necesita espacio para los pesos del modelo, los búferes temporales y una caché de claves y valores que guarda información sobre los tokens anteriores. Las conversaciones más largas y un mayor número de usuarios simultáneos aumentan esas necesidades. Aunque el archivo del modelo sea más pequeño que la RAM instalada, prueba a cargarlo con la longitud de contexto que piensas usar. [Tamaño del modelo, contexto y memoria](/articles/local-ai-model-gpu-context-guide/)

| Hardware que ya tienes | Primera tarea que conviene probar |
|---|---|
| **PC de oficina o portátil antiguo** | Carga en local un modelo cuantizado pequeño. Cronometra cuánto tarda en resumir un documento que usas habitualmente. |
| **Ordenador de sobremesa para juegos** | Comprueba si el motor de inferencia instalado reconoce la GPU. Vigila la memoria de la GPU y la RAM del sistema mientras se carga el modelo. |
| **Teléfono que tienes de sobra** | Usa el navegador como cliente de chat o ejecuta una tarea pequeña sin conexión. Comprueba el estado de la batería antes de dejar el dispositivo enchufado. |
| **Segundo ordenador con recursos suficientes** | Asígnale una tarea propia, como transcribir, generar vectores de representación para búsquedas o ejecutar una segunda copia del modelo de chat. |

La cuantización almacena los pesos con menor precisión para reducir la memoria que ocupan. Un modelo de mezcla de expertos usa para cada token los pesos de un subconjunto de expertos, pero el motor de inferencia sigue necesitando acceso a los demás. Descargar parte del trabajo en la CPU o cargar datos desde el almacenamiento reduce la memoria necesaria en la GPU a cambio de aumentar el tiempo de transferencia. Prueba el archivo exacto del modelo, la compilación del motor de inferencia y el tamaño de contexto que piensas usar antes de comprar un adaptador, un conmutador de red o una GPU. [Inferencia y backends de hardware de llama.cpp](https://github.com/ggml-org/llama.cpp)

### ¿Cuánta memoria adicional aportaría un segundo equipo?

Toma **Qwen2.5-14B-Instruct** como ejemplo para calcular cuánta memoria hace falta. Su archivo GGUF en Q4_K_M ocupa 8,99 GB en disco, unos 8,37 GiB. Una GPU de 8 GiB se queda corta solo con el tamaño del archivo. Empieza por medir por separado la VRAM libre y la RAM libre del sistema en cada equipo. En un dispositivo con memoria unificada, la CPU y la GPU comparten la misma memoria. Si cuentas ambas, duplicas la capacidad aparente. [Tamaños de los archivos cuantizados](https://huggingface.co/bartowski/Qwen2.5-14B-Instruct-GGUF)

La longitud del contexto cambia la memoria necesaria. Este modelo tiene 48 capas, ocho cabezas de claves y valores y 128 valores por cabeza (5120 dimensiones ocultas divididas entre 40 cabezas de atención). Con claves y valores de 16 bits, la caché ocupa unos **192 KiB** por token: dos matrices × 48 capas × ocho cabezas × 128 valores × dos bytes. Para una sola secuencia, 2048 tokens necesitan unos 0,375 GiB de caché. Con 8192 tokens, la caché necesita 1,5 GiB. Si sumas el tamaño del archivo, obtienes estimaciones de **8,75 GiB y 9,87 GiB**, sin contar los búferes de cálculo, las asignaciones de memoria ni el sistema operativo. El cálculo cambia con otros modelos y formatos de caché. [Configuración del modelo Qwen](https://huggingface.co/Qwen/Qwen2.5-14B-Instruct/blob/main/config.json)

Con 6 GiB libres en la GPU del equipo de sobremesa y 4 GiB libres en el nodo de trabajo, solo quedan unos 0,13 GiB de margen en el ejemplo con el contexto más largo. Prueba un contexto más corto o coloca algunas capas en la RAM del equipo anfitrión y vuelve a medir. Un ThinkPad W530 con 32 GB de DDR3, una Quadro K2000M de 2 GB y un SSD plantea otra cuestión. Empieza con inferencia en la CPU y registra las tasas de procesamiento de la entrada y de generación de la salida. Comprueba si la Quadro figura en la lista de dispositivos del entorno de ejecución antes de contar con su VRAM. Si la CPU tarda demasiado en leer documentos largos para usarlos en un chat, prueba a generar un resumen durante la noche antes de añadir el portátil como nodo de trabajo RPC. [Configuración del ThinkPad de un lector](https://www.youtube.com/watch?v=HacERJp2D9o&lc=UgwZYb8YZC2moIbSHPV4AaABAg)

{{< figure src="qwen-14b-context-memory.webp" alt="Los pesos de Qwen2.5-14B y la caché F16 requieren unos 8,75 GiB con 2048 tokens y 9,87 GiB con 8192 tokens, sin contar los búferes de cálculo." >}}

## Inicia un chat local en el equipo más potente

Usa la compilación oficial de llama.cpp para tu sistema operativo y hardware. Elige un **archivo GGUF pequeño de un modelo ajustado para seguir instrucciones** cuya licencia permita el uso que le darás. GGUF empaqueta el modelo para los motores de inferencia compatibles. Con `llama-server` disponible en el PATH, inicia el servidor con el archivo local desde un terminal. [Documentación del servidor de llama.cpp](https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md)

```bash
llama-server -m /path/to/model.gguf
```

Con la configuración predeterminada, el servidor escucha en la interfaz de bucle local. Abre la dirección local que aparece al iniciar el servidor en un navegador **del mismo ordenador** y envía una consulta breve. Detén el servidor que se ejecuta en primer plano con `Ctrl+C` antes de medir el rendimiento de esa misma GPU. Si el modelo agota la memoria, reinicia el servidor con un modelo más pequeño o limita el contexto a 2048 tokens con `llama-server -m /path/to/model.gguf -c 2048`. Reserva espacio dentro de ese límite para la consulta y la respuesta.

### Conecta un segundo ordenador a llama-server

Usa dos equipos de confianza con la misma revisión de llama.cpp. Los comandos de abajo corresponden a la revisión del proyecto original consultada el 28 de noviembre de 2026. Son ejemplos de la documentación. Compila llama.cpp en ambos equipos con `-DGGML_RPC=ON` y el backend que corresponda a su hardware, como `-DGGML_CUDA=ON` para una GPU NVIDIA compatible. En esta revisión, el ejecutable del nodo de trabajo es `ggml-rpc-server`. De forma predeterminada, pone a disposición los aceleradores compatibles o, si no hay ninguno, un dispositivo de CPU. Usa el nodo de trabajo en modo CPU para probar la RAM disponible del sistema. Mantén el GGUF en el equipo principal. [Guía de compilación y uso de RPC para esta revisión](https://github.com/ggml-org/llama.cpp/blob/918fe468dbaae80bcdaf975c1b368023f2578ead/tools/rpc/README.md)

**En el nodo de trabajo**, ejecuta lo siguiente desde el directorio de compilación. Comprueba en el registro de arranque que el servicio escucha en la interfaz de bucle local y que el nombre del dispositivo y la memoria libre coinciden con lo esperado. La opción `-c` del nodo guarda los tensores grandes en disco para cargas posteriores. Usa un equipo de confianza con espacio para la caché.

```bash
./bin/ggml-rpc-server -c
```

**En el equipo principal**, reenvía un puerto local a través de SSH. Sustituye `user@worker.example` por los datos de acceso SSH al nodo de trabajo. Deja abierta esta terminal. La conexión SSH transporta el tráfico de la prueba por TCP. El servicio RPC sigue escuchando en la interfaz de bucle local del nodo de trabajo. El proyecto RPC describe el backend como experimental y desaconseja su uso en redes abiertas o entornos sensibles. [Reenvío local de puertos por SSH](https://man.openbsd.org/ssh.1#L)

```bash
ssh -NT -o ExitOnForwardFailure=yes \
  -L 127.0.0.1:50053:127.0.0.1:50052 user@worker.example
```

**En una segunda terminal del equipo principal**, inicia el servidor con RPC habilitado y el mismo GGUF que usaste en la prueba local. Aquí, `-c 2048` fija la longitud del contexto. El modo por capas (layer mode) coloca partes consecutivas del modelo en los dispositivos seleccionados. El equipo principal sirve la interfaz de chat.

```bash
llama-server -m /path/to/model.gguf -c 2048 -ngl 99 \
  --split-mode layer --rpc 127.0.0.1:50053
```

Busca asignaciones de búferes remotos en los registros de arranque y comprueba si el uso de memoria del nodo de trabajo aumenta al cargar el modelo. Envía la misma entrada que usaste en la prueba con un solo equipo. Si el dispositivo remoto no aparece, comprueba el túnel, las dos compilaciones y el registro de arranque del nodo. Si un nodo lento recibe demasiadas capas, revisa el orden de los dispositivos y prueba otra proporción con `--tensor-split`. De forma predeterminada, la memoria disponible determina cuánto recibe cada dispositivo. Compara las tasas de procesamiento de la entrada y de generación después de cada cambio. Si la caché del nodo ya contiene los pesos, te ahorras su transferencia durante la carga. Cada token generado sigue dependiendo de las capas remotas. [Opciones de dispositivos y reparto del servidor](https://github.com/ggml-org/llama.cpp/blob/918fe468dbaae80bcdaf975c1b368023f2578ead/tools/server/README.md)

### ¿Qué cambia si prefieres Ollama?

| Tu hardware o carga de trabajo | Configuración que conviene comparar |
|---|---|
| **Dos GPU en un solo ordenador** | La versión estándar de Ollama da prioridad a una sola GPU si el modelo cabe en ella y reparte los modelos más grandes entre las GPU disponibles en el equipo. Ejecuta `ollama ps` con el modelo cargado para ver cómo se reparte entre la CPU y la GPU. |
| **Dos ordenadores, dos solicitudes independientes** | Ejecuta un modelo completo en cada servidor de Ollama. Dirige las solicitudes de chat al equipo de sobremesa y las de resumen al portátil, o usa el mismo modelo en ambos para atender a varios usuarios a la vez. Si configuras el cliente para que use el otro servidor, cambia el equipo que responde. |
| **Dos ordenadores, un modelo que no cabe en uno solo** | El reparto entre varias GPU que documenta la versión estándar de Ollama se limita a un solo servidor. Usa llama.cpp RPC para repartir un GGUF o compara un fork de Ollama para clústeres mantenido por terceros con los resultados de tu prueba local. El proyecto original hace un seguimiento por separado de la inferencia entre varios equipos. |

La diferencia se aprecia en las pruebas de un fork de Ollama para clústeres con dos GX10 de 128 GB conectados por un enlace de 200 Gb/s. GPT-OSS 120B cabía en un solo equipo. Con 512 tokens de entrada, 128 tokens generados y un contexto configurado en 32 768 tokens, los responsables del fork midieron **42,7 tokens de salida/s en un solo equipo, 33,8 con reparto por capas y 58,1 con paralelismo tensorial**. Las cargas en frío tardaron 18, 78 y 86 segundos, respectivamente. Un modelo DeepSeek de 156 GB superaba la memoria de un solo equipo y alcanzó 14,5 tokens de salida/s con las capas repartidas entre los dos. Estas tasas en caliente son promedios de tres ejecuciones, con otra carga de trabajo activa en el primer equipo. Una red Ethernet doméstica y unas GPU de distinto modelo requieren sus propias pruebas. [Preguntas frecuentes de Ollama sobre el reparto del modelo](https://docs.ollama.com/faq) · [Solicitud de inferencia entre varios equipos en el proyecto original](https://github.com/ollama/ollama/issues/4643) · [Fork para clústeres y condiciones de las pruebas](https://github.com/shadoq/ollama-cluster/blob/51dce676d5f6792aa86a1c3d7bfdad9c05184e7e/docs/cluster.md)

## Mide por separado la velocidad interactiva y el rendimiento por lotes

Si ya tienes una compilación de llama.cpp y un modelo local en formato GGUF, la herramienta de pruebas de rendimiento del proyecto mide por separado el procesamiento de la consulta y la generación de la respuesta. Sustituye la ruta de ejemplo que aparece abajo. Este ejemplo de la documentación usa 512 tokens de entrada, 128 tokens de salida y cinco repeticiones. [Opciones de llama-bench](https://github.com/ggml-org/llama.cpp/blob/master/tools/llama-bench/README.md)

```bash
llama-bench -m /path/to/model.gguf -p 512 -n 128 -r 5
```

Anota la **velocidad de procesamiento de la consulta** (`pp`) y la **velocidad de generación** (`tg`). Después, cronometra cuánto tarda tu consulta real desde el envío hasta que aparece el primer token y desde el envío hasta que termina la respuesta. Un modelo que genera cuatro tokens por segundo tarda unos 64 segundos en escribir una respuesta de 256 tokens *una vez iniciada la generación*. Una consulta larga o la carga del modelo en frío aumentan la espera hasta la primera palabra. Para una cola nocturna, compara cuántos trabajos útiles se completan por hora. Si una respuesta rápida contiene código que falla, tendrás que volver a intentarlo.

### Mide cuánto esperan tus usuarios

Mantén fijos el archivo del modelo, la cuantización, el contexto, la entrada y la longitud de salida solicitada. Ejecuta la misma carga de trabajo primero en un solo equipo y luego a través de la red. Repite la prueba con una entrada nueva de longitud similar para evitar que la caché de entrada oculte el coste de procesar texto nuevo. Registra por separado una ejecución en frío y calcula después la mediana de cinco ejecuciones en caliente. Si hay varios usuarios, registra tanto la tasa total de procesamiento como el tiempo de espera de cada uno. [Observación de un lector sobre el procesamiento de la entrada](https://www.youtube.com/watch?v=HacERJp2D9o&lc=UgxqQhXdpZdENMwp0EN4AaABAg)

| Métrica | Cómo interpretarla |
|---|---|
| **Tiempo hasta el primer token** | Tiempo desde que se envía la solicitud hasta que llega el primer fragmento de texto de la respuesta en streaming. La carga en frío, la cola y una entrada larga aumentan la espera. |
| **Tokens de entrada y de salida por segundo** | Para una entrada que Ollama no tenga en caché ni siquiera en parte, divide `prompt_eval_count` entre `prompt_eval_duration`. Para la salida, divide `eval_count` entre `eval_duration`. Multiplica el cociente por mil millones en ambos casos, ya que las duraciones se expresan en nanosegundos. |
| **Picos de memoria y uso de memoria de intercambio** | Registra los picos de uso de RAM y VRAM por dispositivo, además de la actividad de la memoria de intercambio durante la generación. PhoneBorg informó de que necesitaba 14,5 GB y disponía de 15,1 GB libres entre dos teléfonos. Cuando uno de ellos usó entre 1 y 2,5 GB de memoria de intercambio, la tasa de generación bajó de 2,4 a 0,26 tokens/s. |
| **Carga en frío, recarga en caliente y energía** | Registra por separado los segundos que tarda cada carga. A 1 Gb/s, transferir 8 GiB lleva unos 69 segundos incluso a la velocidad nominal del enlace, sin contar la sobrecarga del protocolo. Para calcular la energía consumida por tarea completada, mídela en la toma de corriente de ambos equipos con la misma carga de trabajo. |

Supón que un documento aporta 4000 tokens nuevos de entrada y que la respuesta tiene 200 tokens. A 100 tokens de entrada/s y 10 tokens de salida/s, leer el documento lleva 40 segundos y generar la respuesta lleva 20. Duplicar la tasa de salida ahorra 10 segundos. Duplicar la tasa de entrada ahorra 20. Ninguna de las dos estimaciones incluye la espera en cola ni la carga del modelo. En Ollama, `load_duration` indica el tiempo de carga. Mide desde el cliente el tiempo hasta el primer token en una solicitud con respuesta en streaming. [Campos de tiempos de Ollama](https://docs.ollama.com/api/generate) · [Mediciones de PhoneBorg con presión sobre la memoria](https://github.com/dzaczek/phoneborg/blob/main/docs/BENCHMARKS.md#big-brain-draft-on-the-host)

## ¿Distribuir tareas independientes o repartir un solo modelo?

{{< youtube id="HacERJp2D9o" enable="true" title="No tires tu teléfono viejo, incorpóralo a tu sistema de IA local" >}}

El **enrutamiento de solicitudes** envía cada tarea completa a un solo dispositivo. Por ejemplo, un portátil antiguo transcribe una entrevista mientras el ordenador de sobremesa resume la grabación anterior. Para atender a varios usuarios de chat al mismo tiempo, Open WebUI admite varios servidores de Ollama. Cuando los identificadores de modelo coinciden, Open WebUI selecciona un backend para cada solicitud. Usa la misma versión y cuantización del modelo en ambos servidores si los usuarios esperan respuestas coherentes entre sí. El enrutamiento aumenta la capacidad para atender tareas simultáneas. Cada respuesta se genera a la velocidad del backend elegido para esa solicitud. [Conexiones de Open WebUI con Ollama](https://docs.openwebui.com/getting-started/quick-start/connect-a-provider/starting-with-ollama/)

La **división por capas** reparte un solo modelo entre varios equipos. Para generar una sola respuesta, los valores intermedios pasan por la red a medida que los grupos sucesivos de capas procesan cada token. Un nodo lento o un enlace de alta latencia hace que el usuario espere en cada transferencia. El **paralelismo de tensores** reparte entre los nodos las operaciones dentro de cada capa y exige comunicación frecuente. Los procesadores de prestaciones similares y las conexiones por cable fiables ofrecen un mejor punto de partida para este diseño. [Backend RPC de llama.cpp](https://github.com/ggml-org/llama.cpp/blob/master/tools/rpc/README.md) · [Distributed Llama](https://github.com/b4rtaz/distributed-llama)

Las pruebas de rendimiento de dos proyectos muestran por qué el número de dispositivos, por sí solo, dice poco. Compara los resultados *dentro de cada prueba*. Los proyectos usaron modelos, motores de inferencia y equipos distintos.

| Proyecto y modelo | Tokens generados por segundo |
|---|---|
| **PhoneBorg**, Qwen3-30B-A3B-Instruct-2507, UD-Q3_K_XL, por USB | Dos teléfonos: **2.57**. Cinco teléfonos: **1.66**. Los dispositivos adicionales también aumentaron el tiempo de carga en frío de 6.6 a 10.7 minutos. |
| **Distributed Llama v0.12.3**, Llama 3.2 3B Instruct Q40 en placas Raspberry Pi 5 de 8 GB | Una placa: **5.95**. Dos: **10.33**. Cuatro: **13.68**. Cada ejecución procesó 19 tokens de entrada y generó 77. |

La configuración con cinco teléfonos ofreció al modelo más memoria total y redujo la velocidad de generación en torno a un 35% respecto al par de teléfonos, que fue más rápido. Cuatro placas Pi iguales alcanzaron una velocidad de generación de unas 2.3 veces la de una sola placa. Si el modelo cabe en tu equipo más rápido, prueba primero con una segunda tarea independiente. Si el modelo no carga, compara el reparto por cable con dos opciones en el equipo más rápido: usar un modelo más pequeño o descargar parte del trabajo en la CPU. [Mediciones de PhoneBorg](https://github.com/dzaczek/phoneborg/blob/main/docs/BENCHMARKS.md#big-brain-one-model-across-phones) · [Mediciones de Distributed Llama](https://github.com/b4rtaz/distributed-llama/discussions/165)

### Tres formas de aprovechar el hardware que tienes de sobra

**Una GPU antigua en un segundo PC.** Un usuario ejecutó Qwen2.5-72B-Instruct Q3_K_M repartido entre una RTX 3090 y una RTX 3060 instaladas en dos equipos conectados por Ethernet de 1 Gb/s. Indicó un uso de 20,7 GB en la 3090 y 10,5 GB en la 3060, con unos 4,3 GB adicionales en la memoria del sistema y una tasa de generación de 3,76 tokens/s. A ese ritmo, generar 200 tokens lleva unos 53 segundos desde que empieza la generación. En la publicación principal, el usuario no indicó la longitud de la entrada ni identificó una revisión del servidor que permitiera reproducir la prueba. Tómalo como ejemplo de cómo alojar un modelo con hardware de distinto tipo. [Configuración del usuario con una 3090 y una 3060](https://www.reddit.com/r/LocalLLaMA/comments/1rml1x2/running_a_72b_model_across_two_machines_with/)

Un modelo de mezcla de expertos ofrece otra forma de probar el reparto. Mantén la atención y su caché en el equipo más rápido y prueba a mover los pesos de algunos expertos al nodo más lento si tu compilación permite asignar tensores a dispositivos. Usa las mismas entradas y registra tanto la tasa de entrada como la de salida. La propuesta no incluía ninguna mejora de velocidad medida ni una asignación de tensores verificada para un GGUF concreto. [Debate sobre la asignación de expertos a dispositivos](https://www.youtube.com/watch?v=HacERJp2D9o&lc=UgxFVFtBn78UzURVopd4AaABAg)

**Un teléfono como nodo de trabajo del modelo.** La versión de PrivateLM para clústeres usa un coordinador en Android y enlaza teléfonos o tabletas compatibles como nodos de trabajo. El desarrollador informa de unos 4–5 tokens/s con un modelo de 26 000 millones de parámetros repartido entre cuatro dispositivos. La RAM del teléfono, los límites de la aplicación y la cuantización elegida determinan qué modelos caben. Si el teléfono solo tiene 1 GB de RAM, empieza por medir una tarea de voz o de cámara por separado. Un usuario indicó que esas tareas ya ocupaban casi toda la memoria disponible. [Versión de PrivateLM para clústeres](https://github.com/orailnoor/cross-platform-llm-client/releases/tag/1.0.7-cluster) · [Experiencia de un usuario con un teléfono de poca memoria](https://www.youtube.com/watch?v=HacERJp2D9o&lc=Ugy7u4VW2ByjXSTon5t4AaABAg)

Para probarlo con 2 teléfonos Android, sigue la [guía de PrivateLM para vincular los teléfonos, cargar el modelo y comprobar qué parte le corresponde a cada uno](/articles/run-one-llm-on-two-android-phones/).

**Un teléfono para procesar la entrada más rápido.** El fork especializado de Backburner conectó un Mac con M4 Pro y 24 GB de memoria a un iPhone 17 Pro Max por USB-C a 10 Gb/s. Con 16 000 tokens de contexto guardado, el proyecto midió 18,8 segundos para que el Mac procesara 2000 tokens adicionales y 13,1 segundos con el teléfono. En otra prueba, centrada en la generación, las tasas fueron de 25,0 y 25,1 tokens/s con un contexto de entre 27 000 y 33 000 tokens. Si estás revisando un documento largo, la ventaja es que esperas menos hasta recibir la primera palabra. [Condiciones y resultados de las pruebas de Backburner](https://github.com/StayLameBro/backburner#results)

## Mantén el acceso privado y mide el consumo en el enchufe

**Comprueba quién tiene acceso a cada servicio.** De forma predeterminada, Ollama escucha en la dirección de bucle local y su API local no exige autenticación. En Linux, inspecciona los sockets en escucha con `ss -ltnp`. Para acceder desde fuera de casa, ofrece una interfaz con autenticación a través de una VPN privada y restringe el acceso a los backends de los modelos. Mantén los nodos experimentales de RPC de llama.cpp fuera de las redes abiertas y lejos de los datos sensibles. Comprueba el modelo seleccionado, el uso de la nube como alternativa, los complementos y los registros antes de enviar documentos privados. [Configuración de red predeterminada de Ollama](https://docs.ollama.com/faq) · [Autenticación de la API de Ollama](https://docs.ollama.com/api/authentication) · [Lista de comprobación de privacidad para IA local](/articles/local-ai-privacy-boundary/)

**Prueba el teléfono como cliente.** Configura una interfaz HTTPS con autenticación en el equipo anfitrión y mantén el servidor del modelo en la interfaz de bucle local. Conecta el teléfono a tu red privada, abre la interfaz en el navegador, inicia sesión y selecciona el mismo modelo local. Envía una consulta inocua, como «Nombra tres árboles». Comprueba que la solicitud aparezca en el registro del equipo anfitrión y que la respuesta llegue al teléfono. [Configurar el acceso privado a un servidor de IA local (en inglés)](https://simeononsecurity.com/local-ai-secure-server-course/04-secure-server/)

**Mide en el enchufe la potencia en reposo y bajo carga.** Con una tarifa de ejemplo de $0.115/kWh, un ordenador que consume 20 W y permanece siempre encendido cuesta unos **$20.15 al año** en electricidad. Un sistema que consume de media 4 W en el enchufe y genera 4.5 tokens por segundo tardaría unas **62 horas y gastaría $0.03** en generar un millón de tokens de salida. El ejemplo supone una generación continua y excluye la carga del modelo y el tiempo en reposo. Si el equipo permanece encendido para atender unas pocas consultas cada noche, el consumo en reposo importa más que un coste bajo por token.

Si reutilizas un teléfono antiguo, prueba una tarea larga con la pantalla apagada. Cuando escasea la memoria, Android la recupera cerrando los procesos de menor prioridad. Si un nodo deja de funcionar a mitad de una tarea, un buen resultado en una prueba corta pierde valor. [Gestión de memoria en Android](https://developer.android.com/topic/performance/memory-management)

El estado de la batería también afecta a la disponibilidad del equipo. Si la batería está hinchada o la pantalla se está despegando, recurre al servicio técnico del fabricante o recicla el teléfono de forma responsable. Google Research describió un **proyecto piloto ya realizado con 20 teléfonos** para calificar trabajos de estudiantes y una instalación prevista de 2000 teléfonos en la Universidad de California en San Diego. El equipo de investigación extrajo las placas base y retiró las baterías para usar las placas en un centro de datos. El piloto de calificación aporta datos sobre la reutilización de componentes. Sus resultados dicen poco sobre la velocidad de un modelo de lenguaje en un teléfono intacto. [Proyecto de reutilización de teléfonos de Google Research](https://research.google/blog/a-low-carbon-computing-platform-from-your-retired-phones/) · [Indicaciones de Google para una batería hinchada](https://support.google.com/pixelphone/answer/15738128?hl=en)

**Conserva el dispositivo adicional si ahora cabe un modelo, si dos tareas terminan antes o si el equipo más grande entra en suspensión mientras un dispositivo más pequeño se encarga de las tareas ligeras.** Anota la consulta, la longitud de la respuesta y la lectura del medidor antes y después. Usa la misma consulta y la misma longitud en ambas pruebas. Esas tres comprobaciones te dirán si la próxima mejora útil es un cable, más memoria o ninguna.

## Referencias

- [RepoChad, «No tires tu teléfono antiguo, incorpóralo a tu sistema de IA local» (YouTube)](https://www.youtube.com/watch?v=HacERJp2D9o)
- [Métodos y resultados de las pruebas de rendimiento de PhoneBorg](https://github.com/dzaczek/phoneborg/blob/main/docs/BENCHMARKS.md)
- [Prueba de Distributed Llama con una, dos y cuatro placas](https://github.com/b4rtaz/distributed-llama/discussions/165)
- [Documentación de las pruebas de rendimiento de llama.cpp](https://github.com/ggml-org/llama.cpp/blob/master/tools/llama-bench/README.md)
- [Google Research, «Una plataforma informática de bajas emisiones de carbono con tus teléfonos en desuso»](https://research.google/blog/a-low-carbon-computing-platform-from-your-retired-phones/)
