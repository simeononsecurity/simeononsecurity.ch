---
title: "Pruebas de rendimiento de NVIDIA RTX PRO Blackwell para IA local: de 16 a 96 GB"
date: 2026-11-29
lastmod: 2026-11-29
toc: true
draft: false
description: "Compara cinco GPU RTX PRO Blackwell en chat local, generación de video y ejecución simultánea de agentes de programación. Descubre en qué casos 24, 32, 48 y 96 GB de VRAM cambian el resultado."
genre: ["Hardware para IA", "IA local"]
tags: ["NVIDIA RTX PRO Blackwell", "pruebas de rendimiento de GPU", "VRAM", "agentes de programación", "generación de video", "tiempo hasta el primer token", "Qwen", "vLLM"]
cover: "/img/cover/rtx-pro-blackwell-local-ai-benchmarks.webp"
coverAlt: "Comparación de cinco tarjetas RTX PRO Blackwell por capacidad de memoria, desde los 16 GB de la 2000 hasta los 96 GB de la 6000."
coverCaption: ""
---

Para una estación de trabajo dedicada al chat local y a la generación de video, me quedaría con la **RTX PRO 4500 de 32 GB**. La tarjeta de 24 GB ya podía ejecutar un modelo de 27 mil millones de parámetros con precisión de 4 bits. En la de 32 GB cabía la versión de 8 bits y se completaron las nueve tareas de video. El salto a 48 GB no permitió cargar ningún modelo adicional de los ocho probados, pero elevó el número de agentes de programación simultáneos de **nueve a 16**. [Pruebas de rendimiento de Alex Ziskind](#references)

La decisión de compra depende de qué debe caber en memoria al mismo tiempo. Si solo vas a usar la tarjeta tú, elige la capacidad según tu modelo o el renderizado más exigente. Para un servidor compartido, reserva memoria tanto para las conversaciones como para los pesos. Un servidor que ejecuta un modelo comparte una sola copia de sus pesos entre todos los usuarios. Cada conversación activa sigue necesitando memoria para su propia entrada y su respuesta.

## ¿Cuánta memoria necesita un agente de programación?

Un agente de programación lee archivos, llama a herramientas e incorpora los resultados en turnos posteriores. Cada sesión abierta conserva el estado de la conversación en la memoria de la GPU. La prueba **Agent Headroom** reprodujo una sesión de programación grabada, con sus llamadas a herramientas, usando el mismo modelo de 9B en las cinco tarjetas. Cada agente disponía de espacio para un contexto de hasta 64 000 tokens. Solo se contabilizaron los agentes que completaron todos los turnos. [Prueba de rendimiento de agentes](https://www.youtube.com/watch?v=TX-9duOkdIg&t=540s)

Al pasar de la tarjeta más pequeña a la más grande, multiplicar por seis la memoria total permitió ejecutar **19 veces más agentes**. El modelo ocupaba memoria una sola vez en cada tarjeta. La memoria que quedaba tras cubrir ese coste fijo permitía alojar más sesiones. Esas sesiones seguían compartiendo la capacidad de cómputo y el ancho de banda de la memoria. En las dos cargas probadas, un agente en la 4500 generó texto más rápido que uno en la 6000, pero la 6000 atendió a 29 agentes más a la vez.

| Modelo RTX PRO y VRAM | Agentes que completaron todos los turnos | Tasa de generación por agente con esa carga |
|---|---:|---:|
| **2000 · 16 GB** | 2 | Sin datos publicados |
| **4000 · 24 GB** | 5 | Sin datos publicados |
| **4500 · 32 GB** | 9 | Aproximadamente 61 tokens/s |
| **5000 · 48 GB** | 16 | Sin datos publicados |
| **6000 Max-Q · 96 GB** | 38 | Aproximadamente 19 tokens/s |

{{< figure src="agent-capacity.webp" alt="El número de agentes simultáneos que completaron todos los turnos sube de 2 a 5, 9, 16 y 38 en las cinco tarjetas RTX PRO." caption="Sesiones completadas con un único modelo compartido de 9B y una ventana de contexto de 64K por agente." >}}

## Por qué los usuarios siguen esperando aunque el modelo ya esté cargado

El **tiempo hasta el primer token** mide cuánto transcurre desde que envías una solicitud hasta que llega el primer fragmento de la respuesta. Con 64 solicitudes simultáneas a vLLM, cada usuario envió 1024 tokens y pidió 256 de respuesta. Con Gemma 4 31B, la espera hasta el primer token bajó de **29 segundos en la 5000 de 48 GB a 2,3 segundos en la 6000 de 96 GB**. Para un equipo que espera frente a la terminal, esos 26,7 segundos importan más que la velocidad a la que se genera el resto de una respuesta breve. [Prueba de rendimiento del servidor compartido](https://www.youtube.com/watch?v=TX-9duOkdIg&t=540s)

La tarjeta de 32 GB ilustra el efecto de la cola con otro modelo. Tras cargar el modelo de 27B, la 4500 tenía espacio para unos **65 000 tokens** en su caché de claves y valores (KV). La caché guarda las claves y los valores de los tokens anteriores y evita que el modelo tenga que volver a calcularlos en cada paso. Si las 64 solicitudes alcanzaran a la vez su longitud máxima, sumarían **81 920 tokens**, es decir, 64 × (1024 + 256). Solo las entradas sumaban 65 536 tokens, una cifra ya cercana a la estimación redondeada de la capacidad de la caché. La espera hasta el primer token llegó a **24,2 segundos**. La presión sobre la caché ayuda a explicar la demora, aunque la capacidad de cómputo y el ancho de banda también varían entre tarjetas. Toma estos tiempos como ejemplos de cargas concretas. La prueba no indica el estadístico exacto de latencia, el número de ejecuciones ni la configuración de la caché. [Explicación de la caché KV en la documentación de vLLM](https://docs.vllm.ai/en/latest/design/paged_attention/)

Para comparar directamente ambas tarjetas, la tabla y el gráfico siguientes usan **Gemma 4 31B** en las dos.

| Modelo RTX PRO y VRAM | Tiempo hasta el primer token con 64 solicitudes |
|---|---:|
| **5000 · 48 GB** | 29 segundos |
| **6000 Max-Q · 96 GB** | 2,3 segundos |

{{< figure src="first-token-wait.webp" alt="Tiempo hasta el primer token con Gemma 4 31B y 64 solicitudes: 29 segundos en la PRO 5000 y 2,3 segundos en la PRO 6000." caption="Ambas tarjetas usaron el mismo modelo y las mismas longitudes de solicitud. Las barras más cortas indican una espera menor." >}}

## Cuándo marcan la diferencia 24 GB y 32 GB en una sola tarea

Para el chat interactivo, comprueba primero si el modelo **cabe por completo en la GPU**. Las cinco tarjetas se probaron en la misma estación de trabajo Dell Precision con Xeon y 128 GB de RAM del sistema. La tarjeta de 96 GB era la RTX PRO 6000 Blackwell Max-Q Workstation Edition. Ejecutar Qwen 27B con precisión de 4 bits requirió unos 16,6 GB. En la RTX PRO 2000 de 16 GB, la CPU asumió parte del trabajo. En la RTX PRO 4000 de 24 GB, el modelo cupo entero. La tasa de generación subió de **12,9 a 32,3 tokens por segundo**, unas 2,5 veces la velocidad inicial. La tarjeta de 96 GB alcanzó unos 80 tokens por segundo en la misma tarea de chat. [Prueba de rendimiento con un solo usuario](https://www.youtube.com/watch?v=TX-9duOkdIg&t=193s)

| Modelo RTX PRO y VRAM | Dónde se ejecutó el modelo de 4 bits | Tasa de generación de Qwen 27B |
|---|---|---:|
| **2000 · 16 GB** | GPU y CPU | 12,9 tokens/s |
| **4000 · 24 GB** | Solo GPU | 32,3 tokens/s |
| **6000 Max-Q · 96 GB** | Solo GPU | Aproximadamente 80 tokens/s |

{{< figure src="chat-output.webp" alt="Con un solo usuario, Qwen 27B alcanza 12,9, 32,3 y unos 80 tokens por segundo en tres GPU RTX PRO." caption="Una sesión de chat con precisión de 4 bits. La tarjeta de 16 GB necesitó ayuda de la CPU." >}}

### ¿Qué ganas al pasar de 32 GB a 48 GB?

En la comparación con **llama.cpp**, las dos tarjetas pudieron cargar los mismos seis de los ocho modelos probados. La 5000 de 48 GB fue más rápida tanto al procesar la entrada como al generar la respuesta. La prueba no indica a qué modelo corresponde cada porcentaje. El siguiente modelo del conjunto de pruebas necesitaba unos 60 GB. Una carga hipotética de 40 GB daría a la tarjeta de 48 GB una clara ventaja de capacidad. Para más detalles sobre precisión y contexto, consulta la [guía de hardware para Qwen con 32 GB](/articles/32gb-vram-qwen-27b-hardware-guide/).

| Fase de inferencia | Aumento de la tasa en la 5000 respecto a la 4500 |
|---|---:|
| **Procesamiento de la entrada** | Aproximadamente 30% |
| **Generación de la respuesta** | Aproximadamente 44% |

{{< figure src="phase-speed.webp" alt="La PRO 5000 de 48 GB procesa las entradas aproximadamente un 30% más rápido y genera respuestas aproximadamente un 44% más rápido que la PRO 4500 de 32 GB." caption="Cada porcentaje compara la misma fase entre las dos tarjetas. Un aumento del 44% en la tasa de generación no reduce en un 44% la duración de la tarea." >}}

### ¿Qué tarjeta completa los nueve clips de video?

En la generación de video, el resultado es más claro: el clip se completa o no. La carga de **LTX 2.5** en ComfyUI combinó tres resoluciones con duraciones de 5, 10 y 20 segundos. Solo se contabilizaron los clips cuya generación se ejecutó íntegramente en la tarjeta. La tarjeta de 16 GB generó inicialmente un clip de 720p transfiriendo datos desde la RAM del sistema a medida que los necesitaba. Al desactivar ese mecanismo, quedó patente el límite de memoria. [Prueba de rendimiento de generación de video](https://www.youtube.com/watch?v=TX-9duOkdIg&t=341s)

| RTX PRO Blackwell | Clips completados solo con la GPU | Qué cambió |
|---|---:|---|
| **2000 · 16 GB** | 0 de 9 | Incluso la tarea más pequeña superó la capacidad de la memoria de la GPU. |
| **4000 · 24 GB** | 6 de 9 | Tres tareas seguían superando el límite. |
| **4500 · 32 GB** | 9 de 9 | Generar 20 segundos a 1080p llevó casi nueve minutos. |

{{< figure src="gpu-only-clips.webp" alt="De las nueve tareas de video, la PRO 2000 completó cero solo con la GPU, la 4000 completó seis y la 4500 completó nueve." caption="Tres resoluciones y tres duraciones en ComfyUI. Solo se contabilizaron los clips que se generaron íntegramente en la GPU." >}}

Si generas clips de 20 segundos habitualmente, usa uno como prueba antes de comprar. La cifra de nueve minutos corresponde a un solo clip. El recuento muestra qué tarjetas completaron todas las tareas, pero no indica cuánto tardaron las demás combinaciones de resolución y duración.

{{< youtube id="TX-9duOkdIg" enable="true" uploadDate="2026-11-28T08:53:46-08:00" title="5 NVIDIA GPUs… Where I’d Stop Spending" >}}

## ¿Cuánta energía cuesta completar una tarea?

La métrica de **tokens por julio** indica cuánto texto genera una GPU con una cantidad dada de energía. En el chat de un solo usuario con el modelo de 9B, las cuatro tarjetas de menor capacidad generaron **entre 76 y 79 tokens por julio**, frente a **51** en la 6000. A esas tasas, generar 1000 tokens requiere unos **13 julios** en las tarjetas de menor capacidad y **20 julios** en la 6000. Esas cifras corresponden a la energía consumida por la tarjeta gráfica, medida con NVIDIA SMI. Un medidor en el enchufe también registraría el consumo de la CPU y los ventiladores, además de las pérdidas de la fuente de alimentación. [Prueba de consumo energético](https://www.youtube.com/watch?v=TX-9duOkdIg&t=777s) · [Definiciones de NVIDIA para la potencia de la tarjeta](https://docs.nvidia.com/deploy/nvidia-smi/index.html)

Con la carga de 64 usuarios, las cuatro tarjetas de menor capacidad generaron unos 15 tokens por julio, frente a unos 10 en la 6000. La 4500 registró el menor consumo de energía de la GPU por imagen o clip completado entre los valores publicados. La 2000 no completó ningún clip solo con la GPU, por lo que comparar las cinco tarjetas en julios para un mismo clip generado solo con la GPU daría una impresión engañosa.

| Eficiencia energética de la tarjeta gráfica | De la RTX PRO 2000 a la 5000 | RTX PRO 6000 Max-Q |
|---|---:|---:|
| **Chat con un solo usuario y un modelo de 9B** | 76–79 tokens/J | 51 tokens/J |
| **Servicio para 64 usuarios** | Aproximadamente 15 tokens/J | Aproximadamente 10 tokens/J |

{{< figure src="energy-efficiency.webp" alt="Eficiencia energética de la GPU en el chat con un solo usuario y en el servicio para 64 usuarios, medida en tokens generados por julio para cada grupo de tarjetas." caption="Los valores más altos indican que la GPU genera más texto por julio de energía. El intervalo de 76–79 abarca las cuatro tarjetas de menor capacidad." >}}

En un servicio compartido, sopesa la energía por respuesta y el tiempo de espera que tus usuarios toleran. Un clip que se completa durante la noche y un asistente de programación que bloquea el editor tienen plazos distintos.

## ¿Qué más indican las mediciones?

**Con dos tarjetas de 48 GB se estiman 32 sesiones de agentes. Una sola tarjeta de 96 GB completó 38.** Supón que cada 5000 ejecuta su propia copia del modelo de 9B y que las solicitudes se reparten por igual. Al duplicar las 16 sesiones medidas, se estiman 32 sesiones completadas entre las dos tarjetas. La 6000 completó 38 por sí sola, seis más, alrededor de un 19% por encima de la estimación. La sesión grabada solo se reprodujo en configuraciones de una tarjeta. Repartir un único modelo entre ambas tarjetas sería una configuración distinta.

| Configuración para reproducir la sesión con el modelo de 9B | Sesiones | Base del resultado |
|---|---:|---|
| **Una 5000 de 48 GB** | 16 | Medición |
| **Dos 5000 de 48 GB** | 32 | Estimación, 16 por copia independiente del modelo |
| **Una 6000 Max-Q de 96 GB** | 38 | Medición |

{{< figure src="agent-deployment-options.webp" alt="Una tarjeta de 48 GB completó 16 sesiones de agentes y una de 96 GB completó 38. Para dos tarjetas independientes de 48 GB se estiman 32." caption="La barra rayada representa una estimación. Aún queda por medir la espera en cola, la potencia y la velocidad por agente en la configuración de dos tarjetas." >}}

**Una tasa de generación un 44% mayor ahorra menos del 44% del tiempo.** Supón que, en la 4500, una tarea tarda 50 segundos en procesar la entrada y 50 segundos en generar la respuesta. Si los aumentos medidos del 30% y el 44% en las tasas se aplican a tu modelo, el mismo trabajo en la 5000 tarda unos **73 segundos** (50 ÷ 1,30 para la entrada más 50 ÷ 1,44 para la respuesta). El ahorro ronda los 27 segundos sin contar la espera en cola ni la carga del modelo. Cronometra ambas fases de tu propia tarea antes de valorar el coste de cambiar de tarjeta.

**Calcula alrededor de un 50% más de energía de GPU por token en la 6000 para estas cargas de texto.** La energía por token es el inverso de los tokens por julio. Para una respuesta de la misma longitud con el modelo de 9B, dividir 76–79 entre 51 da un **49–55% más de energía de GPU** en la 6000. Las cifras de 64 usuarios dan una estimación similar, 15 ÷ 10, alrededor de un **50% más**. La menor espera hasta el primer token sigue teniendo valor para un equipo con mucha actividad. El cálculo deja fuera el precio de la electricidad y las horas de inactividad.

## ¿Qué RTX PRO elegiría?

Para **una sesión de chat con un modelo de 27B y precisión de 4 bits**, elegiría la 4000 de 24 GB. Para **chat con precisión de 8 bits y el conjunto completo de tareas de video**, elegiría la 4500 de 32 GB. La 5000 de 48 GB tiene sentido cuando una carga concreta supera el límite de 32 GB o cuando entre diez y 16 agentes necesitan completar a la vez la sesión reproducida en la prueba. Entre estas tarjetas, la 6000 de 96 GB destacó con la carga de Gemma para 64 usuarios y con los modelos que superan los 48 GB.

Antes de comprar, registra cuántos tokens tiene tu entrada más larga, el máximo de sesiones simultáneas y cuántos segundos aceptan esperar tus usuarios hasta recibir el primer texto. Reproduce esa carga con el modelo y la precisión que piensas usar. Para video, añade tu clip más largo y comprueba si el motor de renderizado usó la RAM del sistema. Mantén fijos el archivo del modelo, la versión del entorno de ejecución y la precisión de la caché entre ejecuciones. Para la comparación de las cinco tarjetas no se publicaron esos detalles ni la variación entre ejecuciones. Elige la tarjeta de menor capacidad que cumpla tu plazo.

### Encuentra en Amazon los modelos de GPU probados

Comprueba la VRAM y la edición en la ficha del producto, en especial para la **5000 de 48 GB** y la **6000 Max-Q**. Como afiliado de Amazon, recibo comisiones por las compras que cumplen los requisitos del programa.

| RTX PRO Blackwell | Ficha en Amazon Estados Unidos |
|---|---|
| **2000** | [RTX PRO 2000 de 16 GB](https://www.amazon.com/dp/B0GLHTR212?&linkCode=ll2&tag=sos08d-20&linkId=6e5f71451a02e592e9c2f95e3d20d192&language=en_US&ref_=as_li_ss_tl) |
| **4000** | [RTX PRO 4000 de 24 GB](https://www.amazon.com/dp/B0GLJYHH7W?&linkCode=ll2&tag=sos08d-20&linkId=6e5f71451a02e592e9c2f95e3d20d192&language=en_US&ref_=as_li_ss_tl) |
| **4500** | [RTX PRO 4500 de 32 GB](https://www.amazon.com/dp/B0FJQHCPPS?&linkCode=ll2&tag=sos08d-20&linkId=6e5f71451a02e592e9c2f95e3d20d192&language=en_US&ref_=as_li_ss_tl) |
| **5000** | [RTX PRO 5000 de 48 GB](https://www.amazon.com/dp/B0GLHLSYPC?&linkCode=ll2&tag=sos08d-20&linkId=6e5f71451a02e592e9c2f95e3d20d192&language=en_US&ref_=as_li_ss_tl) |
| **6000 Max-Q** | [RTX PRO 6000 Max-Q Workstation Edition de 96 GB](https://www.amazon.com/dp/B0FPZMMB23?&linkCode=ll2&tag=sos08d-20&linkId=6e5f71451a02e592e9c2f95e3d20d192&language=en_US&ref_=as_li_ss_tl) |

## Referencias {#references}

- [Alex Ziskind, *5 NVIDIA GPUs… Where I’d Stop Spending*](https://www.youtube.com/watch?v=TX-9duOkdIg). Publicado el 28 de noviembre de 2026. Configuración de la estación de trabajo, cargas y mediciones de las tablas y los gráficos. PNY proporcionó el hardware de la comparación.
- [Especificaciones de las GPU NVIDIA RTX PRO para equipos de escritorio](https://www.nvidia.com/en-us/products/workstations/professional-desktop-gpus/). Gama de productos y capacidades de memoria.
- [vLLM, *Paged Attention*](https://docs.vllm.ai/en/latest/design/paged_attention/). Cómo organiza el motor de atención las claves y los valores en la memoria de la GPU.
- [NVIDIA System Management Interface](https://docs.nvidia.com/deploy/nvidia-smi/index.html). Definiciones de las lecturas de potencia de la tarjeta.
