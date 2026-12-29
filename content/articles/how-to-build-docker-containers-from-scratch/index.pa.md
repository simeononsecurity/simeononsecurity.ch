---
title: "ਕੁਸ਼ਲ ਅਤੇ ਸੁਰੱਖਿਅਤ Docker ਕੰਟੇਨਰ ਬਣਾਉਣਾ"
date: 2023-02-24
lastmod: 2026-12-29
toc: true
draft: false
description: "Docker ਨਾਲ nginx ਕੰਟੇਨਰ ਬਣਾਓ ਅਤੇ ਪਰਖੋ। ਸਥਾਨਕ ਪੋਰਟ ਖੋਲ੍ਹੋ, HTTP ਜਵਾਬ ਵੇਖੋ ਅਤੇ ਟੈਸਟ ਦੇ ਸਰੋਤ ਹਟਾਓ।"
tags: ["Docker", "ਕੰਟੇਨਰ", "ਕੰਟੇਨਰੀਕਰਨ", "DevOps", "ਡਿਪਲੌਇਮੈਂਟ", "ਪੋਰਟੇਬਿਲਟੀ", "ਕੁਸ਼ਲਤਾ", "ਸੁਰੱਖਿਆ", "ਵਧੀਆ ਤਰੀਕੇ", "Dockerfile", "ਬੇਸ ਇਮੇਜਾਂ", "ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲ", "ਵਾਲਿਊਮ ਮਾਊਂਟ", "ਰੂਟ ਵਰਤੋਂਕਾਰ", "ਅੱਪ-ਟੂ-ਡੇਟ ਇਮੇਜਾਂ", "ਸਾਫਟਵੇਅਰ ਵਿਕਾਸ", "ਕੰਟੇਨਰ ਇਮੇਜਾਂ", "Docker Hub", "ਕੰਟੇਨਰ ਆਰਕੈਸਟ੍ਰੇਸ਼ਨ", "Kubernetes"]
cover: "/img/cover/A_3D_animated_image_of_a_secure_well-organized_container.webp"
coverAlt: "Docker ਲੋਗੋ ਵਾਲੇ ਸੁਰੱਖਿਅਤ ਅਤੇ ਸੁਚੱਜੇ ਕੰਟੇਨਰ ਦੀ 3D ਐਨੀਮੇਟ ਕੀਤੀ ਤਸਵੀਰ, ਜਿਸ ਦੇ ਆਲੇ-ਦੁਆਲੇ ਸਾਫਟਵੇਅਰ ਇੰਜੀਨੀਅਰਿੰਗ ਅਤੇ DevOps ਨਾਲ ਸਬੰਧਤ ਕਈ ਔਜ਼ਾਰ ਅਤੇ ਸਾਜ਼ੋ-ਸਾਮਾਨ ਹਨ।"
coverCaption: ""
---

**Docker ਕੰਟੇਨਰ ਕਿਵੇਂ ਬਣਾਉਣੇ ਹਨ**

Docker ਇੱਕ ਤਾਕਤਵਰ ਔਜ਼ਾਰ ਹੈ ਜਿਸ ਨਾਲ ਪੋਰਟੇਬਲ ਅਤੇ ਆਸਾਨੀ ਨਾਲ ਡਿਪਲੌਇ ਹੋਣ ਵਾਲੀਆਂ ਐਪਲੀਕੇਸ਼ਨਾਂ ਬਣਾਈਆਂ ਜਾ ਸਕਦੀਆਂ ਹਨ। ਇਸ ਗਾਈਡ ਵਿੱਚ ਅਸੀਂ Docker ਕੰਟੇਨਰ ਬਣਾਉਣ ਦੇ ਬੁਨਿਆਦੀ ਕਦਮਾਂ ਬਾਰੇ ਦੱਸਾਂਗੇ। ਅਸੀਂ ਵਧੀਆ ਤਰੀਕਿਆਂ ਅਤੇ ਸੁਝਾਵਾਂ ਬਾਰੇ ਵੀ ਗੱਲ ਕਰਾਂਗੇ ਤਾਂ ਜੋ ਤੁਹਾਡੇ Docker ਕੰਟੇਨਰ ਕੁਸ਼ਲ, ਸੁਰੱਖਿਅਤ ਅਤੇ ਵਰਤਣ ਵਿੱਚ ਆਸਾਨ ਹੋਣ।

