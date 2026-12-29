---
title: "Criando contêineres Docker eficientes e seguros"
date: 2023-02-24
lastmod: 2026-12-29
toc: true
draft: false
description: "Crie e teste um contêiner nginx com Docker. Publique uma porta local, verifique a resposta HTTP e limpe o ambiente de teste."
tags: ["Docker", "contêineres", "conteinerização", "DevOps", "implantação", "portabilidade", "eficiência", "segurança", "boas práticas", "Dockerfile", "imagens-base", "variáveis de ambiente", "montagens de volume", "usuário root", "imagens atualizadas", "desenvolvimento de software", "imagens de contêiner", "Docker Hub", "orquestração de contêineres", "Kubernetes"]
cover: "/img/cover/A_3D_animated_image_of_a_secure_well-organized_container.webp"
coverAlt: "Imagem animada em 3D de um contêiner seguro e bem organizado com o logotipo do Docker, cercado por várias ferramentas e equipamentos relacionados à engenharia de software e ao DevOps."
coverCaption: ""
---

**Como criar contêineres Docker**

Docker é uma ferramenta poderosa que permite criar aplicações portáveis e fáceis de implantar. Neste guia, vamos abordar as etapas básicas para criar e compilar contêineres Docker. Também veremos boas práticas e dicas para manter seus contêineres Docker eficientes, seguros e fáceis de usar.

## Entendendo o Docker

Antes de começar a criar contêineres Docker, é importante entender o que é o Docker e como ele funciona.

Imagens Docker agrupam código e dependências para um sistema operacional e uma arquitetura compatíveis. O contêiner parte de uma imagem. Contêineres Linux compartilham um núcleo Linux. Revise as montagens e os privilégios antes de executar a imagem.

Os contêineres são leves e fáceis de implantar, por isso são uma opção popular para criar e implantar aplicações. Com o Docker, você pode criar, gerenciar e executar contêineres por meio de uma interface de linha de comando simples.

## Criando uma imagem Docker

Estas são as etapas básicas para criar uma imagem Docker:

1. **Criar um Dockerfile**
2. **Compilar a imagem**
3. **Executar o contêiner**

Use o Docker Engine local a partir da versão 28 ou o Docker Desktop atualizado no modo de contêineres Linux. No Windows, use um terminal WSL com integração Docker. Você precisa de internet, Bash ou Zsh e curl.

### Etapa 1: Criar um Dockerfile

Verifique se o Docker mostra um cliente e um servidor. Crie um diretório vazio ou escolha outro nome se ele já existir. Salve a página como `index.html` e a receita como `Dockerfile` nesse diretório.

```bash
docker version
mkdir sos-nginx-lab && cd sos-nginx-lab
```

