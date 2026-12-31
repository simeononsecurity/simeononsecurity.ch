---
title: "Tailscale frente a Headscale"
date: 2026-05-24
lastmod: 2026-12-31
toc: true
draft: false
description: "Compara Tailscale y Headscale por su modelo de alojamiento, gestión de identidades, funciones, costes, operación y soporte para elegir una VPN en malla con WireGuard que se ajuste a tus necesidades."
genre: ["VPN", "Seguridad de redes", "Alojamiento propio", "WireGuard", "Confianza cero", "Redes en malla", "Código abierto", "Infraestructura en la nube", "Acceso remoto", "Gestión de redes"]
tags: ["tailscale frente a headscale", "headscale frente a tailscale", "vpn con alojamiento propio", "vpn con wireguard", "vpn en malla", "redes de confianza cero", "alternativa a tailscale", "configuración de headscale", "comparativa de vpn", "vpn de código abierto", "precios de tailscale", "funciones de headscale", "malla con wireguard", "red privada", "rendimiento de vpn", "funciones de tailscale", "instalación de headscale", "redes en malla", "acceso remoto seguro", "seguridad de vpn", "coordinación de redes", "tailnet", "despliegue de vpn", "vpn empresarial", "vpn para laboratorio doméstico", "redes con alojamiento propio", "coste de tailscale", "headscale con docker", "gestión de vpn", "servidor de coordinación de wireguard"]
cover: "/img/cover/tailscale-vs-headscale-comparison-guide.webp"
coverAlt: "Ilustración de una red en malla con dispositivos interconectados por líneas luminosas sobre un fondo oscuro. Los dispositivos aparecen como iconos estilizados de colores vivos que representan conexiones seguras."
coverCaption: ""
---

## Introducción

