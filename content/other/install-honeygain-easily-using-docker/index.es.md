---
title: "Cómo ejecutar Honeygain con Docker"
draft: false
toc: true
date: 2023-06-01
lastmod: 2026-12-31
description: "Ejecuta Honeygain con Docker. Revisa los límites de dispositivos, verifica el registro y deja de compartir."
tags: ["Honeygain", "Docker", "uso compartido de Internet", "IP residencial", "ancho de banda"]
cover: "/img/cover/An_animated_illustration_depicting_a_person_connecting_their_internet.webp"
coverAlt: "Ilustración de una persona que conecta un router de Internet a un fajo de billetes."
coverCaption: ""
---

Honeygain comparte tu conexión a Internet con sus clientes y abona en tu cuenta el importe correspondiente al tráfico que cumple los requisitos. Tus ingresos varían según la demanda en tu región. Usa la imagen oficial de Docker para iniciar un solo contenedor, comprobar que Honeygain registró el dispositivo y dejar de compartir la conexión cuando quieras. [Por qué varían los ingresos de Honeygain](https://support.honeygain.com/hc/en-us/articles/30688325839644-Why-do-my-earnings-change)

{{< section-alias "instalar-honey-gain-gana-ingresos-pasivos-compartiendo-tu-internet" "instrucciones-alternativas-para-raspberry-pi" >}}

## Plataformas compatibles y límites de dispositivos

La imagen oficial de Honeygain se ejecuta en contenedores Linux. La etiqueta `latest` incluye `linux/amd64`, `linux/386`, `linux/arm64` y `linux/arm/v7`. Comprueba la arquitectura del equipo donde ejecutas Docker antes de descargar la imagen. En Windows o macOS, usa Docker Desktop con contenedores Linux. En una Raspberry Pi, comprueba tanto la arquitectura del sistema operativo instalado como la de la placa. [Imagen oficial](https://hub.docker.com/r/honeygain/honeygain) · [Etiquetas publicadas de la imagen](https://hub.docker.com/r/honeygain/honeygain/tags)

Honeygain permite **un dispositivo activo compartiendo la conexión por cada dirección IP pública** y **hasta 10 dispositivos compartiendo la conexión a la vez por cuenta**. Los contenedores y las aplicaciones que usan la misma conexión están sujetos al mismo límite. Ejecuta Honeygain solo en una conexión que tengas permiso para compartir. [Límites de dispositivos de Honeygain](https://support.honeygain.com/hc/en-us/articles/30688346556956-How-many-devices-can-I-use-and-how-do-I-manage-them)

{{< section-alias "cree-una-cuenta-de-honey-gain" >}}

## Crea una cuenta de Honeygain

Crea una cuenta si aún no tienes una. El contenedor requiere el correo electrónico de la cuenta y una contraseña de Honeygain. Si te registraste con Google o Facebook, usa primero el proceso de restablecimiento de Honeygain para establecer una contraseña. [Regístrate con nuestro enlace de recomendación](https://r.honeygain.me/HONEY9149D) · [Instrucciones para restablecer la contraseña de Honeygain](https://support.honeygain.com/hc/en-us/articles/30688479726876-Can-t-log-in-Reset-your-password-or-use-social-login)

## Instala Docker

Instala Docker Engine en Linux o Docker Desktop en un equipo compatible con Windows o macOS. Descarga la imagen y lee las condiciones antes de aceptarlas. [Instrucciones de instalación de Docker](https://docs.docker.com/get-started/get-docker/) · [Configuración de Honeygain con Docker](https://support.honeygain.com/hc/en-us/articles/30688479267868-How-to-run-Honeygain-on-Docker)

```bash
docker pull honeygain/honeygain
docker run --rm honeygain/honeygain -tou-get
```

{{< section-alias "instala-el-contenedor-docker" "install-docker" "video-tutorial" >}}

## Inicia el contenedor

Si aceptas las condiciones, ejecuta el siguiente bloque en Bash. Sustituye `ACCOUNT_EMAIL` por tu dirección de correo electrónico y `DEVICE_NAME` por un nombre que no use ningún otro dispositivo de tu cuenta. Escribe tu contraseña de Honeygain cuando se te pida. No se mostrará en pantalla. El ejemplo se ejecuta en segundo plano y no se reinicia automáticamente.

```bash
(
  IFS= read -r -s -p 'Honeygain: ' HG_PASSWORD || exit 1
  printf '\n'
  docker run --detach --name honeygain honeygain/honeygain \
    -tou-accept -email 'ACCOUNT_EMAIL' -pass "$HG_PASSWORD" -device 'DEVICE_NAME'
)
```

La entrada oculta evita que la contraseña aparezca en el comando que escribes. Docker guarda los argumentos de la aplicación en la configuración del contenedor. Quien tenga acceso para inspeccionar este contenedor con Docker tiene acceso a esos argumentos. Usa una contraseña exclusiva para Honeygain y ejecuta Docker en un equipo de confianza. Evita incluir credenciales o resultados de inspección con datos sensibles visibles en scripts, capturas de pantalla y solicitudes de asistencia. [Documentación de inspección de Docker](https://docs.docker.com/engine/cli/formatting/)

## Confirma el registro del dispositivo

```bash
docker ps --filter 'name=^/honeygain$'
```

Comprueba que aparezca el estado `Up` (en ejecución). Inicia sesión en el panel de Honeygain y busca en la lista de dispositivos el nombre que introdujiste para `DEVICE_NAME`. Un contenedor de Docker en ejecución no demuestra por sí solo que el dispositivo esté registrado. Si el dispositivo no aparece, revisa los registros del contenedor en el equipo local para detectar errores de inicio de sesión o de red. Si Honeygain muestra `Network overused` (uso excesivo de la red), detén el otro dispositivo de Honeygain que comparte la misma IP pública antes de volver a intentarlo. [Panel de Honeygain](https://dashboard.honeygain.com/) · [Ayuda sobre el uso excesivo de la red](https://support.honeygain.com/hc/en-us/articles/30688404694428-Error-Network-overused)

```bash
docker logs --tail 50 honeygain
```

{{< section-alias "conclusión" >}}

## Deja de compartir la conexión

Detén el contenedor y repite la comprobación de estado anterior. La lista de contenedores en ejecución ya no debería mostrar ninguna fila de Honeygain.

```bash
docker stop honeygain
docker ps --filter 'name=^/honeygain$'
```

Si ya no necesitas esta instalación, elimina el contenedor detenido para descartar la configuración guardada. Honeygain retira del panel los dispositivos inactivos al cabo de 14 días. [Gestión de Honeygain con Docker](https://support.honeygain.com/hc/en-us/articles/30688479267868-How-to-run-Honeygain-on-Docker) · [Política de eliminación de dispositivos](https://support.honeygain.com/hc/en-us/articles/30688346556956-How-many-devices-can-I-use-and-how-do-I-manage-them)

```bash
docker rm honeygain
```

[Cómo proteger las aplicaciones que comparten la conexión a Internet](https://simeononsecurity.com/other/how-to-secure-internet-sharing-applications/)
