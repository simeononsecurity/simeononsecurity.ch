---
title: "Cómo minar NEB en Linux con una GPU NVIDIA y Suprnova"
date: 2026-11-28
lastmod: 2026-11-28
toc: true
draft: false
description: "Configura una cartera NEB, verifica Suprminer, conecta una GPU NVIDIA a Suprnova mediante TLS y sigue tu primera contribución aceptada hasta el pago."
genre: ["Minería con GPU", "Linux"]
tags: ["Minería de NEB", "Neural Engine Byte", "Suprminer", "Suprnova", "RTX 3070", "Pagos del pool"]
cover: "/img/cover/neb-gpu-pool-payout.webp"
coverAlt: "Tres pasos de la minería de NEB en pool, desde una contribución de la GPU hasta el abono en el pool y el pago a la cartera."
coverCaption: ""
---

**Para minar Neural Engine Byte (NEB) en Linux, indica a Suprminer tu dirección pública de recepción de NEB y conéctate al puerto TLS de Suprnova para minería en pool, el 7806.** La primera señal útil es que el minero muestre una contribución aceptada. La segunda es que el pool muestre un trabajador asociado a la misma dirección. Tres GeForce RTX 3070 superaron ambas comprobaciones en nuestra prueba de noviembre de 2026. [Guía de configuración de Suprnova](https://neb.suprnova.cc/StartMining.html)

## Puntos clave

- Proporciona al pool solo tu **dirección pública de recepción**. Guarda el archivo cifrado de la cartera y su contraseña en tu equipo de confianza.
- Comprueba que haya **una contribución aceptada en cada GPU seleccionada** y verifica el nombre del trabajador en Suprnova.
- Sigue el estado de las recompensas desde **sin confirmar hasta disponible para el pago** antes de contar las monedas que puedes gastar.

## Antes de empezar

- **Hardware y tiempo.** Esta guía utiliza Linux en x86-64 y una NVIDIA RTX 3070. La versión del minero indicada en la guía admite la serie GTX 16 y las series RTX de la 20 a la 50, y recomienda el controlador NVIDIA 610 o posterior. Reserva entre 15 y 30 minutos aproximadamente para la configuración si el controlador ya funciona, más el tiempo necesario para enviar contribuciones y recibir el pago. Necesitas acceso a una terminal y a directorios donde tengas permiso de escritura. Ejecuta el minero como usuario sin privilegios.
- **Cartera y software.** El proyecto NEB proporciona la cartera. Suprnova distribuye Suprminer por separado. Guarda las dos descargas en directorios distintos para mantener separados sus archivos de sumas de comprobación. [Versión de la cartera NEB](https://github.com/SilasEigen/neb/releases/tag/v1.0.11) · [Versión de Suprminer utilizada en la prueba](https://github.com/ocminer/suprminer/releases/tag/v1.9.63)
- **Selección de tarjetas.** Ejecuta `nvidia-smi -L` y anota el UUID de cada GPU reservada para esta prueba. Detén primero las demás cargas de trabajo en esas tarjetas. El ejemplo de terminal que aparece más abajo utiliza una GPU. El pool admite varias GPU asociadas a un mismo trabajador. [Guía de Suprminer para NEB](https://github.com/ocminer/suprminer/blob/v1.9.63/docs/NEB_RELEASE_GUIDE.md)

## 1. Crea una cartera y guarda la dirección de recepción

En un equipo de confianza, descarga el **paquete de la cartera NEB 1.0.11** para tu sistema operativo. La versión para Linux incluye una clave de firma, una lista firmada de sumas de comprobación y una firma del archivo comprimido. Coteja la huella de la clave con las instrucciones de la versión del proyecto, verifica la firma y el archivo comprimido y, después, extrae el paquete. La cartera y el minero pueden ejecutarse en equipos distintos. [Versión de la cartera e instrucciones de verificación](https://github.com/SilasEigen/neb/blob/v1.0.11/README.md#releases)

La versión publicada de la cartera para Linux en x86-64 requiere **glibc 2.34 o posterior**. Comprueba la versión con `getconf GNU_LIBC_VERSION` en el equipo de la cartera. Para Linux en x86-64, reúne en un mismo directorio el archivo comprimido, su `.sig` correspondiente y el archivo `release-key.asc` de la [versión 1.0.11 de NEB](https://github.com/SilasEigen/neb/releases/tag/v1.0.11). Muestra primero la clave.

```bash
gpg --show-keys --with-fingerprint release-key.asc
```

Coteja la huella con **EBF3 A9A0 37BC D121 0464 2A30 D7FC 5241 9E25 BBC4** en las instrucciones de la versión del proyecto. Continúa solo si coincide. Los pasos siguientes verifican la firma separada del archivo comprimido antes de extraer su contenido.

```bash
wallet_archive=neb-1.0.11-linux-x86_64.tar.gz
gpg --import release-key.asc &&
  gpg --verify "$wallet_archive.sig" "$wallet_archive" &&
  tar -xzf "$wallet_archive"
```

Desde el directorio extraído que contiene `neb-wallet`, usa un nombre de archivo nuevo para la cartera. El proyecto documenta los siguientes comandos. Omite la creación si ya tienes una cartera de la red principal de NEB.

```bash
umask 077
./neb-wallet --wallet wallet.txt new
./neb-wallet --wallet wallet.txt address
```

**Haz una copia de seguridad del archivo cifrado de la cartera y de su contraseña.** Copia al equipo de minería solo la dirección pública que empieza por `neb1`. Suprnova utiliza esa dirección como tu cuenta. La contraseña de minería `x` del ejemplo es un valor de relleno para el pool. [Documentación de la cartera NEB](https://github.com/SilasEigen/neb/blob/v1.0.11/README.md) · [Configuración de Suprnova](https://neb.suprnova.cc/StartMining.html)

## 2. Verifica Suprminer y comprueba el conjunto de datos

En un directorio vacío del equipo de minería, descarga `suprminer-1.9.63-linux-x86_64.tar.gz` desde la [página de descargas de Suprminer v1.9.63](https://github.com/ocminer/suprminer/releases/tag/v1.9.63). La suma de comprobación que figura abajo corresponde **solo a esta compilación para GPU NVIDIA en Linux**. Si la verificación falla, detente antes de extraer el contenido. Si usas otra versión, obtén la suma de comprobación del archivo exacto. [Metadatos de la versión v1.9.63 de Suprminer](https://api.github.com/repos/ocminer/suprminer/releases/tags/v1.9.63)

```bash
archive=suprminer-1.9.63-linux-x86_64.tar.gz
printf '%s  %s\n' \
  b22c8c879953ce95fd938d73321cb52952f259dcd018fc7a5ed37f8d280cd951 \
  "$archive" | sha256sum --check --strict - &&
  tar -xzf "$archive" &&
  cd suprminer-1.9.63
```

Indica el UUID de la GPU que figura en la salida de `nvidia-smi -L`. Suprminer v1.9.63 descarga y verifica `neb-datasets.bin` la primera vez que se ejecuta. Para una instalación sin conexión, copia el **conjunto de datos de la red principal de 16 087 037 bytes** en el directorio que contiene el binario o pasa `--neb-dataset /path/to/neb-datasets.bin`. La autocomprobación compara los resultados de la GPU con los de referencia de la CPU para ambas cargas de trabajo y luego termina. [Versión del conjunto de datos](https://github.com/SilasEigen/neb/releases/tag/v1.0.1) · [Autocomprobación del minero y opciones sin conexión](https://github.com/ocminer/suprminer/blob/v1.9.63/docs/NEB_RELEASE_GUIDE.md)

```bash
export CUDA_VISIBLE_DEVICES='GPU-REPLACE-WITH-YOUR-UUID'
./suprminer-neptune -a neb -d 0 --neb-test
```

## 3. Conéctate al pool y verifica el trabajador

Sustituye la dirección del ejemplo por tu dirección de recepción y conserva el sufijo `.rig01` como identificador del trabajador. Inicia el minero en primer plano para ver los errores de conexión. **El puerto 7806 usa una conexión cifrada para la minería en pool. El puerto 7807 corresponde a la minería en solitario**, que sigue un patrón de pagos distinto. [Puertos y configuración de Suprnova](https://neb.suprnova.cc/StartMining.html)

```bash
./suprminer-neptune -a neb -d 0 \
  -o stratum+ssl://neb.suprnova.cc:7806 \
  -u YOUR_NEB_ADDRESS.rig01 -p x
```

Aquí `-a` selecciona NEB, `-d` selecciona la GPU visible, `-o` indica el punto de conexión del pool y `-u` proporciona la dirección y el nombre del trabajador. Si la prueba con una sola tarjeta funciona, verás que la GPU 0 acepta trabajo y que aparece un trabajador llamado `rig01` asociado a tu dirección.

Para la prueba de campo con tres tarjetas, indicamos los tres UUID seleccionados en `CUDA_VISIBLE_DEVICES` como una lista separada por comas y usamos `-d 0,1,2`. Estos números corresponden a las posiciones en la lista de GPU visibles, en orden. Las tres tarjetas enviaron contribuciones que el pool aceptó. **Comprueba el número de contribuciones aceptadas de cada tarjeta** y pega la dirección pública *sin* el sufijo del trabajador en el [panel de trabajadores de Suprnova](https://neb.suprnova.cc/YourStats.html).

## 4. Sigue la primera contribución hasta el pago

| Qué ves | Qué comprobar |
|---|---|
| **Aumenta el número de contribuciones aceptadas y el saldo sigue vacío** | Una contribución deja constancia del trabajo realizado. Suprnova reparte las recompensas cuando el pool encuentra bloques, según el sistema de pago por las últimas N contribuciones (PPLNS). |
| **La tasa de hash cambia bruscamente entre bloques** | Las tareas de Kepler y TESS tienen costes de cómputo distintos. Compara cargas de trabajo equivalentes o haz un seguimiento de los abonos a lo largo de muchos bloques. |
| **Falla la autocomprobación de la GPU o se rechazan todas las contribuciones** | Comprueba la GPU seleccionada y el conjunto de datos. Lee la primera discrepancia que se haya notificado antes de continuar. |
| **El saldo muestra NEB sin confirmar** | Suprnova abona la recompensa de un bloque cuando este recibe una confirmación y la deja disponible para el pago cuando llega a 101. |
| **El saldo disponible para el pago alcanza 0.01 NEB** | Con la configuración predeterminada, revisa el siguiente lote de pagos, que se procesa cada hora según UTC. Los destinatarios se reparten la comisión de la red. |

Suprnova indica una **comisión del pool del 1%** y una **comisión de desarrollo de NEB del 0%** para Suprminer. Durante el periodo inicial del subsidio, 19 de los 20 NEB recién emitidos por bloque van al minero o al pool, y uno va al proyecto según las reglas de consenso. Suprnova se queda con las comisiones de las transacciones del bloque. [Comisiones del pool, maduración de las recompensas y condiciones de pago](https://neb.suprnova.cc/)

## Decide si quieres seguir minando

Detén una prueba en primer plano con **Ctrl+C**. Anota las horas de observación, los saldos inicial y final, los pagos y el consumo de energía. Un medidor en la toma de corriente incluye el consumo de los ventiladores y las pérdidas de la fuente de alimentación. Esos costes pesan más cuando el margen diario es reducido. Para ver un ejemplo con cálculos, consulta la [comparación de rentabilidad de NEB y Pearl con tres RTX 3070](/articles/neb-vs-pearl-rtx-3070-mining-profitability/). Para saber por qué se alternan las dos cargas de trabajo, consulta [qué produce la prueba de entrenamiento de NEB](/articles/neb-blockchain-proof-of-training/).
