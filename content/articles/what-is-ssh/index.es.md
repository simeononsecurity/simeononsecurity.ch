---
title: "Guía de SSH: acceso remoto seguro, claves y transferencia de archivos"
date: 2023-06-14
lastmod: 2026-11-29
toc: true
draft: false
description: "Aprende qué hace SSH, cómo crear claves, verificar claves de host, transferir archivos y administrar la configuración del cliente y del servidor."
tags: ["SSH", "Secure Shell", "acceso remoto", "administración remota", "cifrado", "autenticación", "integridad de datos", "portabilidad", "transferencia de archivos", "SCP", "SFTP", "claves SSH", "Ed25519", "configuración SSH", "hosts conocidos", "protocolo de red", "ejecución remota de comandos", "OpenSSH", "autenticación de dos factores", "criptografía de clave pública", "dirección IP", "nombre de dominio", "terminal", "línea de comandos", "seguridad", "administradores de sistemas", "desarrolladores", "métodos de autenticación", "túnel"]
cover: "/img/cover/A_cartoon_illustration_of_a_person_securely_connecting.webp"
coverAlt: "Una ilustración muestra a una persona que se conecta de forma segura a un servidor mediante SSH."
coverCaption: ""
---

**¿Qué es SSH y cómo se usa?**

**SSH** (Secure Shell) es un protocolo de red para iniciar sesión de forma remota y cifrada, ejecutar comandos, redirigir puertos y transferir archivos. Un cliente SSH se conecta a un servidor SSH a través de una red no confiable. El servidor demuestra su identidad mediante una clave de host y, después, el usuario se autentica con una contraseña, una clave pública u otro método configurado.

