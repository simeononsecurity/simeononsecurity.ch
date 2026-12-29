---
title: "构建高效且安全的 Docker 容器"
date: 2023-02-24
lastmod: 2026-12-29
toc: true
draft: false
description: "用 Docker 构建并测试 nginx 容器。发布本地端口，检查 HTTP 响应，然后清理测试资源。"
tags: ["Docker", "容器", "容器化", "DevOps", "部署", "可移植性", "效率", "安全", "最佳实践", "Dockerfile", "基础镜像", "环境变量", "卷挂载", "root 用户", "更新后的镜像", "软件开发", "容器镜像", "Docker Hub", "容器编排", "Kubernetes"]
cover: "/img/cover/A_3D_animated_image_of_a_secure_well-organized_container.webp"
coverAlt: "一幅 3D 动画图，展示带有 Docker 标志、布局整齐且安全的容器，周围摆放着与软件工程和 DevOps 相关的工具和设备。"
coverCaption: ""
---

**如何构建 Docker 容器**

Docker 是一款功能强大的工具，可用于创建易于移植和部署的应用程序。本指南介绍创建和构建 Docker 容器的基本步骤，也会说明一些最佳实践和建议，帮助你打造高效、安全且易于使用的 Docker 容器。

## 了解 Docker

开始构建 Docker 容器之前，先了解 Docker 是什么以及它如何工作。

Docker 镜像打包适用于兼容操作系统和处理器架构的代码与依赖。容器从镜像启动。Linux 容器共享 Linux 内核。运行前检查挂载和权限。

容器轻量且易于部署，因此常用于构建和部署应用程序。借助 Docker，你可以通过简单的命令行界面创建、管理和运行容器。

## 构建 Docker 镜像

创建 Docker 镜像的基本步骤如下：

1. **创建 Dockerfile**
2. **构建镜像**
3. **运行容器**

使用本地 Docker Engine 28 或更新版本，或者使用处于 Linux 容器模式的当前版 Docker Desktop。在 Windows 上，使用启用 Docker 集成的 WSL 终端。需要互联网连接、Bash 或 Zsh 以及 curl。

### 步骤 1：创建 Dockerfile

确认 Docker 显示客户端和服务器。创建空目录。如果目录已存在，另选名称。把网页保存为 `index.html`，把构建指令保存为 `Dockerfile`，两者放在同一目录。

```bash
docker version
mkdir sos-nginx-lab && cd sos-nginx-lab
```

