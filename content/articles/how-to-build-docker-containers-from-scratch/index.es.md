---
title: "Construyendo Contenedores Docker Eficientes y Seguros: Guía para principiantes"
date: 2023-02-24
lastmod: 2026-12-29
toc: true
draft: false
description: "Construye y prueba un contenedor nginx con Docker. Publica un puerto local, comprueba HTTP y limpia la prueba."
tags: ["docker", "contenedores", "contenedorización", "devops", "despliegue", "portabilidad", "eficacia", "seguridad", "buenas prácticas", "Dockerfile", "imágenes base", "variables de entorno", "montajes de volumen", "usuario raíz", "imágenes actualizadas", "desarrollo de software", "imágenes de contenedores", "Docker Hub", "orquestación de contenedores", "Kubernetes"]
cover: "/img/cover/A_3D_animated_image_of_a_secure_well-organized_container.webp"
coverAlt: "Imagen animada en 3D de un contenedor seguro y bien organizado con el logotipo de Docker, rodeado de diversas herramientas y equipos relacionados con la ingeniería de software y DevOps."
coverCaption: ""
---

**Cómo crear contenedores Docker**

Docker es una potente herramienta que se puede utilizar para crear aplicaciones portátiles y fácilmente desplegables. En esta guía, cubriremos los pasos básicos para crear y construir contenedores Docker. También repasaremos algunas de las mejores prácticas y consejos para asegurar que tus contenedores Docker sean eficientes, seguros y fáciles de usar.

## Entendiendo Docker

Antes de empezar a construir contenedores Docker, es importante entender qué es Docker y cómo funciona.

Las imágenes Docker empaquetan el código y las dependencias para un sistema operativo y una arquitectura compatibles. El contenedor se ejecuta a partir de una imagen. Los contenedores Linux comparten un núcleo Linux. Revisa los montajes y los privilegios antes de ejecutar la imagen.

Los contenedores son ligeros y fáciles de desplegar, lo que los convierte en una opción popular para crear y desplegar aplicaciones. Con Docker, puede crear, gestionar y ejecutar contenedores con una sencilla interfaz de línea de comandos.

## Creación de una imagen Docker

Estos son los pasos básicos para crear una imagen Docker:

1. **Crear un archivo Docker**.
2. **Construir la imagen**
3. **Ejecutar el contenedor**

Usa Docker Engine local 28 o posterior, o Docker Desktop actualizado en modo de contenedores Linux. En Windows, usa una terminal WSL con integración de Docker. Necesitas Internet, Bash o Zsh y curl.

### Paso 1: Crear un Dockerfile

Comprueba que Docker muestra un cliente y un servidor. Crea un directorio vacío o elige otro nombre si ya existe. Guarda la página como `index.html` y la receta como `Dockerfile` dentro del directorio.

```bash
docker version
mkdir sos-nginx-lab && cd sos-nginx-lab
```

```html
<!doctype html>
<html lang="es">
<meta charset="utf-8">
<title>sos-nginx-lab</title>
<p>La prueba de nginx funciona.</p>
</html>
```

```dockerfile
FROM ubuntu:24.04
RUN apt-get update && apt-get install -y --no-install-recommends nginx \
    && rm -rf /var/lib/apt/lists/*
COPY index.html /var/www/html/
EXPOSE 80
CMD ["nginx", "-g", "daemon off;"]
```

Vamos a desglosar este Dockerfile:

