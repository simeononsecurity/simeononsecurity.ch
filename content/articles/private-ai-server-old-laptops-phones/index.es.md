---
title: "¿Qué portátiles, PC y teléfonos antiguos merece la pena usar para ejecutar IA de forma privada?"
date: 2026-11-28
lastmod: 2026-11-28
toc: true
draft: false
description: "Mide el rendimiento de un ordenador antiguo, decide cuándo distribuir tareas de IA o repartir un modelo y comprueba la privacidad, el estado de la batería y el coste de la electricidad antes de poner en marcha un servidor doméstico."
genre: ["IA local", "Laboratorio doméstico"]
tags: ["inferencia local", "reutilización de hardware", "llama.cpp", "PhoneBorg", "Distributed Llama", "Raspberry Pi 5"]
cover: "/img/cover/private-ai-spare-device-roles.webp"
coverAlt: "Un teléfono envía una consulta de chat a un ordenador de sobremesa mientras un portátil se encarga de una tarea de transcripción independiente."
coverCaption: ""
---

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

## Inicia un chat local en el equipo más potente

Usa la compilación oficial de llama.cpp para tu sistema operativo y hardware. Elige un **archivo GGUF pequeño de un modelo ajustado para seguir instrucciones** cuya licencia permita el uso que le darás. GGUF empaqueta el modelo para los motores de inferencia compatibles. Con `llama-server` disponible en el PATH, inicia el servidor con el archivo local desde un terminal. [Documentación del servidor de llama.cpp](https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md)

```bash
llama-server -m /path/to/model.gguf
```

Con la configuración predeterminada, el servidor escucha en la interfaz de bucle local. Abre la dirección local que aparece al iniciar el servidor en un navegador **del mismo ordenador** y envía una consulta breve. Detén el servidor que se ejecuta en primer plano con `Ctrl+C` antes de medir el rendimiento de esa misma GPU. Si el modelo agota la memoria, reinicia el servidor con un modelo más pequeño o limita el contexto a 2048 tokens con `llama-server -m /path/to/model.gguf -c 2048`. Reserva espacio dentro de ese límite para la consulta y la respuesta.

## Mide por separado la velocidad interactiva y el rendimiento por lotes

Si ya tienes una compilación de llama.cpp y un modelo local en formato GGUF, la herramienta de pruebas de rendimiento del proyecto mide por separado el procesamiento de la consulta y la generación de la respuesta. Sustituye la ruta de ejemplo que aparece abajo. Este ejemplo de la documentación usa 512 tokens de entrada, 128 tokens de salida y cinco repeticiones. [Opciones de llama-bench](https://github.com/ggml-org/llama.cpp/blob/master/tools/llama-bench/README.md)

```bash
llama-bench -m /path/to/model.gguf -p 512 -n 128 -r 5
```

Anota la **velocidad de procesamiento de la consulta** (`pp`) y la **velocidad de generación** (`tg`). Después, cronometra cuánto tarda tu consulta real desde el envío hasta que aparece el primer token y desde el envío hasta que termina la respuesta. Un modelo que genera cuatro tokens por segundo tarda unos 64 segundos en escribir una respuesta de 256 tokens *una vez iniciada la generación*. Una consulta larga o la carga del modelo en frío aumentan la espera hasta la primera palabra. Para una cola nocturna, compara cuántos trabajos útiles se completan por hora. Si una respuesta rápida contiene código que falla, tendrás que volver a intentarlo.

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
