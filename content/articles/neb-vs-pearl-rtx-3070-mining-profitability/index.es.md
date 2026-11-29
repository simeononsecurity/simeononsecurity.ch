---
title: "Rentabilidad de la minería de NEB frente a Pearl con tres RTX 3070"
date: 2026-11-28
lastmod: 2026-11-28
toc: true
draft: false
description: "Compara los abonos del pool de NEB con una estimación para Pearl con las mismas tarjetas a $0.115/kWh. Consulta el precio de equilibrio de NEB y qué implica la propuesta FP8 de Pearl para las RTX 30 y 40."
genre: ["Minería con GPU", "Criptomonedas"]
tags: ["NEB frente a Pearl", "Rentabilidad de la RTX 3070", "Neural Engine Byte", "Pearl FP8", "Coste eléctrico de la GPU", "Ada Lovelace"]
cover: "/img/cover/neb-pearl-3070-daily-margin.webp"
coverAlt: "Márgenes diarios de GPU para tres RTX 3070, con los abonos de NEB a la izquierda y la estimación de Pearl a la derecha."
coverCaption: ""
---

Pearl obtuvo el **mayor margen diario estimado tras descontar el consumo de las GPU** con nuestras tres RTX 3070. A $0.115/kWh, la prueba de Neural Engine Byte (NEB) arrojó **$1.01 al día tras descontar la electricidad de las GPU**, o **$1.25** si todas las recompensas aún sin confirmar llegaban a estar disponibles para el pago. Con las mismas tarjetas, la estimación para Pearl (PRL) fue de **$2.81 al día**. Durante la prueba, NEB cubrió el coste del consumo de las tarjetas, suficiente para volver a evaluarlo si minar Pearl deja de ser rentable. El margen excluye el precio de compra de las tarjetas.

## Cuánto generaron tres RTX 3070 al minar NEB

A las **7:38 p. m. del 28 de noviembre de 2026, hora central**, la prueba en Suprnova llevaba unas 22.13 horas. Las tres tarjetas figuraban como un único trabajador. La API de cuentas de Suprnova mostraba **3.17454 NEB ya pagados, 0.86145 NEB confirmados y pendientes de pago, y 0.51558 NEB sin confirmar**.

