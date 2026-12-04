---
title: "Instalar RayScout en un Orbic RC400L con acceso USB autorizado"
date: 2026-12-03
lastmod: 2026-12-03
toc: true
draft: false
description: "Ejecuta la demo de RayScout o instala el hub en un Orbic RC400L con acceso administrativo USB autorizado."
genre: ["Seguridad inalámbrica", "Privacidad", "Diagnóstico de red"]
tags: ["RayScout", "Orbic RC400L", "Rayhunter", "Android Debug Bridge", "instalación"]
cover: "/img/cover/install-rayscout-orbic-rc400l.webp"
coverAlt: "Ilustración editorial de un punto de acceso compacto conectado a un portátil mediante USB."
coverCaption: ""
---

Instala RayScout copiando el hub ARMv7 del proyecto en un Orbic RC400L cuya **sesión de depuración USB existente ya tenga acceso de administrador**. Inicia el hub en primer plano y abre el panel mediante el reenvío USB. En un Orbic de fábrica o un dispositivo sin acceso administrativo previo, empieza con la demo de escritorio que aparece abajo. Verás la misma interfaz con observaciones simuladas.

Esta guía corresponde a la versión **v1.0.1**. Los ejecutables de escritorio son instaladores para sus respectivos sistemas operativos. El archivo separado `rayscout-linux-armv7` es el binario del hub que usamos aquí. El instalador y el README etiquetado difieren en las opciones de menú, y el instalador de red depende de una vía de acceso privilegiado al dispositivo. El procedimiento de copia directa de abajo usa tu sesión USB existente. Se comprobó frente al código fuente etiquetado. La ejecución en el dispositivo aún no se ha verificado. [Versión RayScout v1.0.1](https://github.com/anubisdarkwatch/RayScout/releases/tag/v1.0.1)

## Comprueba el dispositivo y descarga los archivos

1. Lee la etiqueta del equipo. Usa un **Orbic RC400L** con EFF Rayhunter operativo. Un RC400LX de aspecto similar u otro dispositivo compatible con Rayhunter requiere sus propias pruebas de compatibilidad. [Requisitos de hardware de RayScout](https://github.com/anubisdarkwatch/RayScout/tree/v1.0.1#hardware-capabilities)
2. Exporta las grabaciones de Rayhunter que necesites y guárdalas fuera del punto de acceso. Carga el dispositivo y conéctalo con un cable USB de datos a un ordenador con Android Debug Bridge (ADB). [Controles de grabación de EFF](https://efforg.github.io/rayhunter/using-rayhunter.html#the-web-ui) · [Documentación de Android Debug Bridge](https://developer.android.com/tools/adb)
3. Descarga `rayscout-linux-armv7` de la versión etiquetada y [`rules.json` de la misma etiqueta](https://raw.githubusercontent.com/anubisdarkwatch/RayScout/v1.0.1/rules.json). Calcula el SHA-256 del binario con `shasum -a 256 rayscout-linux-armv7` en macOS, `sha256sum rayscout-linux-armv7` en Linux o `Get-FileHash rayscout-linux-armv7 -Algorithm SHA256` en PowerShell. Compara el valor completo con `digest` del recurso ARMv7 en los [metadatos de la versión GitHub v1.0.1](https://api.github.com/repos/anubisdarkwatch/RayScout/releases/tags/v1.0.1). Si coinciden, la descarga corresponde al recurso publicado.

## Copia e inicia el hub por USB

En el ordenador, comprueba la sesión USB. Conecta solo el Orbic para este procedimiento. Continúa cuando ADB muestre el dispositivo esperado como `device` y el shell existente indique `uid=0`. Si ADB indica `unauthorized` o el shell tiene otro ID de usuario, detente antes de copiar archivos. [Documentación de dispositivos y shell de ADB](https://developer.android.com/tools/adb)

```sh
adb devices -l
adb shell id
```

En la carpeta con los dos archivos descargados, guarda lo siguiente como `config.json`. Ambos listeners se enlazan a la interfaz loopback del dispositivo. El ejemplo usa su propio directorio de datos y mantiene desactivado el reenvío GPS mientras revisas el panel.

```json
{
  "listen_addr": "127.0.0.1:8090",
  "nmea_listen_addr": "127.0.0.1:10110",
  "data_dir": "/data/rayscout-local/data",
  "rules_path": "/data/rayscout-local/rules.json",
  "cell_baseline_path": "/data/rayscout-local/cell_baseline.csv",
  "rayhunter_forward_gps": false
}
```

Crea un directorio de preparación nuevo. Estos pasos instalan una copia independiente del binario y dejan intactos el inicio y los ajustes del cortafuegos. [Código fuente de la configuración de RayScout](https://github.com/anubisdarkwatch/RayScout/blob/v1.0.1/orbic-hub/internal/config/config.go)

```sh
adb shell 'mkdir /data/rayscout-local && chmod 700 /data/rayscout-local && echo "Staging directory created"'
```

Continúa solo si ADB imprime **Staging directory created**. Ejecuta los comandos de abajo en orden y detente si falla una transferencia o un cambio de permisos.

```sh
adb push rayscout-linux-armv7 /data/rayscout-local/rayscout
adb push rules.json /data/rayscout-local/rules.json
adb push config.json /data/rayscout-local/config.json
adb shell chmod 700 /data/rayscout-local/rayscout
adb shell
```

En el shell del Orbic, inicia el hub en primer plano.

```sh
/data/rayscout-local/rayscout -config /data/rayscout-local/config.json
```

Deja abierta esa terminal. En una segunda terminal, configura el reenvío al ordenador. `--no-rebind` impide que ADB sustituya un reenvío existente en el puerto del ordenador. [Referencia de comandos de ADB](https://android.googlesource.com/platform/packages/modules/adb/+/refs/heads/main/docs/user/adb.1.md)

```sh
adb forward --no-rebind tcp:8090 tcp:8090
```

Cuando el reenvío funcione, abre **`http://127.0.0.1:8090`** en el ordenador conectado. Si ADB informa de un conflicto, detente y revisa la asignación existente. Comprueba que el panel se carga y muestra el estado de Rayhunter. Compáralo con el panel de Rayhunter por Wi-Fi del punto de acceso. Una nueva observación de tu propio punto de acceso comprueba la ruta de recopilación. Espera a que se actualicen los colectores y consulta el registro en primer plano para diagnosticar problemas.

Al terminar, pulsa **Ctrl+C** en la terminal donde se ejecuta RayScout. Si creaste el reenvío anterior, elimínalo con `adb forward --remove tcp:8090`. Los archivos preparados y cualquier sesión guardada permanecen en `/data/rayscout-local`. Con este procedimiento, debes iniciar el hub manualmente después de reiniciar. Una instalación configurada para acceso por Wi-Fi usa **`http://192.168.1.1:8090`** de forma predeterminada. Esta configuración USB usa la dirección del ordenador reenviada. [Código fuente de inicio de RayScout](https://github.com/anubisdarkwatch/RayScout/blob/v1.0.1/orbic-hub/cmd/rayscout/main.go) · [Documentación del panel de RayScout](https://github.com/anubisdarkwatch/RayScout/tree/v1.0.1#accessing-the-dashboard-pc-vs-phone)

## Prueba el panel sin Orbic

En macOS o Linux, instala una cadena de herramientas Go compatible. El módulo requiere como mínimo Go 1.22. Descarga y descomprime el código fuente v1.0.1 en un directorio nuevo, entra en `orbic-hub` y compila el ejecutable del hub. Usa una configuración independiente para que la demo mantenga localmente HTTP, la entrada GPS y los archivos de sesión. [Instalar Go](https://go.dev/doc/install) · [Módulo RayScout](https://github.com/anubisdarkwatch/RayScout/blob/v1.0.1/orbic-hub/go.mod)

```sh
go build -o ./rayscout-demo ./cmd/rayscout
cat > demo-config.json <<'EOF'
{
  "listen_addr": "127.0.0.1:8090",
  "nmea_listen_addr": "127.0.0.1:10110",
  "data_dir": "./demo-data",
  "rayhunter_forward_gps": false
}
EOF
./rayscout-demo -demo -config ./demo-config.json -rules ../rules.json
```

Abre **`http://127.0.0.1:8090`** y espera las observaciones simuladas. Una prueba de escritorio en un Mac con Apple Silicon confirmó el panel de demo y las observaciones de ejemplo. El código fuente etiquetado v1.0.1 informa internamente de `1.0.0`; identifica la descarga por la etiqueta o el digest publicado. Detén la demo con **Ctrl+C**. [Inicio de la demo de RayScout](https://github.com/anubisdarkwatch/RayScout/blob/v1.0.1/orbic-hub/cmd/rayscout/main.go)

## Empieza con el hardware adecuado

STS Collective ofrece [unidades Orbic preparadas con selector de firmware](https://stscollective.com/discount/SIMEONONSECURITY?redirect=%2Fproducts%2Forbic-rc400l-rayhunter-firmware-condition). Busca RayScout cuando el anuncio incluya DagShell. Si piensas instalar el hub por tu cuenta, confirma la etiqueta RC400L y el acceso administrativo USB existente antes de comprar. Usa **SIMEONONSECURITY** para obtener hasta un 20 % de descuento en artículos elegibles.

Lee [qué añade RayScout a Rayhunter](/articles/rayscout-orbic-rc400l-rf-monitoring/) antes de añadir sensores o exportaciones. Usa la [guía del laboratorio de privacidad de Orbic](/articles/orbic-rc400l-rayhunter-dagshell-rayscout-privacy-lab/) para comprobar los tres servicios, o la [guía de solución de problemas de Rayhunter](/articles/advanced-rayhunter-techniques-troubleshooting-2026/) para diagnosticar grabaciones y el dispositivo.