- `FROM ubuntu:24.04`.
- `RUN` actualiza la lista de paquetes e instala el servidor web nginx.
- `COPY index.html /var/www/html/` copia el archivo index.html a la raíz web del contenedor.
- `EXPOSE 80`. Esta instrucción documenta el puerto 80 del contenedor. No lo publica en el equipo anfitrión. Consulta la [referencia de Dockerfile](https://docs.docker.com/reference/dockerfile/#expose).
- `CMD ["nginx", "-g", "daemon off;"]` inicia el servidor nginx y lo ejecuta en primer plano.

### Paso 2: Construir la Imagen

Construye desde el directorio con los dos archivos. El punto indica el directorio actual, `-t` asigna un nombre a la imagen y `--pull` comprueba si hay una imagen base actualizada.

```bash
docker build --pull -t sos-nginx-lab:local .
```

### Paso 3: Ejecutar, verificar y limpiar

Inicia el contenedor y envía una solicitud HTTP. `--pull=never` requiere la imagen local. Espera HTTP 200 y la página guardada. Con la red predeterminada, el puerto se publica en la dirección de bucle local IPv4. Consulta la [referencia de Docker sobre publicación de puertos](https://docs.docker.com/engine/network/port-publishing/) para las versiones anteriores.

```bash
docker run --pull=never -d --name sos-nginx-lab -p 127.0.0.1:8080:80 sos-nginx-lab:local
curl -fsS -i --retry 5 --retry-connrefused --retry-delay 1 http://127.0.0.1:8080/
```

Si el puerto 8080 está ocupado, elige otro puerto del equipo anfitrión y cambia la URL. Si la página no carga, consulta `docker logs sos-nginx-lab`. Al terminar, detén y elimina el contenedor y elimina la imagen de prueba.

```bash
docker stop sos-nginx-lab
docker rm sos-nginx-lab
docker image rm sos-nginx-lab:local
```

## Mejores prácticas

Ahora que sabes cómo construir contenedores Docker, vamos a repasar algunas de las mejores prácticas para asegurar que tus contenedores Docker son eficientes, seguros y fáciles de usar.

### Usar imágenes base pequeñas

Para mantener tus contenedores Docker pequeños y rápidos de desplegar, es mejor usar imágenes base pequeñas que sólo contengan las dependencias que tu aplicación necesita. Por ejemplo, en lugar de utilizar un sistema operativo completo como Ubuntu o CentOS, puede utilizar una imagen más pequeña como Alpine Linux o BusyBox.

### Minimizar Capas

Actualiza el índice e instala el paquete en una sola instrucción RUN para evitar un índice obsoleto guardado en caché.

```dockerfile
RUN apt-get update
RUN apt-get install -y apache2
```
vs
```dockerfile
RUN apt-get update && apt-get install -y apache2 && rm -rf /var/lib/apt/lists/*
```

### Utilizar variables de entorno

Usa variables de entorno para valores que no sean secretos, como el puerto de la aplicación. Los tres fragmentos de Node.js requieren un archivo de bloqueo de Yarn Classic y un script de inicio.

```bash
docker run -e PORT=3000 my-app
```
```Dockerfile
FROM node:22-bookworm

# Establecer el directorio de trabajo
WORKDIR /app

# Copiar package.json y yarn.lock al contenedor
COPY package.json yarn.lock ./

# Instalar dependencias
RUN yarn install --frozen-lockfile

# Copiar el código de la aplicación al contenedor
COPY . .

# Exponer el puerto de la aplicación
ENV PORT=3000
EXPOSE 3000

# Iniciar la aplicación
CMD ["yarn", "start"]
```

### Usar montajes de volúmenes

Los montajes de volumen son una forma de compartir datos entre tu sistema anfitrión y tu contenedor Docker. Esto facilita la gestión de datos y reduce el tamaño de su contenedor Docker. Por ejemplo, puede utilizar un montaje de volumen para compartir un archivo de base de datos entre su sistema host y su contenedor.

Ej:
```bash
docker run -v /home/user/app/data:/app/data my-app
```

```Dockerfile
FROM node:22-bookworm

# Establecer el directorio de trabajo
WORKDIR /app

# Copiar package.json y yarn.lock al contenedor
COPY package.json yarn.lock ./

# Instalar dependencias
RUN yarn install --frozen-lockfile

# Copiar el resto del código de la aplicación al contenedor
COPY . .

# Exponer el puerto de la aplicación
ENV PORT=3000
EXPOSE 3000

# Iniciar la aplicación
CMD ["yarn", "start"]

# Montar un volumen para los datos de la aplicación
VOLUME ["/app/data"]
```

### Evitar ejecutar como root

Si la imagen no tiene una cuenta sin privilegios, créala primero y selecciónala con USER. La prueba de nginx usa la configuración del paquete. Fuera de la prueba, ejecuta las aplicaciones sin privilegios de root.

```Dockerfile
FROM node:22-bookworm

# Crear un usuario para ejecutar el contenedor
RUN useradd --user-group --create-home --shell /bin/false app

# Cambiar el directorio de trabajo al directorio personal del usuario de la aplicación
WORKDIR /home/app

# Instalar dependencias como usuario de la aplicación
COPY package.json yarn.lock ./
RUN chown -R app:app /home/app
USER app
RUN yarn install --frozen-lockfile --production

# Copiar el código como usuario de la aplicación
COPY --chown=app:app . .

# Exponer el puerto
ENV PORT=3000
EXPOSE 3000

# Iniciar la aplicación como usuario de la aplicación
CMD ["yarn", "start"]
```

### Mantener imágenes actualizadas

Vuelve a construir desde una base mantenida con índices de paquetes actualizados. Prueba la imagen nueva y reemplaza el contenedor anterior. Actualizar la base no modifica un contenedor activo. Revisa las dependencias de la aplicación por separado.

```dockerfile
FROM ubuntu:24.04
RUN apt-get update && apt-get install -y --no-install-recommends nginx \
    && rm -rf /var/lib/apt/lists/*
COPY index.html /var/www/html/
EXPOSE 80
CMD ["nginx", "-g", "daemon off;"]
```

## Amplíe sus estudios
### Documentación de Docker
[Docker](https://www.docker.com/) es una plataforma de código abierto para crear, enviar y ejecutar aplicaciones en contenedores. El sitio web de documentación de Docker proporciona información detallada sobre cómo instalar, configurar y utilizar Docker para una variedad de sistemas operativos y casos de uso. El sitio web también incluye información sobre las API de Docker, los comandos de la CLI de Docker y consejos para la resolución de problemas.

Algunas secciones útiles de la documentación de Docker incluyen:

- [Primeros pasos con Docker](https://docs.docker.com/get-started/)
- [Referencia de Docker CLI](https://docs.docker.com/engine/reference/commandline/cli/)
- [Referencia de la API de Docker](https://docs.docker.com/engine/api/v1.41/)
- [Referencia de Docker Compose](https://docs.docker.com/compose/compose-file/)
- [Referencia de Dockerfile](https://docs.docker.com/engine/reference/builder/)

La documentación de Docker es un gran recurso para aprender a utilizar Docker y para solucionar cualquier problema que pueda surgir.

### Docker Hub
[Docker Hub](https://hub.docker.com/) es un repositorio basado en la nube que permite almacenar, compartir y gestionar imágenes Docker. Docker Hub incluye repositorios públicos y privados, así como compilaciones y flujos de trabajo automatizados. Puede utilizar Docker Hub para almacenar sus propias imágenes Docker, así como para encontrar imágenes pre-construidas para aplicaciones de software y herramientas populares.

Algunas características útiles de Docker Hub incluyen:

- [Buscar imágenes de Docker](https://hub.docker.com/search?type=image)
- [Almacenar y gestionar imágenes de Docker en repositorios](https://hub.docker.com/repositories)
- La compilación automática de Docker Hub está obsoleta y se retirará el 1 de abril de 2027. Consulta la [guía de migración](https://docs.docker.com/docker-hub/repos/manage/builds/migrate/) para elegir un flujo de compilación compatible.

Docker Hub es una herramienta esencial para trabajar con Docker, y puede ahorrarte mucho tiempo y esfuerzo a la hora de gestionar y compartir imágenes Docker.

## Conclusión

Docker es una poderosa herramienta que puede ayudar a que sus aplicaciones sean más portátiles, eficientes y fáciles de implementar. Siguiendo estas mejores prácticas y consejos, puedes crear contenedores Docker que sean seguros, fáciles de usar y rápidos de desplegar. Tanto si estás creando una nueva aplicación como migrando una existente a Docker, estos pasos te ayudarán a empezar a crear contenedores Docker.