**Tailscale** gestiona el servicio de coordinación de tu VPN de malla [WireGuard](https://www.wireguard.com/). **Headscale** te permite alojar un servidor de coordinación compatible y usar los clientes de Tailscale en tus dispositivos. Elige entre un servicio gestionado y asumir la responsabilidad del servidor, sus datos y su recuperación.

Ambas opciones admiten conexiones directas entre pares. Si los pares necesitan un relé, el recorrido del tráfico depende de la configuración de los relés y de los servidores a los que ambos dispositivos tengan acceso.

______

## Conceptos básicos de las VPN en malla y WireGuard

Antes de comparar las dos opciones, conviene entender la tecnología que comparten.

### ¿Qué es WireGuard?

**WireGuard** es un protocolo VPN moderno de alto rendimiento con estas características:
- **Rendimiento excepcional:** Hasta 10 veces más rápido que OpenVPN
- **Superficie de ataque mínima:** Solo ~4,000 líneas de código (frente a más de 100,000 en OpenVPN)
- **Criptografía moderna:** Curve25519, ChaCha20, Poly1305
- **Integrado en el kernel de Linux:** Desde Linux 5.6 (2020)

### ¿Qué es una VPN en malla?

Una **VPN en malla** establece conexiones directas entre dispositivos y evita que todo el tráfico tenga que pasar por un servidor central:
- **Conexiones directas:** Los dispositivos se conectan directamente entre sí cuando es posible
- **Travesía de NAT:** Atraviesa automáticamente firewalls y NAT
- **Menor latencia:** Evita saltos innecesarios por servidores centrales
- **Mejor rendimiento:** Aprovecha todo el ancho de banda entre pares

### La función de los servidores de coordinación

WireGuard por sí solo es un protocolo. Para crear una VPN en malla, necesitas un **servidor de coordinación** (o plano de control) que cumpla estas funciones:
- Gestionar la autenticación y autorización de dispositivos
- Distribuye las claves públicas de los pares
- Facilitar la travesía de NAT y el descubrimiento de pares
- Gestionar las políticas de control de acceso
- Proporcionar resolución DNS dentro de la red

**Tailscale** y **Headscale** son servidores de coordinación que se encargan de estas tareas.

______

## Comparación general entre Tailscale y Headscale

| Aspecto | Tailscale | Headscale |
| --- | --- | --- |
| **Plano de control** | Tailscale aloja y mantiene el servicio | Tú alojas y mantienes el servidor |
| **Licencia** | Servicio alojado con componentes de cliente de código abierto | Servidor con licencia BSD de 3 cláusulas |
| **Software cliente** | Clientes Tailscale | Clientes Tailscale compatibles |
| **Alcance de la red** | Tailnet gestionada desde la consola de administración | Una tailnet por servidor de Headscale |
| **Costes** | Cuota del plan y cargos por uso cuando correspondan | Alojamiento, ancho de banda y tiempo del personal |

______

{{< section-alias "planes-de-desarrollo" "planes-de-tailscale-2026" "estado-de-headscale-2026" >}}

## Comparación detallada de funciones

Esta tabla compara el servicio alojado de Tailscale y **Headscale v0.29.9**. Consulta los límites de tu plan de Tailscale y de la plataforma cliente. Si despliegas Headscale, usa la documentación de la versión de tu servidor y prueba los clientes y las políticas que piensas usar. [Funciones de Tailscale](https://tailscale.com/docs/features) · [Funciones de Headscale v0.29.9](https://github.com/juanfont/headscale/blob/v0.29.9/docs/about/features.md)

### Funciones básicas de red

| Función | Tailscale | Headscale v0.29.9 |
| --- | --- | --- |
| **Malla WireGuard y atravesamiento de NAT** | Disponible | Disponible mediante los clientes de Tailscale |
| **Enrutadores de subred y nodos de salida** | Disponibles | Disponibles |
| **Conmutación por error de rutas** | Enrutadores redundantes que anuncian el mismo prefijo | Conmutación entre rutas del mismo prefijo. Planifica por separado la recuperación del servidor de coordinación |
| **MagicDNS y DNS dividido** | Disponibles | Disponibles, con registros DNS adicionales opcionales |
| **IPv4 e IPv6** | Disponibles | Disponibles |

Consulta la [conmutación por error de rutas en Headscale](https://headscale.net/stable/ref/routes/#high-availability).

### Control de acceso y seguridad

| Función | Tailscale | Headscale v0.29.9 |
| --- | --- | --- |
| **ACL, Grants y etiquetas** | Disponibles | Disponibles con límites en la sintaxis de las políticas |
| **Proveedor de identidad** | Inicio de sesión gestionado con proveedores compatibles | Registro mediante OIDC. Las declaraciones de grupo de OIDC no se incorporan a los grupos de ACL |
| **Reglas del estado de seguridad del dispositivo** | Los atributos varían según el plan | No disponibles |
| **Tailnet Lock** | Disponible | No disponible |

Consulta los [límites de las políticas de Headscale](https://headscale.net/stable/ref/policy/), la [configuración OIDC de Headscale](https://headscale.net/stable/ref/oidc/) y la [documentación de Tailnet Lock de Tailscale](https://tailscale.com/docs/features/tailnet-lock).

### Gestión y administración

| Función | Tailscale | Headscale v0.29.9 |
| --- | --- | --- |
| **Administración** | Consola de administración alojada y API REST | Línea de comandos del servidor y API REST y gRPC. Las interfaces web de la comunidad son proyectos independientes |
| **Clientes móviles** | Tailscale para Android e iOS | Las mismas aplicaciones configuradas para un servidor de coordinación personalizado |
| **Registros de flujos de red** | Disponibles en los planes que los incluyen | No disponibles. Usa los registros del servidor y de los clientes para el diagnóstico |

Consulta la [documentación de la API de Headscale](https://headscale.net/stable/ref/api/) y los [registros de flujos de red de Tailscale](https://tailscale.com/docs/features/logging/network-flow-logs).

### Funciones avanzadas

| Función | Tailscale | Headscale v0.29.9 |
| --- | --- | --- |
| **Tailscale SSH** | Disponible en clientes compatibles | Disponible. Comprueba la plataforma cliente y la política SSH |
| **Taildrop y Taildrive** | Disponibles | Disponibles |
| **Serve y Funnel** | Compartición privada con Serve y pública con Funnel | Ninguna de las dos funciones está disponible en esta versión |
| **DERP** | Mapa de relés de Tailscale con opciones de relés personalizados | Mapa de relés de Tailscale por defecto, con opción de usar un DERP integrado o personalizado |
| **Peer Relay** | Requiere un dispositivo configurado como relé al que se pueda acceder | Disponible con clientes compatibles y una política de relé |

______

## Comparación de precios (2026)

### Precios de Tailscale

Consulta el plan actual para comprobar los límites de usuarios y recursos, las funciones incluidas y la facturación. El plan **Personal** es gratuito para uso personal. Incluye hasta seis usuarios, dispositivos de usuario ilimitados y un cupo separado para los recursos etiquetados. Dimensiona un despliegue de pago según el plan aplicable. [Precios de Tailscale](https://tailscale.com/pricing)

### Costes de Headscale

Headscale no cobra por la licencia de software. Presupuesta **alojamiento, ancho de banda de los relés, supervisión, copias de seguridad y tiempo del personal**. Incluye el trabajo de recuperación y cualquier infraestructura independiente de identidad o retransmisión al comparar el coste total.

______

## Comparación de rendimiento

{{< section-alias "pruebas-de-rendimiento-en-condiciones-reales-2026" "pruebas-de-velocidad-de-transferencia-entre-pares" "pruebas-de-latencia" >}}

### Latencia y velocidad de transferencia

Las **conexiones directas** transportan el tráfico WireGuard entre pares por UDP. Con los mismos dispositivos, versiones de cliente y condiciones de red, el cambio de servidor de coordinación por sí solo no permite predecir una diferencia de velocidad. Influyen el procesador de cada dispositivo, la capacidad del trayecto y las condiciones de la red. Los trayectos directos suelen ofrecer menor latencia y mayor caudal porque evitan el salto por un relé. [Tipos de conexión en Tailscale](https://tailscale.com/docs/reference/connection-types)

Las **conexiones mediante relé** transportan el mismo tráfico cifrado de extremo a extremo a través de otro dispositivo. Los clientes de Tailscale suelen empezar por **DERP** y después intentan conectarse directamente por UDP. Si falla la conexión directa, usan un **Peer Relay** configurado y accesible, si existe. De lo contrario, siguen usando DERP. La distancia, el ancho de banda disponible y la carga del relé influyen en la latencia y el caudal. Headscale usa por defecto el mapa DERP de Tailscale. También permite añadir un relé integrado o relés personalizados. Si eliminas todos los demás relés, un único servidor DERP integrado se convierte en un punto único de fallo. [Configuración DERP en Headscale](https://headscale.net/stable/ref/derp/)

Para comparar tus trayectos, ejecuta `tailscale ping <peer>` y consulta `tailscale status` durante la transferencia. Si una primera respuesta por DERP va seguida de una respuesta directa, ha cambiado el trayecto. Repite la misma transferencia con los mismos dispositivos y versiones de cliente, en el mismo sentido. Registra por separado el tiempo de ida y vuelta y el caudal de cada trayecto confirmado. Si el tráfico sigue pasando por un relé, ejecuta `tailscale netcheck` en ambos dispositivos. [Referencia de la línea de comandos de Tailscale](https://tailscale.com/docs/reference/tailscale-cli)

{{< section-alias "uso-de-recursos" >}}

### Escalabilidad

Headscale recomienda **SQLite**. La compatibilidad con PostgreSQL está en modo de mantenimiento. Dimensiona el despliegue mediante una prueba piloto que refleje el número de nodos, los cambios de ruta, la rotación de dispositivos y el tráfico retransmitido. [Preguntas frecuentes de Headscale](https://headscale.net/stable/about/faq/)

______

## Comparación de seguridad

### Seguridad de la infraestructura

| Aspecto | Tailscale | Headscale |
| --- | --- | --- |
| **Seguridad del servidor de coordinación** | Tailscale mantiene el servicio alojado | Tú proteges el servidor, TLS, la configuración y el acceso administrativo |
| **Tráfico entre pares** | WireGuard cifra los datos de extremo a extremo | El mismo cifrado WireGuard en los clientes |
| **Autorización de nodos** | Tailnet Lock añade firmas de nodos de confianza cuando se activa | Tailnet Lock no está disponible |

### Consideraciones de privacidad

Headscale te permite elegir dónde guardar la **base de datos de coordinación**. Ten en cuenta los metadatos que procesan tu proveedor de identidad, tu proveedor de infraestructura y los relés de terceros que uses. Por ejemplo, el mapa DERP predeterminado sigue dirigiendo a los clientes a los relés de Tailscale cuando necesitan DERP. Los pares cifran los datos de extremo a extremo en los trayectos directos y retransmitidos. [Configuración DERP en Headscale](https://headscale.net/stable/ref/derp/) · [Tipos de conexión en Tailscale](https://tailscale.com/docs/reference/connection-types)

______

## Comparación de configuración y despliegue

### Configuración de Tailscale

**Tiempo necesario:** 5-10 minutos

1. **Crea una cuenta** en [tailscale.com](https://tailscale.com/)
2. **Instala el cliente** en cada dispositivo (con un comando o descargando la aplicación)
3. **Autentícate** mediante OAuth (Google, Microsoft, GitHub, etc.)
4. **Configura las ACL** (opcional, puedes hacerlo más adelante)
5. **¡Listo!** La red queda operativa de inmediato

**Ejemplo de instalación en Linux:**

> **Revisa el instalador antes de ejecutarlo.** Descárgalo en un archivo temporal, inspecciónalo y confirma la distribución del equipo y el origen del paquete. Tras la instalación, ejecuta `tailscale version` y `tailscale status` para verificar el resultado. Si la instalación falla, elimina el paquete con el gestor de paquetes de tu distribución y restaura el estado anterior de los paquetes desde una copia de seguridad del sistema.

```bash
curl -fsSL https://tailscale.com/install.sh -o /tmp/tailscale-install.sh
less /tmp/tailscale-install.sh
sh /tmp/tailscale-install.sh
sudo tailscale up
```

### Configuración de Headscale

**Tiempo necesario:** 30-90 minutos (la primera vez)

1. **Aprovisiona un servidor** (VPS con IP pública, se recomienda 1GB de RAM o más)
2. **Configura el DNS** (un registro A que apunte al servidor)
3. **Instala Headscale** (mediante un gestor de paquetes o Docker)
4. **Configura Headscale** (config.yaml con la URL del servidor, la base de datos, etc.)
5. **Configura los certificados TLS** (se recomienda Let's Encrypt)
6. **Inicia el servicio de Headscale**
7. **Crea usuarios** mediante la CLI con `headscale users create alice`
8. **Instala el cliente de Tailscale** en cada dispositivo
9. **Configura los clientes** para usar el servidor de coordinación personalizado
10. **Registra los nodos** mediante autenticación web o claves de preautenticación
11. **Configura las ACL** (archivo policy.json)

**Ejemplo de instalación de Headscale en Ubuntu:**
```bash
# Instalar Headscale
curl -fsSL https://github.com/juanfont/headscale/releases/download/v0.29.9/headscale_0.29.9_linux_amd64.deb -o headscale.deb
sudo apt install ./headscale.deb

# Configurar Headscale
sudo nano /etc/headscale/config.yaml
# Establecer server_url en https://headscale.example.com

# Iniciar el servicio
sudo systemctl enable --now headscale

# Crear usuario
headscale users create myuser

# En el equipo cliente
sudo tailscale up --login-server=https://headscale.example.com
```

Para registrar un dispositivo sin OIDC, abre la URL de registro que muestra el cliente y aprueba el dispositivo en el servidor. [Autenticación web en Headscale](https://headscale.net/stable/ref/registration/#web-authentication)

**Opción más fácil de configurar.** **Tailscale** es mucho más sencillo de configurar por primera vez.

______

## Complejidad operativa

### Gestión diaria

| Tarea | Tailscale | Headscale |
| --- | --- | --- |
| **Actualizaciones** | Tailscale actualiza el plano de control alojado. Tú gestionas las actualizaciones de clientes y dispositivos | Tú actualizas Headscale, su servidor y tus clientes |
| **Copias de seguridad** | Tailscale se encarga de las copias de seguridad de su plataforma. Tú guardas copias de la política de la tailnet y los ajustes del despliegue | Tú guardas copias de la base de datos, la configuración, las políticas y las claves del servidor |
| **Recuperación** | Tailscale restaura su servicio. Tú recuperas el acceso al proveedor de identidad y los dispositivos, y verificas las rutas y políticas | Tú recuperas el estado de coordinación y los relés que alojas, y verificas los clientes, las rutas y las políticas |

### Carga de mantenimiento

**Tailscale.** Conserva una copia de la política de la tailnet y un plan de recuperación para tu proveedor de identidad, tus dispositivos, tus enrutadores de subred y tus nodos de salida. Si falla la coordinación, los dispositivos en funcionamiento con estado en caché y claves válidas aún podrían conectar con pares conocidos. Los nuevos registros y los cambios de políticas dependen del servicio de coordinación. [Documentación de la política de la tailnet](https://tailscale.com/docs/features/tailnet-policy-file) · [Comportamiento ante una caída de la coordinación de Tailscale](https://tailscale.com/docs/reference/coordination-server-down) · [Seguridad de la plataforma Tailscale](https://tailscale.com/security)

**Headscale.** Antes de actualizar, detén el servicio y guarda una copia de la base de datos y la configuración fuera del servidor. Incluye los archivos de políticas y las claves del servidor que se almacenen por separado, así como los secretos TLS u OIDC que estén fuera de los directorios habituales. Sigue las versiones menores estables en el orden documentado, usa el último parche de cada una y consulta los cambios de configuración en las notas de versión. Prueba la restauración de un estado coherente de la base de datos y la configuración antes de depender de la copia. Tras la recuperación, verifica el registro, las reglas de acceso, las rutas, el DNS y una conexión mediante relé. [Guía de actualización y copias de seguridad de Headscale](https://headscale.net/stable/setup/upgrade/)

Si gestionas el plano de control, practica la [copia de seguridad y restauración de Headscale en un servidor de reemplazo](/articles/headscale-backup-restore-drill/).

**Supervisión.** Asigna a una persona la tarea de comprobar el acceso al plano de control, el vencimiento de los certificados TLS y los fallos en las copias de seguridad. Envía alertas por un canal independiente del servidor Headscale. Mantén privado el [punto de acceso a las métricas de Headscale](https://headscale.net/stable/ref/debug/).

______

## Recomendaciones según el caso de uso

### Elige Tailscale si:

Elige **Tailscale** si prefieres que el proveedor gestione el plano de control, necesitas funciones como Tailnet Lock o Funnel o quieres un acuerdo de asistencia comercial. Verifica qué incluye tu plan y asigna un responsable de las actualizaciones de clientes y de la recuperación de dispositivos.

### Elige Headscale si:

Elige **Headscale** si quieres alojar la base de datos de coordinación y tienes a alguien encargado de aplicar parches en el servidor, mantener el acceso a los relés y probar la recuperación. Antes de migrar, prueba todas las funciones y plataformas cliente que necesites.

### Enfoque híbrido con ambas soluciones

Algunas organizaciones usan **ambas soluciones**:

1. **Tailscale para producción** - Infraestructura crítica con SLA y soporte
2. **Headscale para desarrollo y pruebas** - Entornos de desarrollo rentables
3. **Tailscale para usuarios sin perfil técnico** - Incorporación sencilla del personal
4. **Headscale para equipos técnicos** - Personal de ingeniería con experiencia en alojamiento propio

______

## Escenarios de migración

### Migración de Tailscale a Headscale

**Motivación:** Reducir costes, lograr soberanía sobre los datos y tener más control

**Proceso:**
1. Despliega el servidor de Headscale y comprueba su funcionamiento
2. Prueba Headscale con un subconjunto de dispositivos no críticos
3. Exporta las ACL de Tailscale y adáptalas para Headscale
4. Migra gradualmente los dispositivos al servidor de coordinación de Headscale
5. Actualiza la configuración de DNS y las rutas de subred
6. Cancela la suscripción a Tailscale

**Dificultades:**
- No hay una herramienta de migración automatizada
- Debes volver a autenticar todos los dispositivos
- La sintaxis de las ACL es compatible y requiere pruebas

**Tiempo necesario:** 5-20 horas, según la complejidad

### Migración de Headscale a Tailscale

**Motivación:** Reducir la carga operativa y obtener funciones empresariales y mejor soporte

**Proceso:**
1. Crea una cuenta de Tailscale y configura las ACL
2. Instala los clientes de Tailscale (puedes sustituir los existentes en el mismo dispositivo)
3. Inicia sesión en cada dispositivo en la tailnet alojada de destino. En las plataformas con línea de comandos compatible, usa `tailscale login --login-server=https://controlplane.tailscale.com`
4. Verifica la conectividad y los controles de acceso
5. Retira el servidor de Headscale

**Dificultades:**
- Debes volver a autenticar todos los dispositivos
- Algunos usuarios pueden necesitar cuentas de Tailscale (correo electrónico o SSO)
- Debes gestionar el cambio y comunicarlo a los usuarios

**Tiempo necesario:** 2-8 horas, según el tamaño del despliegue

______

## Comunidad y ecosistema

### Ecosistema de Tailscale

| Recurso | Disponibilidad |
|----------|--------------|
| **Documentación oficial** | ✅ Completa y bien mantenida |
| **Foro de la comunidad** | ✅ Foro activo con participación del personal de Tailscale |
| **Servidor de Discord** | ✅ Muy activo, con personal que responde a las consultas |
| **Incidencias en GitHub** | ❌ Código cerrado (comentarios a través del foro) |
| **Stack Overflow** | ✅ Etiqueta activa con más de 2,000 preguntas |
| **Tutoriales en YouTube** | ✅ Contenido oficial y de la comunidad |
| **Integraciones** | ✅ Docker, Kubernetes, Terraform, Synology, QNAP, etc. |

### Ecosistema de Headscale

| Recurso | Disponibilidad |
|----------|--------------|
| **Documentación oficial** | ✅ Buena, mantenida por la comunidad |
| **Foro de la comunidad** | ⚠️ GitHub Discussions cumple la función de foro |
| **Servidor de Discord** | ✅ Servidor activo de la comunidad |
| **Incidencias en GitHub** | ✅ Código abierto, seguimiento activo de incidencias (más de 38.9 mil estrellas) |
| **Stack Overflow** | ⚠️ Comunidad más pequeña (~100 preguntas) |
| **Tutoriales en YouTube** | ⚠️ Contenido creado por la comunidad |
| **Interfaces web** | ⚠️ Varias opciones de la comunidad (Headscale-UI, Headplane, ouroboros) |
| **Operador de Kubernetes** | ⚠️ Operador mantenido por la comunidad |

**Tamaño de la comunidad (2026):**
- **Tailscale:** Más de 100,000 miembros activos en la comunidad, con el respaldo de una empresa bien financiada
- **Headscale:** Más de 10,000 miembros activos en la comunidad, proyecto de código abierto

______

## Ejemplos de configuración avanzada

### Headscale con Docker Compose

```yaml
version: '3'
services:
  headscale:
    image: headscale/headscale:0.29.9
    container_name: headscale
    restart: unless-stopped
    ports:
      - "127.0.0.1:8080:8080"  # API/web
      - "443:443"              # HTTPS
      - "3478:3478/udp"        # STUN
    volumes:
      - ./config:/etc/headscale
      - ./data:/var/lib/headscale
    command: serve
    environment:
      - TZ=UTC
```

### Ejemplo de ACL de Headscale

```json
{
  "groups": {
    "group:admin": ["alice@", "bob@"],
    "group:developers": ["charlie@", "diana@"]
  },
  "hosts": {
    "production-db": "100.64.0.10/32",
    "staging-db": "100.64.0.20/32"
  },
  "acls": [
    {
      "action": "accept",
      "src": ["group:admin"],
      "dst": ["*:*"]
    },
    {
      "action": "accept",
      "src": ["group:developers"],
      "dst": ["staging-db:5432", "autogroup:self:*"]
    }
  ]
}
```

### Configuración del cliente de Tailscale con Headscale

```bash
# Linux
sudo tailscale up \
  --login-server=https://headscale.example.com \
  --accept-routes \
  --advertise-tags=tag:server

# Con una clave de preautenticación
headscale preauthkeys create --user engineering --expiration 1h

sudo tailscale up \
  --login-server=https://headscale.example.com \
  --authkey=<YOUR_AUTH_KEY>
```

______

## Solución de problemas habituales

### Problemas de Tailscale

| Problema | Solución |
|---------|----------|
| **No hay conexión con el servidor de coordinación** | Revisa el firewall y verifica la conexión a Internet |
| **Falla la conexión directa** | Comprueba ambos dispositivos con `tailscale netcheck`. Usa `tailscale status` para ver qué trayecto con relé está en uso |
| **Latencia alta** | Comprueba que la conexión se haya establecido directamente, sin retransmisión |
| **Clave caducada** | Vuelve a autenticarte o desactiva la caducidad de claves en la consola de administración |
| **Una ACL bloquea el tráfico** | Revisa las reglas de ACL y prueba la configuración |

### Problemas de Headscale

| Problema | Solución |
|---------|----------|
| **Los nodos no se registran** | Comprueba que la URL de Headscale sea accesible y revisa el certificado TLS |
| **Falla la resolución DNS** | Comprueba que MagicDNS esté bien configurado en config.yaml |
| **La retransmisión DERP falla** | Comprueba que el puerto STUN (3478/udp) esté abierto y verifica la configuración de DERP |
| **Los nodos quedan desconectados después de reiniciar** | Comprueba que los clientes estén configurados para iniciarse al arrancar el sistema |
| **Los cambios en las ACL no se aplican** | Recarga Headscale con `systemctl reload headscale` |
| **Base de datos dañada** | Restaura la base de datos y la configuración correspondiente desde una copia de seguridad verificada |

### Comandos de diagnóstico

```bash
# Diagnóstico de Tailscale
tailscale status
tailscale netcheck
tailscale ping <hostname>
tailscale debug derp

# Diagnóstico de Headscale
headscale nodes list
headscale nodes list-routes
journalctl -u headscale -f  # Ver registros
```

______

## Buenas prácticas de seguridad

### Para ambas soluciones

1. **Activa la caducidad de las claves** - Exige volver a autenticarse periódicamente
2. **Aplica el principio de mínimo privilegio** - Concede solo el acceso imprescindible en las ACL
3. **Etiqueta los nodos de infraestructura** - Separa los dispositivos de los usuarios de los servidores
4. **Activa la MFA** - Exige autenticación multifactor al iniciar sesión
5. **Revisa los registros** - Consulta los registros de auditoría y diagnóstico disponibles en tu instalación
6. **Mantén los clientes actualizados** - Aplica los parches de seguridad cuanto antes

### Seguridad específica de Headscale

1. **Refuerza la seguridad del sistema operativo del servidor** - Sigue las guías de CIS y desactiva los servicios innecesarios
2. **Usa Let's Encrypt** - Automatiza la gestión de los certificados TLS
3. **Implementa fail2ban** - Bloquea los intentos de fuerza bruta
4. **Haz copias de seguridad periódicas** - Automatiza las copias de seguridad de la base de datos en una ubicación independiente
5. **Actualiza cuanto antes** - Sigue las nuevas versiones de Headscale para identificar los parches de seguridad
6. **Segmenta la red** - Aísla el servidor de Headscale en la VLAN de administración
7. **Activa el firewall** - Expón solo los puertos necesarios (443, 3478/udp)

______

## Conclusión

Elige **Tailscale** para una coordinación gestionada o **Headscale** para encargarte de coordinar y recuperar el servicio. Decide según las funciones que necesitas y los trayectos que usan tus dispositivos. Prueba una conexión representativa desde cada red antes del cambio.

______

## Referencias y recursos

1. [Sitio web oficial de Tailscale](https://tailscale.com/)
2. [Documentación de Tailscale](https://tailscale.com/kb/)
3. [Documentación oficial de Headscale](https://headscale.net/)
4. [Repositorio de Headscale en GitHub](https://github.com/juanfont/headscale)
5. [Sitio oficial de WireGuard](https://www.wireguard.com/)
6. [Blog de Tailscale - Cómo funciona Tailscale](https://tailscale.com/blog/how-tailscale-works/)
7. [Arquitectura de confianza cero del NIST](https://csrc.nist.gov/publications/detail/sp/800-207/final)
8. [Documento técnico de WireGuard](https://www.wireguard.com/papers/wireguard.pdf)
