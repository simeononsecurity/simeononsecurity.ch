---
title: "Copia de seguridad y restauración de Headscale en un servidor de reemplazo"
date: 2026-12-29
lastmod: 2026-12-29
toc: true
draft: false
description: "Copia Headscale con SQLite, restáuralo en un host aislado y comprueba la reconexión, el DNS y las rutas."
genre: ["Seguridad de redes", "Autoalojamiento"]
tags: ["Headscale", "SQLite", "recuperación ante desastres", "enrutamiento de subredes"]
cover: "/img/cover/headscale-backup-restore-drill.webp"
coverAlt: "Dos chasis de servidor y una copia protegida de la base de datos en tránsito hacia el chasis de reemplazo."
coverCaption: ""
---

Tu servidor Headscale falla. ¿Se reconectarán los dispositivos registrados tras trasladar la copia de SQLite a otro servidor? Restaura conjuntamente la base de datos, la configuración y las claves del servidor. Después, habilita la URL de control original en un servidor de reemplazo aislado y verifica los dispositivos con los resultados de referencia.

Este simulacro de copia de seguridad y restauración de Headscale te da un tiempo de recuperación, una lista de comprobaciones superadas por el servidor de reemplazo y un resultado de reversión. Usa datos de laboratorio y clientes de laboratorio registrados de antemano para mantener el ejercicio fuera de tu tailnet de producción.

## Prepara el simulacro de recuperación