```html
<!doctype html>
<html lang="pt">
<meta charset="utf-8">
<title>sos-nginx-lab</title>
<p>O teste do nginx está funcionando.</p>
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

Vamos explicar este Dockerfile:

- `FROM ubuntu:24.04`.
- `RUN` atualiza a lista de pacotes e instala o servidor web nginx.
- `COPY index.html /var/www/html/` copia o arquivo index.html para a raiz web do contêiner.
- `EXPOSE 80`. Essa instrução documenta a porta 80 do contêiner. Ela não publica a porta no sistema hospedeiro. Consulte a [referência do Dockerfile](https://docs.docker.com/reference/dockerfile/#expose).
- `CMD ["nginx", "-g", "daemon off;"]` inicia o servidor nginx e o mantém em primeiro plano.

### Etapa 2: Compilar a imagem

Compile no diretório que contém os dois arquivos. O ponto indica o diretório atual, `-t` nomeia a imagem e `--pull` verifica a versão atual da imagem-base.

```bash
docker build --pull -t sos-nginx-lab:local .
```

### Etapa 3: Executar, verificar e limpar

Inicie o contêiner e faça uma requisição HTTP. A opção `--pull=never` exige a imagem local. Espere HTTP 200 e a página salva. Com a rede padrão, a porta é publicada no endereço de loopback IPv4. Consulte a [referência do Docker sobre publicação de portas](https://docs.docker.com/engine/network/port-publishing/) para versões mais antigas.

```bash
docker run --pull=never -d --name sos-nginx-lab -p 127.0.0.1:8080:80 sos-nginx-lab:local
curl -fsS -i --retry 5 --retry-connrefused --retry-delay 1 http://127.0.0.1:8080/
```

Se a porta 8080 estiver ocupada, escolha outra porta livre no sistema hospedeiro e ajuste a URL. Se a página não carregar, consulte `docker logs sos-nginx-lab`. Ao terminar, pare e remova o contêiner e remova a imagem de teste.

```bash
docker stop sos-nginx-lab
docker rm sos-nginx-lab
docker image rm sos-nginx-lab:local
```

## Boas práticas

Agora que você sabe como criar contêineres Docker, vamos ver algumas boas práticas para mantê-los eficientes, seguros e fáceis de usar.

### Use imagens-base pequenas

Para manter seus contêineres Docker pequenos e rápidos de implantar, prefira imagens-base pequenas que contenham somente as dependências necessárias para a aplicação. Por exemplo, em vez de usar um sistema operacional completo, como Ubuntu ou CentOS, você pode usar uma imagem menor, como Alpine Linux ou BusyBox.

### Minimize as camadas

Atualize o índice e instale o pacote em uma só instrução RUN para evitar reutilizar um índice desatualizado do cache.

```dockerfile
RUN apt-get update
RUN apt-get install -y apache2
```
em vez de
```dockerfile
RUN apt-get update && apt-get install -y apache2 && rm -rf /var/lib/apt/lists/*
```

### Use variáveis de ambiente

Use variáveis de ambiente para configurações sem segredos, como a porta lida pelo aplicativo. Os três exemplos Node.js pressupõem um arquivo de bloqueio do Yarn Classic e um script de inicialização.

```bash
docker run -e PORT=3000 my-app
```
```Dockerfile
FROM node:22-bookworm

# Define o diretório de trabalho
WORKDIR /app

# Copia package.json e yarn.lock para o contêiner
COPY package.json yarn.lock ./

# Instala as dependências
RUN yarn install --frozen-lockfile

# Copia o código da aplicação para o contêiner
COPY . .

# Expõe a porta da aplicação
ENV PORT=3000
EXPOSE 3000

# Inicia a aplicação
CMD ["yarn", "start"]
```

### Use montagens de volume

As montagens de volume permitem compartilhar dados entre o sistema hospedeiro e o contêiner Docker. Isso facilita o gerenciamento dos dados e reduz o tamanho do contêiner Docker. Por exemplo, você pode montar um volume para compartilhar um arquivo de banco de dados entre o sistema hospedeiro e o contêiner.

Exemplo:
```bash
docker run -v /home/user/app/data:/app/data my-app
```

```Dockerfile
FROM node:22-bookworm

# Define o diretório de trabalho
WORKDIR /app

# Copia os arquivos package.json e yarn.lock para o contêiner
COPY package.json yarn.lock ./

# Instala as dependências
RUN yarn install --frozen-lockfile

# Copia o restante do código da aplicação para o contêiner
COPY . .

# Expõe a porta da aplicação
ENV PORT=3000
EXPOSE 3000

# Inicia a aplicação
CMD ["yarn", "start"]

# Monta um volume para os dados da aplicação
VOLUME ["/app/data"]
```

### Evite executar como root

Se a imagem não tiver uma conta sem privilégios, crie uma e selecione-a com USER. O teste nginx usa as configurações do pacote. Fora do teste, execute o aplicativo sem privilégios de root.

```Dockerfile
FROM node:22-bookworm

# Cria um novo usuário para executar o contêiner
RUN useradd --user-group --create-home --shell /bin/false app

# Muda o diretório de trabalho para o diretório pessoal do usuário app
WORKDIR /home/app

# Instala as dependências como usuário app
COPY package.json yarn.lock ./
RUN chown -R app:app /home/app
USER app
RUN yarn install --frozen-lockfile --production

# Copia o código da aplicação como usuário app
COPY --chown=app:app . .

# Expõe a porta
ENV PORT=3000
EXPOSE 3000

# Inicia a aplicação como usuário app
CMD ["yarn", "start"]
```

### Mantenha as imagens atualizadas

Recompile com uma base mantida e índices de pacotes atualizados. Teste a nova imagem e substitua o contêiner anterior. Atualizar a base não atualiza um contêiner em execução. Verifique as dependências do aplicativo separadamente.

```dockerfile
FROM ubuntu:24.04
RUN apt-get update && apt-get install -y --no-install-recommends nginx \
    && rm -rf /var/lib/apt/lists/*
COPY index.html /var/www/html/
EXPOSE 80
CMD ["nginx", "-g", "daemon off;"]
```

## Continue estudando
### Documentação do Docker
[Docker](https://www.docker.com/) é uma plataforma de código aberto para criar, distribuir e executar aplicações em contêineres. O site de documentação do Docker fornece informações detalhadas sobre como instalar, configurar e usar o Docker em vários sistemas operacionais e casos de uso. O site também contém informações sobre APIs do Docker, comandos do Docker CLI e dicas para solucionar problemas.

Algumas seções úteis da documentação do Docker incluem:

- [Primeiros passos com Docker](https://docs.docker.com/get-started/)
- [Referência do Docker CLI](https://docs.docker.com/engine/reference/commandline/cli/)
- [Referência da API do Docker](https://docs.docker.com/engine/api/v1.41/)
- [Referência do Docker Compose](https://docs.docker.com/compose/compose-file/)
- [Referência do Dockerfile](https://docs.docker.com/engine/reference/builder/)

A documentação do Docker é um ótimo recurso para aprender a usar o Docker e solucionar problemas que você encontrar.

### Docker Hub

O [Docker Hub](https://hub.docker.com/) é um repositório baseado em nuvem que permite armazenar, compartilhar e gerenciar imagens Docker. Ele inclui repositórios públicos e privados, além de compilações e fluxos de trabalho automatizados. Você pode usar o Docker Hub para armazenar suas próprias imagens Docker e também encontrar imagens pré-compiladas para aplicações e ferramentas de software populares.

Alguns recursos úteis do Docker Hub incluem:

- [Pesquisar imagens Docker](https://hub.docker.com/search?type=image)
- [Armazenar e gerenciar imagens em repositórios](https://hub.docker.com/repositories)
- A compilação automática do Docker Hub foi descontinuada e será encerrada em 1º de abril de 2027. Consulte o [guia de migração](https://docs.docker.com/docker-hub/repos/manage/builds/migrate/) para adotar um fluxo de compilação compatível.

O Docker Hub é uma ferramenta essencial para trabalhar com Docker e pode economizar bastante tempo e esforço ao gerenciar e compartilhar imagens.

## Conclusão

Docker é uma ferramenta poderosa que ajuda a tornar suas aplicações mais portáveis, eficientes e fáceis de implantar. Seguindo estas boas práticas e dicas, você pode criar contêineres Docker seguros, fáceis de usar e rápidos de implantar. Seja para criar uma nova aplicação ou migrar uma existente para o Docker, estas etapas ajudam você a começar a criar contêineres Docker.