El [manual de OpenBSD `ssh(1)`](https://man.openbsd.org/ssh) describe el cliente como una herramienta para la comunicación cifrada segura entre hosts no confiables. Esta guía se centra en **OpenSSH**, la implementación presente en muchos sistemas Linux, macOS, BSD y Windows.

{{< youtube id="Atbl7D_yPug" enable="true" >}}

**Nivel:** Principiante. **Tiempo:** 15 minutos.

## Puntos clave

- SSH comprueba la clave de host del servidor antes de autenticar al usuario.
- Una clave Ed25519 protegida con una frase de contraseña es el punto de partida recomendado para nuevos usuarios.
- Usa `ssh` para comandos remotos, `scp` para copiar archivos y `sftp` para transferencias interactivas.
- Prueba una clave nueva en otra sesión antes de desactivar la autenticación por contraseña.

## Antes de empezar

- Instala un cliente OpenSSH en tu equipo local.
- Obtén el nombre de host o la dirección IP del servidor, el nombre de la cuenta, el puerto SSH y un método aprobado de autenticación.
- Consigue la huella de la clave de host del servidor en una consola confiable, un registro del administrador u otra fuente independiente.
- Mantén disponible una sesión actual con contraseña o una consola local cuando instales una clave pública o cambies la configuración del servidor.

Los comandos de shell de esta guía usan sintaxis POSIX en Linux, macOS, BSD o un entorno compatible. Los usuarios de OpenSSH en Windows deben adaptar las rutas y los comandos de permisos para PowerShell o WSL. Ejecuta los comandos del cliente en tu equipo local. Ejecuta los del servidor, incluido `sshd -t`, en el servidor SSH con acceso a su configuración y claves de host.

## SSH de un vistazo

| Tarea | Herramienta | Resultado |
|------|-------------|-----------|
| **Inicio de sesión remoto** | `ssh` | Abrir un shell o ejecutar un comando en un host remoto |
| **Creación de claves** | `ssh-keygen` | Crear una clave privada y su clave pública correspondiente |
| **Copia de archivos** | `scp` | Copiar archivos mediante una conexión SSH |
| **Transferencia interactiva** | `sftp` | Explorar y transferir archivos mediante SFTP |
| **Configuración del cliente** | `~/.ssh/config` | Guardar opciones de conexión por host |
| **Configuración del servidor** | `/etc/ssh/sshd_config` | Configurar el demonio OpenSSH |

*El canal cifrado protege el transporte. Aun así, comprueba el destino, limita las claves y revisa cada comando remoto.*

## Ventajas de SSH

SSH separa la **autenticación del host** de la **autenticación del usuario**. El cliente comprueba la clave de host del servidor, su identidad criptográfica. Después, el servidor comprueba la contraseña del usuario, su clave pública u otro método permitido.

1. **Seguridad**: SSH cifra la sesión entre el cliente y el servidor. El cifrado protege las credenciales, los comandos y los datos recibidos mientras atraviesan una red no confiable.

2. **Autenticación**: SSH admite contraseñas, claves públicas, métodos keyboard-interactive y otros métodos aprobados por el servidor. La autenticación de clave pública mantiene la clave privada en el cliente y demuestra que el usuario la posee al iniciar sesión.

3. **Integridad de datos**: El transporte SSH protege los mensajes frente a modificaciones no detectadas. Una sesión cifrada válida también depende de verificar correctamente la clave de host.

4. **Portabilidad**: Hay clientes y servidores OpenSSH para Linux, macOS, BSD y Windows. El mismo flujo básico con `ssh`, `scp` y `sftp` funciona en esas plataformas.

5. **Flexibilidad**: SSH admite comandos remotos, transferencia de archivos, redirección de puertos y otras funciones de conexión. Usa cada función solo para un propósito aprobado y un destino verificado.

| Método de autenticación | Ventaja | Compromiso operativo |
|------------------------|---------|----------------------|
| **Contraseña** | Familiar y fácil de implementar | Expuesta a intentos de adivinación y reutilización de credenciales |
| **Clave pública** | La clave privada permanece en el cliente | Requiere planificar el ciclo de vida y la recuperación de la clave |
| **Clave pública con frase de contraseña** | Añade protección si alguien copia el archivo de la clave privada | Requiere introducir la frase o usar un agente SSH |
| **Keyboard-interactive o autenticación multifactor (MFA)** | Añade un desafío controlado por el servidor | Necesita soporte del servidor y del cliente |

***Una clave de usuario protegida con frase de contraseña es la opción predeterminada para la administración interactiva.***

## Cómo usar SSH

### Generar claves SSH

Antes de usar la autenticación de clave pública, crea un par de claves SSH. El par contiene una **clave pública** para la cuenta remota y una **clave privada** para el cliente local. Coloca la clave pública en `~/.ssh/authorized_keys` de la cuenta remota. Conserva la clave privada en el cliente y protégela con una frase de contraseña.

1. Instala **OpenSSH** en tu equipo local si no está instalado. Consulta la documentación oficial del sistema operativo.

2. Abre un terminal o una línea de comandos y ejecuta este ejemplo RSA original:

```shell

ssh-keygen -t rsa -b 4096

```

Para una clave de usuario nueva, usa **Ed25519** en sistemas con soporte actual de OpenSSH:

```shell
ssh-keygen -t ed25519 -C "reader@example.com"
```

El manual actual de OpenBSD indica que Ed25519 es el tipo predeterminado cuando `ssh-keygen` no recibe la opción `-t`. El comando RSA original sigue siendo útil en sistemas antiguos o por requisitos de compatibilidad. La opción `-b` controla el tamaño de la clave RSA. Ed25519 usa un tamaño fijo.

3. Cuando se te solicite, escribe un nombre de archivo y una frase de contraseña segura. Pulsa Enter para aceptar el nombre predeterminado solo si esa clave servirá a la cuenta prevista. Una frase vacía deja una copia de la clave privada sin protección en reposo.

4. Se generará el par de claves. La clave pública termina en `.pub`. La clave privada no tiene extensión y debe mantenerse secreta.

Instala la clave pública mediante una sesión existente con contraseña o una consola local. En un sistema con `ssh-copy-id`, ejecuta:

```shell
ssh-copy-id -i ~/.ssh/id_ed25519.pub username@remote_server_ip
```

Usa `~/.ssh/id_ed25519.pub` con el comando Ed25519. El comando RSA conservado crea `~/.ssh/id_rsa.pub`, así que sustituye la ruta al instalar una clave RSA. Si no está disponible `ssh-copy-id`, ejecuta esto en el cliente mediante una sesión existente con contraseña:

```shell
cat ~/.ssh/id_ed25519.pub | ssh username@remote_server_ip 'umask 077 && mkdir -p ~/.ssh && cat >> ~/.ssh/authorized_keys'
```

El comando crea un directorio `.ssh` remoto protegido y añade una línea con la clave pública. Comprueba que el archivo remoto `~/.ssh/authorized_keys` contiene la clave prevista. El archivo enumera las claves públicas autorizadas para iniciar sesión. Si solo tienes acceso por consola local, añade allí la misma línea de clave y establece el modo de `~/.ssh` en `700` y el de `authorized_keys` en `600`.

Si elegiste el ejemplo RSA, sustituye cada ruta posterior `id_ed25519` por `id_rsa`.

Abre otro terminal y prueba la clave antes de cambiar la autenticación del servidor:

```shell
ssh -o PreferredAuthentications=publickey -o PasswordAuthentication=no -i ~/.ssh/id_ed25519 username@remote_server_ip
```

Confirma que la nueva sesión abre la cuenta prevista. Mantén abierta la sesión actual por si falla la prueba.

Comprueba la huella de una clave pública antes de instalarla o auditarla:

```shell
ssh-keygen -l -f ~/.ssh/id_ed25519.pub
```

*No pegues una clave privada en un ticket, chat, historial del shell ni comando remoto. Sustitúyela si sospechas que se ha divulgado y elimina su clave pública de todas las cuentas autorizadas.*

### Conectarse a un servidor remoto

Sigue estos pasos para conectarte a un servidor remoto mediante SSH:

1. Obtén la **dirección IP** o el nombre de dominio del servidor remoto.

2. Abre un terminal o una línea de comandos e inicia una conexión SSH con:

```shell
ssh username@remote_server_ip
```

Sustituye `username` por tu nombre de usuario en el servidor y `remote_server_ip` por la dirección IP o el nombre de dominio reales.

3. En la primera conexión, SSH muestra una advertencia sobre la clave de host. Antes de aceptarla, compara la huella con una consola confiable, un registro del administrador u otra fuente independiente. El cliente guarda las claves aceptadas en `~/.ssh/known_hosts`.

4. Cuando se solicite, introduce la contraseña de la cuenta o la frase de la clave privada elegida. Selecciona una clave concreta con `-i`:

```shell
ssh -i ~/.ssh/id_ed25519 username@remote_server_ip
```

5. Si la autenticación funciona, SSH abre el shell remoto. Investiga cualquier cambio de clave de host antes de volver a iniciar sesión. No omitas su comprobación para silenciar una advertencia.

Para inspeccionar las huellas guardadas de hosts conocidos, ejecuta:

```shell
ssh-keygen -l -f ~/.ssh/known_hosts
```

### Transferir archivos con SSH

SSH también admite transferencias seguras de archivos. **SCP** copia archivos mediante una conexión SSH. **SFTP** ofrece una sesión interactiva para transferir archivos.

1. Abre un terminal o una línea de comandos en tu equipo local.

2. Usa este comando para copiar un archivo local al servidor remoto:

```shell

scp /path/to/local/file username@remote_server_ip:/path/to/remote/location

```

Sustituye `/path/to/local/file` por la ruta y el nombre reales del archivo local. Sustituye también `username@remote_server_ip:/path/to/remote/location` por el usuario, el servidor y la ubicación remota adecuados.

Si la configuración del cliente no selecciona la clave prevista, indica una clave privada concreta con `-i`:

```shell
scp -i ~/.ssh/id_ed25519 /path/to/local/file username@remote_server_ip:/path/to/remote/location
```

3. La primera conexión suele mostrar una advertencia sobre la autenticidad del host. Comprueba la huella del servidor antes de continuar.

4. Si se solicita, introduce la contraseña de la cuenta o la frase de la clave privada elegida. El archivo se copiará mediante la conexión SSH.

Para una sesión interactiva del protocolo SSH File Transfer Protocol (SFTP), usa:

```shell
sftp username@remote_server_ip
```

Desde OpenSSH 9.0, `scp` utiliza SFTP de forma predeterminada. La opción `-O` selecciona el protocolo SCP heredado por compatibilidad con un servidor o patrón de nombre de archivo que lo requiera. Prefiere el modo predeterminado, salvo que exista un caso de compatibilidad documentado que requiera `-O`.

### Configuración de SSH

Los archivos de configuración de SSH personalizan el comportamiento del cliente y del servidor. El archivo principal del servidor suele ser `/etc/ssh/sshd_config`. El archivo del cliente por usuario es `~/.ssh/config`.

Crea un alias del cliente para reutilizar la misma configuración revisada en conexiones repetidas:

```sshconfig
Host lab-server
    HostName remote_server_ip
    User username
    IdentityFile ~/.ssh/id_ed25519
    IdentitiesOnly yes
```

Conéctate con el alias:

```shell
ssh lab-server
```

`IdentityFile` selecciona la clave. `IdentitiesOnly yes` limita las claves ofrecidas a las identidades configuradas. Protege el directorio y el archivo de configuración del cliente:

```shell
chmod 700 ~/.ssh
chmod 600 ~/.ssh/config
```

El demonio OpenSSH lee por defecto las claves públicas de `~/.ssh/authorized_keys`. En el servidor, antes de aplicar un cambio, comprueba la sintaxis de la configuración del demonio y la disponibilidad de las claves de host:

```shell
sshd -t
```

Ejecuta esta comprobación en el servidor con los permisos necesarios para leer su configuración y las claves de host. No comprueba la clave autorizada de un usuario ni demuestra que funcione el inicio de sesión con clave pública. Mantén abierta una sesión existente mientras pruebas una nueva clave. Establece `PasswordAuthentication no` solo cuando funcione el inicio de sesión con clave pública en otra sesión y exista una vía de recuperación.

| Área de configuración | Archivo u opción | Pregunta de revisión |
|----------------------|------------------|----------------------|
| **Alias del cliente** | `~/.ssh/config` | ¿El alias apunta al host y usuario previstos? |
| **Identidad del cliente** | `IdentityFile` | ¿La clave corresponde a la cuenta prevista? |
| **Selección de identidad** | `IdentitiesOnly` | ¿El cliente ofrecerá solo la clave revisada? |
| **Autorización del servidor** | `~/.ssh/authorized_keys` | ¿Cada clave tiene propietario y plan de retirada? |
| **Alternativa de contraseña** | `PasswordAuthentication` | ¿Hay una vía de recuperación probada antes del cambio? |

## Solución de problemas de SSH

Empieza por la configuración evaluada del cliente y la salida detallada. Estas comprobaciones muestran alias, usuarios, claves y rutas de archivos de host incorrectos sin cambiar la configuración del servidor:

```shell
ssh -G lab-server
ssh -vvv lab-server
```

Si falla la autenticación con clave, comprueba lo siguiente en orden:

- **Identidad del host**: Compara la huella mostrada con un registro confiable.
- **Par de claves**: Compara la huella de la clave pública local con la instalada para la cuenta remota.
- **Permisos de archivos**: Protege `~/.ssh`, `config`, las claves privadas y `authorized_keys` frente a otros usuarios.
- **Selección del cliente**: Revisa `IdentityFile` e `IdentitiesOnly` en la configuración evaluada.
- **Sintaxis del servidor**: Ejecuta `sshd -t` antes de recargar una configuración modificada.
- **Vía de recuperación**: Mantén una sesión administrativa aparte hasta que funcione un nuevo inicio de sesión.

Si falla la conexión, separa la comprobación de red de la de autenticación:

- **Resolución de nombres**: Prueba el nombre de host con las herramientas DNS del sistema operativo. Usa la IP del servidor solo después de confirmarla con una fuente confiable.
- **Puerto y cortafuegos**: Usa el puerto SSH configurado. Confirma que el cortafuegos del servidor permite la red del cliente.
- **Conexión rechazada**: Comprueba que el demonio SSH esté activo y escuchando en la dirección y el puerto previstos.
- **Tiempo de espera agotado**: Revisa el enrutamiento, los grupos de seguridad, los cortafuegos del host y el acceso VPN antes de cambiar claves.
- **Registros del servidor**: Revisa los registros del demonio SSH para identificar el usuario, la clave o la política que provocó el rechazo.
- **Permisos de la clave remota**: Confirma que la cuenta sea propietaria de `~/.ssh`, que `authorized_keys` tenga permisos restrictivos y que el directorio personal permita a SSH leer la ruta.

## Conclusión

SSH es un protocolo seguro para acceder y administrar servidores y equipos de forma remota. El cifrado, las comprobaciones de claves de host, los métodos de autenticación y las herramientas de transferencia de archivos ayudan a administradores, desarrolladores y otros usuarios autorizados.

Empieza con una clave protegida por frase de contraseña, verifica la huella del servidor, usa un alias del cliente por host y conserva una sesión de recuperación durante los cambios del servidor. Así tendrás un flujo de SSH repetible sin tratar el cifrado como sustituto del control de acceso.

Como siguiente paso, consulta la [guía de endurecimiento de Linux](/articles/dos-and-donts-for-hardening-linux/) para controles del host. Para una administración repetible, revisa [Ansible para principiantes](/articles/ansible-for-beginners/) y su flujo de conexión mediante SSH.

______

## Próximos pasos

- Sustituye los nombres de host, usuarios y rutas de ejemplo por valores revisados para tu entorno.
- Registra las huellas de las claves de host y quién es responsable de cada clave.
- Prueba un segundo inicio de sesión administrativo antes de cambiar los ajustes de contraseña o del cortafuegos.
- Añade la revisión de la configuración SSH al proceso de endurecimiento del sistema y automatización.

## Referencias

- [SSH en Wikipedia](https://en.wikipedia.org/wiki/Secure_Shell)
- [Documentación de SCP](https://man.openbsd.org/scp)
- [Documentación del archivo de configuración SSH](https://man.openbsd.org/sshd_config)
- [Manual de OpenSSH `ssh-keygen(1)`](https://man.openbsd.org/ssh-keygen)
- [Manual de OpenSSH `ssh(1)`](https://man.openbsd.org/ssh)
- [Manual de OpenSSH `ssh_config(5)`](https://man.openbsd.org/ssh_config)
- [Manual de OpenSSH `sshd(8)`](https://man.openbsd.org/sshd)
- [Notas de publicación de OpenSSH](https://www.openssh.org/releasenotes.html)