## Docker ਨੂੰ ਸਮਝਣਾ

Docker ਕੰਟੇਨਰ ਬਣਾਉਣ ਤੋਂ ਪਹਿਲਾਂ ਇਹ ਸਮਝਣਾ ਮਹੱਤਵਪੂਰਨ ਹੈ ਕਿ Docker ਕੀ ਹੈ ਅਤੇ ਇਹ ਕਿਵੇਂ ਕੰਮ ਕਰਦਾ ਹੈ।

Docker ਇਮੇਜ ਵਿੱਚ ਅਨੁਕੂਲ ਓਪਰੇਟਿੰਗ ਸਿਸਟਮ ਅਤੇ ਪ੍ਰੋਸੈਸਰ ਲਈ ਕੋਡ ਤੇ ਨਿਰਭਰਤਾਵਾਂ ਹੁੰਦੀਆਂ ਹਨ। ਕੰਟੇਨਰ ਇਮੇਜ ਤੋਂ ਚੱਲਦਾ ਹੈ। Linux ਕੰਟੇਨਰ ਇੱਕ Linux ਕਰਨਲ ਸਾਂਝਾ ਕਰਦੇ ਹਨ। ਚਲਾਉਣ ਤੋਂ ਪਹਿਲਾਂ ਮਾਊਂਟ ਅਤੇ ਅਧਿਕਾਰ ਜਾਂਚੋ।

ਕੰਟੇਨਰ ਹਲਕੇ ਹੁੰਦੇ ਹਨ ਅਤੇ ਆਸਾਨੀ ਨਾਲ ਡਿਪਲੌਇ ਕੀਤੇ ਜਾ ਸਕਦੇ ਹਨ, ਇਸ ਲਈ ਐਪਲੀਕੇਸ਼ਨਾਂ ਬਣਾਉਣ ਅਤੇ ਡਿਪਲੌਇ ਕਰਨ ਲਈ ਇਹ ਪ੍ਰਸਿੱਧ ਚੋਣ ਹਨ। Docker ਨਾਲ ਤੁਸੀਂ ਇੱਕ ਸਧਾਰਨ ਕਮਾਂਡ-ਲਾਈਨ ਇੰਟਰਫੇਸ ਰਾਹੀਂ ਕੰਟੇਨਰ ਬਣਾ, ਸੰਭਾਲ ਅਤੇ ਚਲਾ ਸਕਦੇ ਹੋ।

## Docker ਇਮੇਜ ਬਣਾਉਣਾ

Docker ਇਮੇਜ ਬਣਾਉਣ ਦੇ ਬੁਨਿਆਦੀ ਕਦਮ ਇਹ ਹਨ:

1. **Dockerfile ਬਣਾਓ**
2. **ਇਮੇਜ ਬਣਾਓ**
3. **ਕੰਟੇਨਰ ਚਲਾਓ**

ਸਥਾਨਕ Docker Engine 28 ਜਾਂ ਨਵਾਂ ਵਰਤੋ, ਜਾਂ Linux ਕੰਟੇਨਰ ਮੋਡ ਵਿੱਚ ਮੌਜੂਦਾ Docker Desktop ਵਰਤੋ। Windows ਉੱਤੇ Docker ਏਕੀਕਰਨ ਵਾਲਾ WSL ਟਰਮੀਨਲ ਵਰਤੋ। ਇੰਟਰਨੈੱਟ, Bash ਜਾਂ Zsh ਅਤੇ curl ਚਾਹੀਦੇ ਹਨ।

### ਕਦਮ 1: Dockerfile ਬਣਾਓ