El valor de `totalBalance` en la API del pool era de 4.03599 NEB e incluía los pagos anteriores. Al sumar los abonos aún sin confirmar, el total generado hasta ese momento en la cuenta del pool asciende a 4.55157 NEB. Esos abonos también incluyen lo generado en dos pruebas breves de configuración justo antes de la sesión cronometrada. [Condiciones de pago de Suprnova](https://neb.suprnova.cc/) · [Documentación de la API del pool](https://neb.suprnova.cc/API.html)

Valoramos los abonos a **$0.442 por NEB**, según la cotización de NEB/USDT en SafeTrade que publicaba el pool, tomando el USDT a la par del dólar. La fuente mostraba un volumen de unos 14 049 USDT en las últimas 24 horas. La última operación sirve de referencia para la valoración. El precio al que se puede vender una cantidad concreta depende de las ofertas de compra, del diferencial entre compra y venta y de las comisiones. Durante la prueba no se realizó ninguna venta. [Cotizaciones de Suprnova](https://neb.suprnova.cc/api/pools/neb/price) · [Mercados donde cotiza NEB](https://hashrate.no/coins/NEB/markets)

| USD al día, tres tarjetas | NEB, confirmados / incluidos los no confirmados | Estimación para Pearl |
|---|---:|---:|
| **Ingresos brutos antes de comisiones** | Sin medir | $3.67 |
| **Tras descontar las comisiones del pool y del software de minería** | $1.93 / $2.18 | $3.56 |
| **Coste eléctrico de las GPU** | $0.93 | $0.75 |
| **Margen tras descontar la electricidad de las GPU** | **$1.01 / $1.25** | **$2.81** |

Las cifras se calcularon con valores sin redondear. **Pearl aventajó a NEB en $1.55 al día para el conjunto del equipo de minería**, incluso contando los abonos de NEB aún sin confirmar. El margen de NEB fue un 55% inferior al de Pearl. Los abonos ya pagados y los pendientes ya incluyen el descuento de la comisión del 1% que cobra el pool de Suprnova. Suprminer cobra un 0% al minar NEB. En 7837 lecturas de telemetría, las tarjetas registraron una potencia media conjunta de 336.9 W, unos 8.09 kWh al día. Cada tarjeta funcionó con un límite de potencia de 120 W. [Condiciones del pool de Suprnova](https://neb.suprnova.cc/)

## Cómo estimamos el margen de Pearl con las mismas tarjetas

Justo antes del cambio, el software de minería indicaba **70.22, 70.25 y 70.23 TH/s**, con potencias de **89.6, 93.6 y 88.7 W**. Multiplicamos los 210.70 TH/s totales por el ingreso del momento que indicaba Hashrate.no, de $0.0174 por TH/s al día, aplicamos la comisión del 1% de LuckyPool y la comisión del 2% para los desarrolladores de SRBMiner 3.9.0 al minar Pearl, y descontamos el coste eléctrico. Los TH/s corresponden a la carga de trabajo de Pearl. Dividir directamente los TH/s de Pearl entre los MH/s de NEB daría un cociente sin valor comparativo. [Ingreso por unidad de potencia de cálculo en Pearl](https://hashrate.no/coins/PRL) · [Condiciones de LuckyPool](https://pearl.luckypool.io/) · [Tabla de comisiones de SRBMiner 3.9.0](https://github.com/doktor83/SRBMiner-Multi/blob/3.9.0/README.md)

| Cómo reproducir la comparación | Cálculo |
|---|---|
| **Equivalentes diarios de NEB** | NEB abonados × 24 ÷ 22.13 horas × $0.442 |
| **Ingresos de Pearl tras comisiones** | 210.70 × $0.0174 × 0.99 × 0.98 |
| **Coste eléctrico al día** | Potencia de las tarjetas en vatios ÷ 1000 × 24 × $0.115 |

**Las cifras proceden de mediciones y estimaciones distintas.** Para NEB, extrapolamos a un día los abonos observados en el pool. Para Pearl, usamos las lecturas previas al cambio y la tasa de ingresos de mercado de un momento posterior. Ninguna columna muestra un pago efectivo correspondiente a un periodo de 24 horas medido en paralelo para ambas monedas, un cambio sostenido en cuál de los dos resulta más rentable ni un beneficio calculado con el consumo medido en el enchufe. El margen excluye el consumo del equipo anfitrión, la refrigeración, las pérdidas de la fuente de alimentación, el coste del hardware y los costes de cobro y venta. La comparación también excluye los ingresos opcionales de la minería combinada de Pearl. [Opciones de pools para Pearl](https://pearl.luckypool.io/) · [Configuración y rentabilidad de la minería de Pearl](/articles/pearl-prl-mining-guide-2026/)

## Qué implica la migración de Pearl a FP8 para las RTX 30 y 40

Al 28 de noviembre, **Pearl ya había activado FP8 en la red de pruebas**. El cambio en las reglas de consenso que se incorporó el 26 de noviembre dejó sin definir la altura de bloque de activación en la red principal. Aquí, FP8 se refiere a operaciones matriciales en coma flotante de ocho bits con reglas de redondeo específicas. Las reglas incorporaron dos perfiles aritméticos, H100 y B200. Que una GPU pueda realizar algunas operaciones FP8 no basta para que sus resultados se acepten con uno u otro perfil. [Cambio de consenso incorporado en Pearl](https://github.com/pearl-research-labs/pearl/pull/528) · [Perfiles de dispositivo del verificador](https://github.com/pearl-research-labs/pearl/blob/adbfbbac351311859f7f662060f40ef6e57fe109/zk-pow/src/v4/api/public_params.rs)

- **Serie RTX 30, incluida nuestra 3070.** Ampere carece de operaciones FP8 nativas en los Tensor Cores. Si la red principal activa los perfiles incorporados y nunca aparece un software de minería compatible que resulte práctico, los ingresos actuales de Pearl servirán de poco para estimar los ingresos futuros de estas tarjetas. [Tablas de capacidad de cómputo de NVIDIA](https://docs.nvidia.com/cuda/cuda-programming-guide/05-appendices/compute-capabilities.html)
- **Serie RTX 40.** Ada admite FP8 de forma nativa y acumula los resultados de manera distinta. Otra propuesta, aún abierta, describe un perfil para Ada que se probó con una RTX 4070 Ti SUPER. Seguía pendiente el trabajo en el verificador de consenso y en el sistema de pruebas criptográficas. La propuesta seguía abierta el 28 de noviembre. No probamos ninguna tarjeta RTX 40. [Propuesta de perfil para Ada y resultados de las pruebas](https://github.com/pearl-research-labs/pips/pull/16)

## ¿Será NEB la próxima moneda rentable después de Pearl?

Los **4.94 NEB/día** de la prueba corresponden a los abonos del pool, incluidas las recompensas aún sin confirmar. Con ese rendimiento, **los ingresos cubrían el coste eléctrico de las GPU con un precio cercano a $0.19/NEB**. Igualar el margen de Pearl de $2.81 exigía un precio de unos **$0.76/NEB**, con el rendimiento, las comisiones, el coste eléctrico y la tasa de ingresos de Pearl constantes. Si solo se cuentan los abonos confirmados, esos precios suben a unos $0.21 y $0.85. Para calcular el precio de equilibrio eléctrico de tu equipo de minería, divide el coste eléctrico diario entre las monedas que generas al día.

**Los nuevos mineros competirían por las mismas recompensas.** Si quienes antes minaban Pearl se pasan a NEB y tras el ajuste de dificultad el pool te abona la mitad de monedas, a $0.442/NEB obtendrías unos $1.09 de ingresos y **$0.16/día** tras descontar el consumo eléctrico de estas tres tarjetas, contando los abonos aún sin confirmar. Una potencia adicional de 60 W medida en el enchufe costaría unos $0.17/día. Con un margen tan reducido, apagar el equipo es una opción razonable. Este escenario mantiene constantes la cotización y la potencia de las tarjetas.

**La utilidad de los resultados ofrece otro motivo para hacer una prueba.** El software de Pearl combina la multiplicación de matrices con un programa de minería que sirve modelos. Un pago convencional del pool, por sí solo, no indica si hay demanda de inferencia. NEB genera clasificadores astronómicos exportables. Su propio experimento con estrellas de menor brillo aparente mostró una limitación en la utilidad de esos clasificadores fuera de la distribución de los datos de entrenamiento. Los resultados técnicos de ambos proyectos no demuestran que haya compradores para lo que generan. [Arquitectura de minería de Pearl](https://github.com/pearl-research-labs/pearl) · [Resultados científicos y viabilidad a largo plazo de NEB](/articles/neb-blockchain-proof-of-training/)

**Si ya tienes una RTX 3070, vale la pena tener NEB entre tus alternativas.** Antes de cambiar, vuelve a comprobar el estado de la activación en la red principal de Pearl, las versiones compatibles del software de minería, la dificultad de NEB y si hay una oferta de compra a la que puedas vender. A lo largo de varios días, registra las recompensas liquidadas y la energía medida en el enchufe, junto con la potencia en reposo y los resultados de otras monedas. Esta prueba compara dos monedas con un solo modelo de GPU. Para reproducir la parte de NEB, sigue la [guía de minería con Suprnova](/articles/how-to-mine-neb/).