Usa dos servidores Linux o máquinas virtuales con la misma versión de Headscale, un nombre de host de control reservado para el laboratorio y un certificado TLS de confianza para ese nombre. Si vas a conservar los propietarios numéricos, haz coincidir los identificadores del usuario y grupo del servicio en ambos servidores. Anota la versión y el tipo de instalación. Los comandos de abajo presuponen un paquete estándar de Linux con systemd. En entornos con contenedores, detén el contenedor de Headscale y haz una copia de la configuración y los datos montados en el servidor. [Requisitos de instalación de Headscale](https://headscale.net/stable/setup/requirements/)

Mantén ambos servidores, los clientes, el router de subred y el servicio de prueba en un laboratorio aislado. Coloca el servicio de prueba en una subred a la que los clientes no tengan acceso directo. Restringe el acceso a la infraestructura externa. Usa un relé de laboratorio si la topología lo requiere. Registra primero los dos clientes de prueba y el router de subred en el servidor de origen. Conserva intacto su estado local de Tailscale durante todo el simulacro.

Antes de detener el servidor de origen, anota el **ID y la IP de tailnet** de cada nodo, el nombre MagicDNS de un nodo par y una ruta de subred aprobada. Confirma que un cliente llega al servicio que está a la escucha y que al otro se le deniega el acceso. Desde el cliente sin permiso, confirma que funciona otra prueba permitida al mismo servidor de aplicación a través del router, como una solicitud a un segundo puerto. Repite las tres pruebas después de la conmutación y de la reversión.

## Haz una copia de SQLite y de la identidad del servidor

Mantén juntos los **componentes de la misma copia de seguridad**. Localiza las rutas en la configuración de la instalación en uso antes de crear el archivo.

| Qué incluir | Qué comprobar |
|---|---|
| SQLite y directorio de datos | La ruta configurada de la base de datos, los archivos de diario si existen y la clave Noise. Incluye la clave del relé integrado si está habilitado. |
| Configuración y política | Incluye la política si se almacena en un archivo y, si existe, el archivo de registros DNS adicionales. Si la política se almacena en la base de datos, se copia con SQLite. Guarda por separado los archivos referenciados fuera de los directorios estándar. |
| Dependencias del punto de acceso | Conserva la configuración del proxy inverso, el material TLS de confianza o el procedimiento de emisión y el registro DNS del laboratorio. Documenta los ajustes específicos del servicio, las reglas del cortafuegos y quién gestiona cada dependencia. |

Las [instrucciones de copia de seguridad de Headscale](https://headscale.net/stable/setup/upgrade/) indican que debes detener el servicio y copiar los dos directorios estándar. Detén también cualquier otro proceso que escriba en la base de datos. En el modo de registro previo a la escritura (WAL) de SQLite, un cambio confirmado aún podría estar en el WAL. Si queda un archivo WAL, guárdalo junto a la base de datos correspondiente. [Registro previo a la escritura en SQLite](https://sqlite.org/wal.html)

En el servidor de origen, usa una cuenta con acceso a sudo. Estos comandos crean un directorio privado y archivan las rutas estándar. Si una ruta respaldada es un enlace simbólico, guarda también su destino. Los comandos de copia de seguridad se detienen si alguno falla. Si fallan después de detener Headscale, investiga el error y vuelve a iniciar el servidor de origen antes de reprogramar el simulacro.

```bash
(
  set -e
  umask 077
  backup_dir=$(mktemp -d)
  printf '%s\n' "$backup_dir"
  sudo systemctl stop headscale
  sudo tar --numeric-owner -C / -cpf - etc/headscale var/lib/headscale \
    > "$backup_dir/headscale.tar"
  cd "$backup_dir"
  sha256sum headscale.tar > headscale.tar.sha256
  tar -tf headscale.tar
)
```

Contrasta el contenido del archivo con tu inventario. Guarda el archivo, la suma de comprobación y las dependencias separadas fuera del servidor, en un almacenamiento cifrado con acceso restringido. Una suma de comprobación detecta cambios accidentales al compararla con una copia de confianza. El archivo contiene claves privadas y podría contener credenciales. Mantén detenido el servidor de origen durante la conmutación y conserva su estado original para la reversión.

## Restaura en el servidor de reemplazo

Pon en marcha el cronómetro de recuperación cuando declares que el servidor de origen no está disponible. Incluye la recuperación del archivo y la preparación del reemplazo en el tiempo medido si ocurren después de ese momento. Anota si el reemplazo ya estaba aprovisionado.

1. Copia el conjunto de respaldo en un directorio privado del servidor de reemplazo aislado. Instala la misma versión de Headscale. Una actualización de Headscale puede migrar la base de datos. Programa cualquier cambio de versión como un ejercicio aparte. [Orden de actualización de Headscale](https://headscale.net/stable/setup/upgrade/)
2. Detén Headscale en el servidor de reemplazo. Mueve a otro lugar los directorios iniciales `/etc/headscale` y `/var/lib/headscale`, si existen. Restaura en directorios vacíos para impedir que los archivos antiguos de base de datos o de diario se mezclen con los restaurados.
3. En el servidor de reemplazo, ejecuta los comandos siguientes desde el directorio privado que contiene la copia de seguridad. La extracción solo se ejecuta si la suma de comprobación es válida.

   ```bash
   sha256sum -c headscale.tar.sha256 &&
     sudo tar --numeric-owner -C / -xpf headscale.tar
   ```

4. Restaura las dependencias externas. Confirma la propiedad y los permisos de acceso con la cuenta del servicio en el reemplazo, incluido el acceso de escritura al directorio de SQLite. Confirma que existen las claves y la política configuradas. La [guía de configuración de Headscale](https://headscale.net/stable/ref/configuration/) explica cómo encontrar los ajustes para la versión correspondiente. Con Headscale detenido, copia el directorio restaurado de la base de datos a una ubicación separada con permiso de escritura y ejecuta `PRAGMA quick_check;` en la copia con la CLI de SQLite. El resultado esperado es `ok`.
5. Apunta el **registro DNS de control exclusivo del laboratorio** al reemplazo. Conserva la misma `server_url` y mantén el servidor de origen fuera del punto de acceso. Espera a que caduquen las respuestas DNS almacenadas en caché dentro del laboratorio.
6. En el reemplazo, valida la configuración e inicia Headscale. Detente e investiga el error si falla alguno de los dos comandos.

   ```bash
   sudo headscale configtest &&
     sudo systemctl start headscale
   ```

7. Comprueba desde los clientes que el nombre de host de control lleva al reemplazo y que su certificado TLS es de confianza. Después, revisa los registros del reemplazo y las listas de nodos y rutas. La comprobación de integridad de la base de datos y estos comandos del servidor te dan una primera visión. Las pruebas desde los clientes determinan si funciona la red restaurada.

   ```bash
   sudo journalctl -u headscale -n 50 --no-pager
   sudo headscale nodes list
   sudo headscale nodes list-routes
   ```

## Comprueba las reconexiones, el DNS, las rutas y la política

Usa los dos clientes ya registrados. Si hace falta forzar sesiones nuevas, reinicia sus procesos de Tailscale sin cerrar sesión ni volver a registrarlos. Anota las acciones que hayas tenido que realizar en los clientes. El tráfico entre pares y las políticas anteriores pueden seguir funcionando durante una caída del servidor de control gracias al estado de red guardado en caché por los clientes. Confirma que hay nuevas sesiones de control en el reemplazo antes de contar las reconexiones. [Comportamiento de Tailscale cuando falla el servidor de coordinación](https://tailscale.com/docs/reference/coordination-server-down)

| Comprobación | Evidencia que debes registrar |
|---|---|
| **Reconexión** | El reemplazo muestra actividad reciente de los clientes. Compara los ID y las IP originales de los nodos. Anota cuántos clientes se reconectaron sobre el total y si alguno tuvo que volver a iniciar sesión. |
| **DNS** | Ejecuta `getent ahostsv4` con el nombre MagicDNS completo del nodo par desde un cliente Linux. Compara la respuesta con la IP del nodo que anotaste. Si usas DNS dividido o registros adicionales, consulta un ejemplo de cada tipo que utilices. [DNS de Headscale](https://headscale.net/stable/ref/dns/) |
| **Ruta de subred** | Compara los prefijos aprobados y los que se están sirviendo con `headscale nodes list-routes`. Desde el cliente con permiso, envía una solicitud a la aplicación detrás del router y comprueba el cuerpo de la respuesta. Los clientes Linux necesitan tener activada la aceptación de rutas. [Rutas de subred de Headscale](https://headscale.net/stable/ref/routes/) |
| **Política de acceso** | Abre una conexión nueva desde cada cliente al mismo servicio que está a la escucha. La solicitud permitida debería prosperar y la denegada debería fallar dentro del tiempo de espera que elijas. Confirma la ruta del cliente sin permiso y ejecuta otra prueba autorizada antes de atribuir el fallo a la política. [Política de acceso de Headscale](https://headscale.net/stable/ref/policy/) |

Para comprobar un servicio, usa una URL de prueba detrás del router con una respuesta conocida. Sustituye la dirección y el puerto del ejemplo por los valores de tu laboratorio. Ejecuta el comando desde cada cliente y anota el resultado. Un tiempo de espera agotado por sí solo no identifica la causa.

```bash
curl --fail --silent --show-error --max-time 5 http://192.0.2.10:8080/health
```

Detén el cronómetro de recuperación cuando se hayan superado todas las comprobaciones necesarias. Anota la fecha y hora del archivo y el último cambio conocido en el origen. Revisa lo ocurrido después de tomar la copia, sobre todo las bajas de nodos, las nuevas inscripciones, las aprobaciones de rutas, los cambios de política y las rotaciones de claves. Aplica las correcciones necesarias antes de exponer cualquier servicio de producción restaurado.

## Vuelve al servidor original

Inicia un cronómetro independiente al decidir la reversión. Detén el reemplazo y retíralo del punto de acceso del laboratorio. Vuelve a apuntar el registro DNS o el destino del proxy al servidor original e inicia su servicio con los datos que conservaste. Espera a que caduquen las respuestas DNS del punto de acceso almacenadas en caché. Confirma las nuevas sesiones de control en la instancia original y repite las pruebas de DNS, rutas y política antes de detener el cronómetro de reversión.

Si el servidor original se ha perdido, volver a apuntar el registro DNS a ese servidor no recuperará el servicio. Usa otro servidor limpio con el conjunto de respaldo guardado y la misma versión del software. Si el reemplazo aceptó cambios después de la conmutación, concílialos antes de volver al original. Mantén un único servidor atendiendo el punto de acceso de control durante la transición.

## Registra el resultado del simulacro

El 29 de diciembre de 2026 hice el simulacro con Headscale v0.29.9, SQLite y Tailscale v1.106.6. Usé espacios de nombres de red y directorios de datos independientes para las instancias original y de reemplazo en una sola máquina virtual Linux sin conexión externa. Una IP flotante mantuvo la misma URL de control HTTP. Reinicié Tailscale en los nodos registrados sin modificar su estado local.

| Comprobación | Resultado observado |
|---|---|
| Reconexión de clientes | Se reconectaron 3 de 3 nodos en cada sentido. Los dos clientes y el router de subred conservaron los ID de nodo y las IP de tailnet sin volver a iniciar sesión. |
| MagicDNS | Tras la restauración y la reversión, ambos clientes resolvieron el nombre MagicDNS completo del router a su IP de tailnet original. |
| Ruta de subred | El prefijo restaurado siguió aprobado y en servicio. El cliente con permiso accedió a la aplicación detrás del router después de ambos cambios. |
| Política de acceso | En ambos cambios, se agotó el tiempo de espera del cliente sin permiso en el puerto restringido y el cliente accedió a un puerto permitido del mismo servidor de aplicación. |
| Tiempo de recuperación | **36,01 segundos** desde que declaré la interrupción hasta que el reemplazo superó todas las comprobaciones. También se verificaron la suma de comprobación del archivo y la integridad de SQLite. |
| Resultado de la reversión | **72,12 segundos** para volver a la instancia original y superar las mismas comprobaciones. |

Los tiempos corresponden a una sola ejecución completa con el reemplazo preparado de antemano y un archivo local. Un tiempo de espera más corto en el laboratorio interrumpió una ejecución anterior durante las pruebas de TCP a través del router. El laboratorio consultó MagicDNS directamente. La integración con el resolutor del sistema, los cambios de DNS del punto de acceso, TLS y el reenvío por relé requieren comprobaciones por separado.

Guarda los tiempos de recuperación y reversión junto con el inventario de la copia de seguridad y los resultados de las pruebas. Aplica las mismas comprobaciones en el siguiente ejercicio para comparar tiempos y detectar pérdidas de cobertura. Si estás decidiendo quién debe operar el plano de control, consulta la [comparativa de Tailscale y Headscale](/articles/tailscale-vs-headscale-comparison-guide/).