ਵੇਖੋ ਕਿ Docker ਕਲਾਇੰਟ ਅਤੇ ਸਰਵਰ ਦੋਵੇਂ ਦਿਖਾਉਂਦਾ ਹੈ। ਖਾਲੀ ਡਾਇਰੈਕਟਰੀ ਬਣਾਓ ਜਾਂ ਨਾਂ ਪਹਿਲਾਂ ਮੌਜੂਦ ਹੋਵੇ ਤਾਂ ਹੋਰ ਨਾਂ ਚੁਣੋ। ਉਸ ਵਿੱਚ ਪੰਨੇ ਨੂੰ `index.html` ਅਤੇ ਬਣਾਉਣ ਦੀਆਂ ਹਦਾਇਤਾਂ ਨੂੰ `Dockerfile` ਨਾਂ ਨਾਲ ਸੰਭਾਲੋ।

```bash
docker version
mkdir sos-nginx-lab && cd sos-nginx-lab
```

```html
<!doctype html>
<html lang="pa">
<meta charset="utf-8">
<title>sos-nginx-lab</title>
<p>nginx ਟੈਸਟ ਚੱਲ ਰਿਹਾ ਹੈ।</p>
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

ਆਓ ਇਸ Dockerfile ਨੂੰ ਸਮਝੀਏ:

- `FROM ubuntu:24.04`.
- `RUN` ਪੈਕੇਜਾਂ ਦੀ ਸੂਚੀ ਅੱਪਡੇਟ ਕਰਦਾ ਹੈ ਅਤੇ nginx ਵੈੱਬ ਸਰਵਰ ਇੰਸਟਾਲ ਕਰਦਾ ਹੈ।
- `COPY index.html /var/www/html/` index.html ਫਾਈਲ ਨੂੰ ਕੰਟੇਨਰ ਦੀ ਵੈੱਬ ਰੂਟ ਡਾਇਰੈਕਟਰੀ ਵਿੱਚ ਕਾਪੀ ਕਰਦਾ ਹੈ।
- `EXPOSE 80`. ਇਹ ਹਦਾਇਤ ਕੰਟੇਨਰ ਦਾ ਪੋਰਟ 80 ਦਰਜ ਕਰਦੀ ਹੈ। ਹੋਸਟ ਉੱਤੇ ਪੋਰਟ ਨਹੀਂ ਖੋਲ੍ਹਦੀ। [Dockerfile ਹਵਾਲਾ](https://docs.docker.com/reference/dockerfile/#expose) ਵੇਖੋ।
- `CMD ["nginx", "-g", "daemon off;"]` nginx ਸਰਵਰ ਸ਼ੁਰੂ ਕਰਦਾ ਹੈ ਅਤੇ ਉਸ ਨੂੰ ਫੋਰਗ੍ਰਾਊਂਡ ਵਿੱਚ ਚਲਾਉਂਦਾ ਹੈ।

### ਕਦਮ 2: ਇਮੇਜ ਬਣਾਓ

ਦੋਵੇਂ ਫਾਈਲਾਂ ਵਾਲੀ ਡਾਇਰੈਕਟਰੀ ਤੋਂ ਇਮੇਜ ਬਣਾਓ। ਬਿੰਦੀ ਮੌਜੂਦਾ ਡਾਇਰੈਕਟਰੀ ਚੁਣਦੀ ਹੈ, `-t` ਇਮੇਜ ਨੂੰ ਨਾਂ ਦਿੰਦਾ ਹੈ ਅਤੇ `--pull` ਮੌਜੂਦਾ ਬੇਸ ਇਮੇਜ ਦੀ ਜਾਂਚ ਕਰਦਾ ਹੈ।

```bash
docker build --pull -t sos-nginx-lab:local .
```

### ਕਦਮ 3: ਚਲਾਓ, ਪਰਖੋ ਅਤੇ ਹਟਾਓ

ਕੰਟੇਨਰ ਚਲਾਓ ਅਤੇ HTTP ਬੇਨਤੀ ਭੇਜੋ। `--pull=never` ਲਈ ਸਥਾਨਕ ਇਮੇਜ ਚਾਹੀਦਾ ਹੈ। HTTP 200 ਅਤੇ ਸੰਭਾਲਿਆ ਪੰਨਾ ਮਿਲਣਾ ਚਾਹੀਦਾ ਹੈ। ਮੂਲ ਨੈੱਟਵਰਕ ਵਿੱਚ ਪੋਰਟ IPv4 ਲੂਪਬੈਕ ਉੱਤੇ ਖੁੱਲ੍ਹਦਾ ਹੈ। ਪੁਰਾਣੇ ਵਰਜਨਾਂ ਲਈ [ਪੋਰਟ ਖੋਲ੍ਹਣ ਬਾਰੇ Docker ਹਵਾਲਾ](https://docs.docker.com/engine/network/port-publishing/) ਵੇਖੋ।

```bash
docker run --pull=never -d --name sos-nginx-lab -p 127.0.0.1:8080:80 sos-nginx-lab:local
curl -fsS -i --retry 5 --retry-connrefused --retry-delay 1 http://127.0.0.1:8080/
```

ਪੋਰਟ 8080 ਰੁੱਝਾ ਹੋਵੇ ਤਾਂ ਕੋਈ ਖਾਲੀ ਹੋਸਟ ਪੋਰਟ ਚੁਣੋ ਅਤੇ URL ਬਦਲੋ। ਪੰਨਾ ਨਾ ਖੁੱਲ੍ਹੇ ਤਾਂ `docker logs sos-nginx-lab` ਵੇਖੋ। ਪਰਖ ਮਗਰੋਂ ਕੰਟੇਨਰ ਰੋਕੋ ਅਤੇ ਕੰਟੇਨਰ ਤੇ ਟੈਸਟ ਇਮੇਜ ਹਟਾਓ।

```bash
docker stop sos-nginx-lab
docker rm sos-nginx-lab
docker image rm sos-nginx-lab:local
```

## ਵਧੀਆ ਤਰੀਕੇ

ਹੁਣ ਜਦੋਂ ਤੁਸੀਂ Docker ਕੰਟੇਨਰ ਬਣਾਉਣਾ ਜਾਣਦੇ ਹੋ, ਆਓ ਕੁਝ ਵਧੀਆ ਤਰੀਕੇ ਵੇਖੀਏ ਜੋ ਉਨ੍ਹਾਂ ਨੂੰ ਕੁਸ਼ਲ, ਸੁਰੱਖਿਅਤ ਅਤੇ ਵਰਤਣ ਵਿੱਚ ਆਸਾਨ ਬਣਾਉਂਦੇ ਹਨ।

### ਛੋਟੀਆਂ ਬੇਸ ਇਮੇਜਾਂ ਵਰਤੋ

Docker ਕੰਟੇਨਰ ਛੋਟੇ ਰੱਖਣ ਅਤੇ ਤੇਜ਼ੀ ਨਾਲ ਡਿਪਲੌਇ ਕਰਨ ਲਈ ਅਜਿਹੀਆਂ ਛੋਟੀਆਂ ਬੇਸ ਇਮੇਜਾਂ ਵਰਤਣਾ ਚੰਗਾ ਹੈ ਜਿਨ੍ਹਾਂ ਵਿੱਚ ਸਿਰਫ਼ ਐਪਲੀਕੇਸ਼ਨ ਦੀਆਂ ਲੋੜੀਂਦੀਆਂ ਨਿਰਭਰਤਾਵਾਂ ਹੋਣ। Ubuntu ਜਾਂ CentOS ਵਰਗੇ ਪੂਰੇ ਓਪਰੇਟਿੰਗ ਸਿਸਟਮ ਦੀ ਥਾਂ Alpine Linux ਜਾਂ BusyBox ਵਰਗੀ ਛੋਟੀ ਇਮੇਜ ਵਰਤੀ ਜਾ ਸਕਦੀ ਹੈ।

### ਲੇਅਰਾਂ ਘੱਟ ਰੱਖੋ

ਕੈਸ਼ ਵਿੱਚੋਂ ਪੁਰਾਣੀ ਸੂਚੀ ਵਰਤਣ ਤੋਂ ਬਚਣ ਲਈ ਪੈਕੇਜ ਸੂਚੀ ਅੱਪਡੇਟ ਕਰਨਾ ਅਤੇ ਪੈਕੇਜ ਲਗਾਉਣਾ ਇੱਕੋ RUN ਹਦਾਇਤ ਵਿੱਚ ਰੱਖੋ।

```dockerfile
RUN apt-get update
RUN apt-get install -y apache2
```
ਦੀ ਥਾਂ
```dockerfile
RUN apt-get update && apt-get install -y apache2 && rm -rf /var/lib/apt/lists/*
```

### ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲ ਵਰਤੋ

ਐਪ ਦੇ ਪੋਰਟ ਵਰਗੀਆਂ ਗੈਰ-ਗੁਪਤ ਸੈਟਿੰਗਾਂ ਲਈ ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲ ਵਰਤੋ। Node.js ਦੀਆਂ ਤਿੰਨ ਮਿਸਾਲਾਂ ਵਿੱਚ Yarn Classic ਲਾਕਫਾਈਲ ਅਤੇ ਚਾਲੂ ਕਰਨ ਵਾਲੀ ਸਕ੍ਰਿਪਟ ਚਾਹੀਦੀ ਹੈ।

```bash
docker run -e PORT=3000 my-app
```
```Dockerfile
FROM node:22-bookworm

# ਕੰਮ ਕਰਨ ਵਾਲੀ ਡਾਇਰੈਕਟਰੀ ਸੈੱਟ ਕਰੋ
WORKDIR /app

# package.json ਅਤੇ yarn.lock ਨੂੰ ਕੰਟੇਨਰ ਵਿੱਚ ਕਾਪੀ ਕਰੋ
COPY package.json yarn.lock ./

# ਨਿਰਭਰਤਾਵਾਂ ਇੰਸਟਾਲ ਕਰੋ
RUN yarn install --frozen-lockfile

# ਐਪਲੀਕੇਸ਼ਨ ਕੋਡ ਕੰਟੇਨਰ ਵਿੱਚ ਕਾਪੀ ਕਰੋ
COPY . .

# ਐਪਲੀਕੇਸ਼ਨ ਪੋਰਟ ਖੋਲ੍ਹੋ
ENV PORT=3000
EXPOSE 3000

# ਐਪਲੀਕੇਸ਼ਨ ਸ਼ੁਰੂ ਕਰੋ
CMD ["yarn", "start"]
```

### ਵਾਲਿਊਮ ਮਾਊਂਟ ਵਰਤੋ

ਵਾਲਿਊਮ ਮਾਊਂਟ ਹੋਸਟ ਸਿਸਟਮ ਅਤੇ Docker ਕੰਟੇਨਰ ਵਿਚਕਾਰ ਡਾਟਾ ਸਾਂਝਾ ਕਰਨ ਦਾ ਤਰੀਕਾ ਹਨ। ਇਸ ਨਾਲ ਡਾਟਾ ਸੰਭਾਲਣਾ ਆਸਾਨ ਹੁੰਦਾ ਹੈ ਅਤੇ Docker ਕੰਟੇਨਰ ਦਾ ਆਕਾਰ ਘਟਦਾ ਹੈ। ਉਦਾਹਰਨ ਵਜੋਂ, ਹੋਸਟ ਸਿਸਟਮ ਅਤੇ ਕੰਟੇਨਰ ਵਿਚਕਾਰ ਡਾਟਾਬੇਸ ਫਾਈਲ ਸਾਂਝੀ ਕਰਨ ਲਈ ਵਾਲਿਊਮ ਮਾਊਂਟ ਵਰਤਿਆ ਜਾ ਸਕਦਾ ਹੈ।

ਉਦਾਹਰਨ:
```bash
docker run -v /home/user/app/data:/app/data my-app
```

```Dockerfile
FROM node:22-bookworm

# ਕੰਮ ਕਰਨ ਵਾਲੀ ਡਾਇਰੈਕਟਰੀ ਸੈੱਟ ਕਰੋ
WORKDIR /app

# package.json ਅਤੇ yarn.lock ਫਾਈਲਾਂ ਕੰਟੇਨਰ ਵਿੱਚ ਕਾਪੀ ਕਰੋ
COPY package.json yarn.lock ./

# ਨਿਰਭਰਤਾਵਾਂ ਇੰਸਟਾਲ ਕਰੋ
RUN yarn install --frozen-lockfile

# ਐਪਲੀਕੇਸ਼ਨ ਦਾ ਬਾਕੀ ਕੋਡ ਕੰਟੇਨਰ ਵਿੱਚ ਕਾਪੀ ਕਰੋ
COPY . .

# ਐਪਲੀਕੇਸ਼ਨ ਪੋਰਟ ਖੋਲ੍ਹੋ
ENV PORT=3000
EXPOSE 3000

# ਐਪਲੀਕੇਸ਼ਨ ਸ਼ੁਰੂ ਕਰੋ
CMD ["yarn", "start"]

# ਐਪਲੀਕੇਸ਼ਨ ਡਾਟਾ ਲਈ ਵਾਲਿਊਮ ਮਾਊਂਟ ਕਰੋ
VOLUME ["/app/data"]
```

### ਰੂਟ ਵਜੋਂ ਚਲਾਉਣ ਤੋਂ ਬਚੋ

ਜੇ ਇਮੇਜ ਵਿੱਚ ਢੁਕਵਾਂ ਗੈਰ-ਰੂਟ ਖਾਤਾ ਨਹੀਂ ਹੈ ਤਾਂ ਪਹਿਲਾਂ ਬਣਾਓ ਅਤੇ USER ਨਾਲ ਚੁਣੋ। nginx ਟੈਸਟ ਪੈਕੇਜ ਦੀਆਂ ਮੂਲ ਸੈਟਿੰਗਾਂ ਵਰਤਦਾ ਹੈ। ਟੈਸਟ ਤੋਂ ਬਾਹਰ ਐਪ ਗੈਰ-ਰੂਟ ਵਜੋਂ ਚਲਾਓ।

```Dockerfile
FROM node:22-bookworm

# ਕੰਟੇਨਰ ਚਲਾਉਣ ਲਈ ਨਵਾਂ ਵਰਤੋਂਕਾਰ ਬਣਾਓ
RUN useradd --user-group --create-home --shell /bin/false app

# ਕੰਮ ਵਾਲੀ ਡਾਇਰੈਕਟਰੀ ਨੂੰ app ਵਰਤੋਂਕਾਰ ਦੇ ਘਰੇਲੂ ਡਾਇਰੈਕਟਰੀ ਵਿੱਚ ਬਦਲੋ
WORKDIR /home/app

# app ਵਰਤੋਂਕਾਰ ਵਜੋਂ ਨਿਰਭਰਤਾਵਾਂ ਇੰਸਟਾਲ ਕਰੋ
COPY package.json yarn.lock ./
RUN chown -R app:app /home/app
USER app
RUN yarn install --frozen-lockfile --production

# app ਵਰਤੋਂਕਾਰ ਵਜੋਂ ਐਪਲੀਕੇਸ਼ਨ ਕੋਡ ਕਾਪੀ ਕਰੋ
COPY --chown=app:app . .

# ਪੋਰਟ ਖੋਲ੍ਹੋ
ENV PORT=3000
EXPOSE 3000

# app ਵਰਤੋਂਕਾਰ ਵਜੋਂ ਐਪਲੀਕੇਸ਼ਨ ਸ਼ੁਰੂ ਕਰੋ
CMD ["yarn", "start"]
```

### ਇਮੇਜਾਂ ਨੂੰ ਅੱਪ-ਟੂ-ਡੇਟ ਰੱਖੋ

ਸਮਰਥਿਤ ਬੇਸ ਅਤੇ ਮੌਜੂਦਾ ਪੈਕੇਜ ਸੂਚੀ ਨਾਲ ਮੁੜ ਬਣਾਓ। ਨਵੀਂ ਇਮੇਜ ਪਰਖੋ ਅਤੇ ਪੁਰਾਣਾ ਕੰਟੇਨਰ ਬਦਲੋ। ਬੇਸ ਅੱਪਡੇਟ ਕਰਨ ਨਾਲ ਚੱਲਦਾ ਕੰਟੇਨਰ ਨਹੀਂ ਬਦਲਦਾ। ਐਪ ਦੀਆਂ ਨਿਰਭਰਤਾਵਾਂ ਵੱਖਰੇ ਤੌਰ ਉੱਤੇ ਜਾਂਚੋ।

```dockerfile
FROM ubuntu:24.04
RUN apt-get update && apt-get install -y --no-install-recommends nginx \
    && rm -rf /var/lib/apt/lists/*
COPY index.html /var/www/html/
EXPOSE 80
CMD ["nginx", "-g", "daemon off;"]
```

## ਹੋਰ ਪੜ੍ਹੋ
### Docker ਦਸਤਾਵੇਜ਼
[Docker](https://www.docker.com/) ਕੰਟੇਨਰਾਂ ਵਿੱਚ ਐਪਲੀਕੇਸ਼ਨ ਬਣਾਉਣ, ਭੇਜਣ ਅਤੇ ਚਲਾਉਣ ਲਈ ਓਪਨ-ਸੋਰਸ ਪਲੇਟਫਾਰਮ ਹੈ। Docker ਦਸਤਾਵੇਜ਼ੀ ਵੈੱਬਸਾਈਟ ਵਿੱਚ ਵੱਖ-ਵੱਖ ਓਪਰੇਟਿੰਗ ਸਿਸਟਮਾਂ ਅਤੇ ਵਰਤੋਂ ਦੇ ਮਾਮਲਿਆਂ ਲਈ Docker ਇੰਸਟਾਲ ਕਰਨ, ਸੰਰਚਿਤ ਕਰਨ ਅਤੇ ਵਰਤਣ ਬਾਰੇ ਵਿਸਤ੍ਰਿਤ ਜਾਣਕਾਰੀ ਹੈ। ਇਸ ਵਿੱਚ Docker APIs, Docker CLI ਕਮਾਂਡਾਂ ਅਤੇ ਸਮੱਸਿਆਵਾਂ ਹੱਲ ਕਰਨ ਦੇ ਸੁਝਾਅ ਵੀ ਹਨ।

Docker ਦਸਤਾਵੇਜ਼ਾਂ ਦੇ ਕੁਝ ਲਾਭਦਾਇਕ ਭਾਗ:

- [Docker ਨਾਲ ਸ਼ੁਰੂ ਕਰੋ](https://docs.docker.com/get-started/)
- [Docker CLI ਹਵਾਲਾ](https://docs.docker.com/engine/reference/commandline/cli/)
- [Docker API ਹਵਾਲਾ](https://docs.docker.com/engine/api/v1.41/)
- [Docker Compose ਹਵਾਲਾ](https://docs.docker.com/compose/compose-file/)
- [Dockerfile ਹਵਾਲਾ](https://docs.docker.com/engine/reference/builder/)

Docker ਦਸਤਾਵੇਜ਼ Docker ਵਰਤਣਾ ਸਿੱਖਣ ਅਤੇ ਆਉਣ ਵਾਲੀਆਂ ਸਮੱਸਿਆਵਾਂ ਦਾ ਹੱਲ ਲੱਭਣ ਲਈ ਵਧੀਆ ਸਰੋਤ ਹਨ।

### Docker Hub

[Docker Hub](https://hub.docker.com/) ਇੱਕ ਕਲਾਊਡ-ਅਧਾਰਿਤ ਰਿਪੋਜ਼ਟਰੀ ਹੈ ਜੋ ਤੁਹਾਨੂੰ Docker ਇਮੇਜਾਂ ਸੰਭਾਲਣ, ਸਾਂਝੀਆਂ ਕਰਨ ਅਤੇ ਪ੍ਰਬੰਧਿਤ ਕਰਨ ਦਿੰਦੀ ਹੈ। Docker Hub ਵਿੱਚ ਜਨਤਕ ਅਤੇ ਨਿੱਜੀ ਰਿਪੋਜ਼ਟਰੀਆਂ ਦੇ ਨਾਲ ਆਟੋਮੈਟਿਕ ਬਿਲਡ ਅਤੇ ਵਰਕਫਲੋ ਵੀ ਹਨ। ਤੁਸੀਂ ਆਪਣੀਆਂ Docker ਇਮੇਜਾਂ ਸੰਭਾਲਣ ਦੇ ਨਾਲ ਪ੍ਰਸਿੱਧ ਸਾਫਟਵੇਅਰ ਐਪਲੀਕੇਸ਼ਨਾਂ ਅਤੇ ਔਜ਼ਾਰਾਂ ਲਈ ਪਹਿਲਾਂ ਤੋਂ ਬਣੀਆਂ ਇਮੇਜਾਂ ਵੀ ਲੱਭ ਸਕਦੇ ਹੋ।

Docker Hub ਦੀਆਂ ਕੁਝ ਲਾਭਦਾਇਕ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ:

- [Docker ਇਮੇਜਾਂ ਲੱਭੋ](https://hub.docker.com/search?type=image)
- [ਰਿਪੋਜ਼ਟਰੀਆਂ ਵਿੱਚ ਇਮੇਜਾਂ ਸੰਭਾਲੋ ਅਤੇ ਪ੍ਰਬੰਧਿਤ ਕਰੋ](https://hub.docker.com/repositories)
- Docker Hub ਵਿੱਚ ਆਪਣੇ ਆਪ ਇਮੇਜ ਬਣਾਉਣ ਦੀ ਸਹੂਲਤ ਹੁਣ ਸਿਫ਼ਾਰਸ਼ਯੋਗ ਨਹੀਂ ਹੈ ਅਤੇ 1 ਅਪ੍ਰੈਲ 2027 ਨੂੰ ਬੰਦ ਹੋਵੇਗੀ। ਸਮਰਥਿਤ ਬਿਲਡ ਤਰੀਕੇ ਲਈ [ਬਦਲਾਅ ਦੀ ਗਾਈਡ](https://docs.docker.com/docker-hub/repos/manage/builds/migrate/) ਵੇਖੋ।

Docker ਨਾਲ ਕੰਮ ਕਰਨ ਲਈ Docker Hub ਇੱਕ ਜ਼ਰੂਰੀ ਔਜ਼ਾਰ ਹੈ ਅਤੇ ਇਮੇਜਾਂ ਸੰਭਾਲਣ ਅਤੇ ਸਾਂਝੀਆਂ ਕਰਨ ਵਿੱਚ ਤੁਹਾਡਾ ਬਹੁਤ ਸਮਾਂ ਅਤੇ ਮਿਹਨਤ ਬਚਾ ਸਕਦਾ ਹੈ।

## ਨਤੀਜਾ

Docker ਇੱਕ ਤਾਕਤਵਰ ਔਜ਼ਾਰ ਹੈ ਜੋ ਐਪਲੀਕੇਸ਼ਨਾਂ ਨੂੰ ਹੋਰ ਪੋਰਟੇਬਲ, ਕੁਸ਼ਲ ਅਤੇ ਆਸਾਨੀ ਨਾਲ ਡਿਪਲੌਇ ਹੋਣ ਯੋਗ ਬਣਾਉਂਦਾ ਹੈ। ਇਨ੍ਹਾਂ ਵਧੀਆ ਤਰੀਕਿਆਂ ਅਤੇ ਸੁਝਾਵਾਂ ਦੀ ਪਾਲਣਾ ਕਰਕੇ ਤੁਸੀਂ ਸੁਰੱਖਿਅਤ, ਵਰਤਣ ਵਿੱਚ ਆਸਾਨ ਅਤੇ ਤੇਜ਼ੀ ਨਾਲ ਡਿਪਲੌਇ ਹੋਣ ਵਾਲੇ Docker ਕੰਟੇਨਰ ਬਣਾ ਸਕਦੇ ਹੋ। ਤੁਸੀਂ ਨਵੀਂ ਐਪਲੀਕੇਸ਼ਨ ਬਣਾ ਰਹੇ ਹੋਵੋ ਜਾਂ ਮੌਜੂਦਾ ਐਪਲੀਕੇਸ਼ਨ ਨੂੰ Docker ਵੱਲ ਲਿਜਾ ਰਹੇ ਹੋਵੋ, ਇਹ ਕਦਮ Docker ਕੰਟੇਨਰ ਬਣਾਉਣ ਦੀ ਸ਼ੁਰੂਆਤ ਵਿੱਚ ਮਦਦ ਕਰਨਗੇ।