```html
<!doctype html>
<html lang="zh">
<meta charset="utf-8">
<title>sos-nginx-lab</title>
<p>nginx 测试正在运行。</p>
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

下面逐项说明这个 Dockerfile：

- `FROM ubuntu:24.04`.
- `RUN` 更新软件包列表并安装 nginx Web 服务器。
- `COPY index.html /var/www/html/` 将 index.html 文件复制到容器的 Web 根目录。
- `EXPOSE 80`. 该指令记录容器的 80 端口，不会在宿主机上发布端口。参阅 [Dockerfile 参考文档](https://docs.docker.com/reference/dockerfile/#expose)。
- `CMD ["nginx", "-g", "daemon off;"]` 启动 nginx 服务器并让它在前台运行。

### 步骤 2：构建镜像

在存放这两个文件的目录中构建。句点代表当前目录，`-t` 为镜像命名，`--pull` 检查当前的基础镜像。

```bash
docker build --pull -t sos-nginx-lab:local .
```

### 步骤 3：运行、验证并清理

启动容器并发送 HTTP 请求。`--pull=never` 要求存在本地镜像。确认收到 HTTP 200 和保存的网页。在默认网络配置下，端口发布到 IPv4 环回地址。旧版本的注意事项见 [Docker 端口发布参考文档](https://docs.docker.com/engine/network/port-publishing/)。

```bash
docker run --pull=never -d --name sos-nginx-lab -p 127.0.0.1:8080:80 sos-nginx-lab:local
curl -fsS -i --retry 5 --retry-connrefused --retry-delay 1 http://127.0.0.1:8080/
```

如果 8080 已占用，请选择空闲的宿主机端口，并修改 URL。如果网页打不开，请查看 `docker logs sos-nginx-lab`。测试结束后停止并删除容器，再删除测试镜像。

```bash
docker stop sos-nginx-lab
docker rm sos-nginx-lab
docker image rm sos-nginx-lab:local
```

## 最佳实践

了解如何构建 Docker 容器后，下面介绍一些最佳实践，帮助你保持容器高效、安全且易于使用。

### 使用较小的基础镜像

要让 Docker 容器体积小、部署快，最好选择只包含应用程序所需依赖项的较小基础镜像。例如，与 Ubuntu 或 CentOS 等完整操作系统相比，可以使用 Alpine Linux 或 BusyBox 等较小的镜像。

### 减少镜像层数

在同一条 RUN 指令中刷新软件包索引并安装软件包，避免使用缓存中已经过时的索引。

```dockerfile
RUN apt-get update
RUN apt-get install -y apache2
```
而不是
```dockerfile
RUN apt-get update && apt-get install -y apache2 && rm -rf /var/lib/apt/lists/*
```

### 使用环境变量

使用环境变量保存应用端口等非机密设置。三个 Node.js 片段均假定应用有 Yarn Classic 锁定文件和启动脚本。

```bash
docker run -e PORT=3000 my-app
```
```Dockerfile
FROM node:22-bookworm

# 设置工作目录
WORKDIR /app

# 将 package.json 和 yarn.lock 复制到容器
COPY package.json yarn.lock ./

# 安装依赖项
RUN yarn install --frozen-lockfile

# 将应用程序代码复制到容器
COPY . .

# 声明应用程序端口
ENV PORT=3000
EXPOSE 3000

# 启动应用程序
CMD ["yarn", "start"]
```

### 使用卷挂载

卷挂载可以在宿主系统和 Docker 容器之间共享数据。这有助于管理数据，也能减小 Docker 容器的体积。例如，可以挂载一个卷，在宿主系统和容器之间共享数据库文件。

例如：
```bash
docker run -v /home/user/app/data:/app/data my-app
```

```Dockerfile
FROM node:22-bookworm

# 设置工作目录
WORKDIR /app

# 将 package.json 和 yarn.lock 文件复制到容器
COPY package.json yarn.lock ./

# 安装依赖项
RUN yarn install --frozen-lockfile

# 将应用程序的其余代码复制到容器
COPY . .

# 声明应用程序端口
ENV PORT=3000
EXPOSE 3000

# 启动应用程序
CMD ["yarn", "start"]

# 为应用程序数据挂载卷
VOLUME ["/app/data"]
```

### 避免以 root 身份运行

如果镜像缺少合适的非 root 用户，先创建用户，再用 USER 选定。nginx 测试使用软件包的默认设置。在测试之外，使用非 root 用户运行应用。

```Dockerfile
FROM node:22-bookworm

# 创建一个用于运行容器的新用户
RUN useradd --user-group --create-home --shell /bin/false app

# 将工作目录切换到 app 用户的主目录
WORKDIR /home/app

# 以 app 用户身份安装依赖项
COPY package.json yarn.lock ./
RUN chown -R app:app /home/app
USER app
RUN yarn install --frozen-lockfile --production

# 以 app 用户身份复制应用程序代码
COPY --chown=app:app . .

# 声明端口
ENV PORT=3000
EXPOSE 3000

# 以 app 用户身份启动应用程序
CMD ["yarn", "start"]
```

### 保持镜像更新

用受维护的基础镜像和当前软件包索引重新构建。测试新镜像后替换旧容器。更新基础镜像不会更新正在运行的容器。单独检查应用的依赖。

```dockerfile
FROM ubuntu:24.04
RUN apt-get update && apt-get install -y --no-install-recommends nginx \
    && rm -rf /var/lib/apt/lists/*
COPY index.html /var/www/html/
EXPOSE 80
CMD ["nginx", "-g", "daemon off;"]
```

## 继续学习
### Docker 文档
[Docker](https://www.docker.com/) 是一个开源平台，用于构建、交付和运行容器化应用程序。Docker 文档网站详细介绍了如何在各种操作系统和使用场景中安装、配置和使用 Docker。网站还提供 Docker API、Docker CLI 命令和故障排查方面的信息。

Docker 文档中的一些实用章节包括：

- [开始使用 Docker](https://docs.docker.com/get-started/)
- [Docker CLI 参考](https://docs.docker.com/engine/reference/commandline/cli/)
- [Docker API 参考](https://docs.docker.com/engine/api/v1.41/)
- [Docker Compose 参考](https://docs.docker.com/compose/compose-file/)
- [Dockerfile 参考](https://docs.docker.com/engine/reference/builder/)

Docker 文档是学习 Docker 用法以及排查问题的实用资源。

### Docker Hub

[Docker Hub](https://hub.docker.com/) 是一个基于云的仓库，可用于存储、共享和管理 Docker 镜像。它提供公共和私有仓库，以及自动构建和工作流。你可以在 Docker Hub 中存储自己的 Docker 镜像，也可以查找热门软件应用程序和工具的预构建镜像。

Docker Hub 的一些实用功能包括：

- [搜索 Docker 镜像](https://hub.docker.com/search?type=image)
- [在仓库中存储和管理镜像](https://hub.docker.com/repositories)
- Docker Hub 的自动构建功能已弃用，将于 2027 年 4 月 1 日停用。请参阅[迁移指南](https://docs.docker.com/docker-hub/repos/manage/builds/migrate/)，改用受支持的构建流程。

Docker Hub 是使用 Docker 的重要工具，在管理和共享镜像时可以节省大量时间和精力。

## 结论

Docker 是一款强大的工具，可以让应用程序更易移植、更高效，也更容易部署。遵循这些最佳实践和建议，你可以构建安全、易用且部署迅速的 Docker 容器。无论是构建新应用程序，还是将现有应用程序迁移到 Docker，这些步骤都能帮助你开始构建 Docker 容器。
