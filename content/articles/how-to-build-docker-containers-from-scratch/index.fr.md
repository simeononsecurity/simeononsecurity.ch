---
title: "Construire des conteneurs Docker efficaces et sécurisés : Un guide pour les débutants"
date: 2023-02-24
lastmod: 2026-12-29
toc: true
draft: false
description: "Construisez et testez un conteneur nginx avec Docker. Publiez un port local, vérifiez la réponse HTTP et nettoyez le test."
tags: ["docker", "conteneurs", "conteneurisation", "devops", "déploiement", "portabilité", "efficacité", "sécurité", "meilleures pratiques", "Fichier Docker", "images de base", "variables d'environnement", "les montages de volumes", "utilisateur root", "images actualisées", "développement de logiciels", "images du conteneur", "Hub Docker", "orchestration de conteneurs", "Kubernetes"]
cover: "/img/cover/A_3D_animated_image_of_a_secure_well-organized_container.webp"
coverAlt: "Image animée en 3D d'un conteneur sécurisé et bien organisé sur lequel figure le logo Docker, entouré de divers outils et équipements liés à l'ingénierie logicielle et au DevOps."
coverCaption: ""
---

**Comment construire des conteneurs Docker**

Docker est un outil puissant qui peut être utilisé pour créer des applications portables et facilement déployables. Dans ce guide, nous allons couvrir les étapes de base pour créer et construire des conteneurs Docker. Nous passerons également en revue quelques bonnes pratiques et astuces pour garantir que vos conteneurs Docker sont efficaces, sécurisés et faciles à utiliser.

## Comprendre Docker

Avant de commencer à construire des conteneurs Docker, il est important de comprendre ce qu'est Docker et comment il fonctionne.

Les images Docker regroupent le code et les dépendances pour un système et une architecture compatibles. Un conteneur s'exécute à partir d'une image. Les conteneurs Linux partagent un noyau Linux. Vérifiez les montages et privilèges avant l'exécution.

Les conteneurs sont légers et faciles à déployer, ce qui en fait un choix populaire pour la création et le déploiement d'applications. Avec Docker, vous pouvez créer, gérer et exécuter des conteneurs à l'aide d'une simple interface de ligne de commande.

## Construire une image Docker

Voici les étapes de base pour créer une image Docker :

1. **Créer un fichier Docker**
2. **Construire l'image**
3. **Exécuter le conteneur**

Utilisez une instance locale de Docker Engine 28 ou plus récente, ou une version actuelle de Docker Desktop en mode conteneurs Linux. Sous Windows, utilisez un terminal WSL avec l'intégration Docker. Il vous faut Internet, Bash ou Zsh et curl.

### Étape 1 : Créer un fichier Docker

Vérifiez que Docker affiche un client et un serveur. Créez un répertoire vide, ou choisissez un autre nom si celui-ci existe. Enregistrez la page sous `index.html` et la recette sous `Dockerfile` dans ce répertoire.

```bash
docker version
mkdir sos-nginx-lab && cd sos-nginx-lab
```

```html
<!doctype html>
<html lang="fr">
<meta charset="utf-8">
<title>sos-nginx-lab</title>
<p>Le test nginx fonctionne.</p>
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

Décortiquons ce fichier Docker :

- `FROM ubuntu:24.04`.
- `RUN` met à jour la liste des paquets et installe le serveur web nginx.
- `COPY index.html /var/www/html/` copie le fichier index.html dans la racine web du conteneur.
- `EXPOSE 80`. Cette instruction documente le port 80 du conteneur. Elle ne publie pas le port sur l'hôte. Consultez la [référence Dockerfile](https://docs.docker.com/reference/dockerfile/#expose).
- `CMD ["nginx", "-g", "daemon off;"]` démarre le serveur nginx et le fait tourner au premier plan.

### Étape 2 : Construire l'image

Lancez la construction depuis le répertoire contenant les deux fichiers. Le point désigne le répertoire courant, `-t` nomme l'image et `--pull` vérifie la version actuelle de l'image de base.

```bash
docker build --pull -t sos-nginx-lab:local .
```

### Étape 3 : lancer, vérifier et nettoyer

Démarrez le conteneur et envoyez une requête HTTP. L'option `--pull=never` exige l'image locale. Attendez la réponse HTTP 200 et la page enregistrée. Avec les réglages réseau par défaut, le port est publié sur la boucle locale IPv4. Consultez la [référence Docker sur la publication des ports](https://docs.docker.com/engine/network/port-publishing/) pour les anciennes versions.

```bash
docker run --pull=never -d --name sos-nginx-lab -p 127.0.0.1:8080:80 sos-nginx-lab:local
curl -fsS -i --retry 5 --retry-connrefused --retry-delay 1 http://127.0.0.1:8080/
```

Si le port 8080 est occupé, choisissez un autre port hôte et adaptez l'URL. Si la page ne se charge pas, consultez `docker logs sos-nginx-lab`. À la fin, arrêtez et supprimez le conteneur puis supprimez l'image de test.

```bash
docker stop sos-nginx-lab
docker rm sos-nginx-lab
docker image rm sos-nginx-lab:local
```

## Meilleures pratiques

Maintenant que vous savez comment construire des conteneurs Docker, passons en revue quelques bonnes pratiques pour vous assurer que vos conteneurs Docker sont efficaces, sécurisés et faciles à utiliser.

### Utiliser de petites images de base

Pour que vos conteneurs Docker restent petits et rapides à déployer, il est préférable d'utiliser de petites images de base qui ne contiennent que les dépendances dont votre application a besoin. Par exemple, au lieu d'utiliser un système d'exploitation complet comme Ubuntu ou CentOS, vous pouvez utiliser une image plus petite comme Alpine Linux ou BusyBox.

### Minimiser les couches

Actualisez l'index et installez le paquet dans une seule instruction RUN pour éviter de réutiliser un index obsolète en cache.

```dockerfile
RUN apt-get update
RUN apt-get install -y apache2
```
vs
```dockerfile
RUN apt-get update && apt-get install -y apache2 && rm -rf /var/lib/apt/lists/*
```

### Utiliser des variables d'environnement

Utilisez les variables d'environnement pour des paramètres non secrets, comme le port lu par l'application. Les trois extraits Node.js supposent un fichier de verrouillage Yarn Classic et un script de démarrage.

```bash
docker run -e PORT=3000 my-app
```
```Dockerfile
FROM node:22-bookworm

# Définir le répertoire de travail
WORKDIR /app

# Copier package.json et yarn.lock dans le conteneur
COPY package.json yarn.lock ./

# Installer les dépendances
RUN yarn install --frozen-lockfile

# Copier le code de l’application dans le conteneur
COPY . .

# Exposer le port de l’application
ENV PORT=3000
EXPOSE 3000

# Démarrer l’application
CMD ["yarn", "start"]
```

### Utiliser des montages en volume

Les montages de volumes sont un moyen de partager des données entre votre système hôte et votre conteneur Docker. Cela facilite la gestion des données et réduit la taille de votre conteneur Docker. Par exemple, vous pouvez utiliser un montage de volume pour partager un fichier de base de données entre votre système hôte et votre conteneur.

Ex :
```bash
docker run -v /home/user/app/data:/app/data my-app
```

```Dockerfile
FROM node:22-bookworm

# Définir le répertoire de travail
WORKDIR /app

# Copier les fichiers package.json et yarn.lock dans le conteneur
COPY package.json yarn.lock ./

# Installer les dépendances
RUN yarn install --frozen-lockfile

# Copier le reste du code de l’application dans le conteneur
COPY . .

# Exposer le port de l’application
ENV PORT=3000
EXPOSE 3000

# Démarrer l’application
CMD ["yarn", "start"]

# Monter un volume pour les données de l’application
VOLUME ["/app/data"]
```

### Éviter de s'exécuter en tant que root

Créez un utilisateur sans privilèges si l'image n'en fournit pas, puis sélectionnez-le avec USER. Le test nginx reprend les réglages du paquet. En dehors du test, configurez l'application pour fonctionner sans root.

```Dockerfile
FROM node:22-bookworm

# Créer un utilisateur pour exécuter le conteneur
RUN useradd --user-group --create-home --shell /bin/false app

# Changer le répertoire de travail pour le dossier personnel de l’utilisateur de l’application
WORKDIR /home/app

# Installer les dépendances avec l’utilisateur de l’application
COPY package.json yarn.lock ./
RUN chown -R app:app /home/app
USER app
RUN yarn install --frozen-lockfile --production

# Copier le code avec l’utilisateur de l’application
COPY --chown=app:app . .

# Exposer le port
ENV PORT=3000
EXPOSE 3000

# Démarrer l’application avec l’utilisateur de l’application
CMD ["yarn", "start"]
```

### Maintenir les images à jour

Reconstruisez à partir d'une base maintenue avec des index de paquets à jour, testez la nouvelle image et remplacez l'ancien conteneur. Mettre à jour la base ne modifie pas un conteneur en cours d'exécution. Vérifiez séparément les dépendances de l'application.

```dockerfile
FROM ubuntu:24.04
RUN apt-get update && apt-get install -y --no-install-recommends nginx \
    && rm -rf /var/lib/apt/lists/*
COPY index.html /var/www/html/
EXPOSE 80
CMD ["nginx", "-g", "daemon off;"]
```

## Poursuivre vos études
### Documentation Docker
[Docker](https://www.docker.com/) est une plateforme open-source permettant de créer, d'expédier et d'exécuter des applications dans des conteneurs. Le site web de documentation de Docker fournit des informations détaillées sur l'installation, la configuration et l'utilisation de Docker pour une variété de systèmes d'exploitation et de cas d'utilisation. Le site web comprend également des informations sur les API de Docker, les commandes CLI de Docker et des conseils de dépannage.

Voici quelques sections utiles de la documentation Docker :

- [Bien démarrer avec Docker](https://docs.docker.com/get-started/)
- [Référence de la CLI Docker](https://docs.docker.com/engine/reference/commandline/cli/)
- [Référence de l’API Docker](https://docs.docker.com/engine/api/v1.41/)
- [Référence de Docker Compose](https://docs.docker.com/compose/compose-file/)
- [Référence de Dockerfile](https://docs.docker.com/engine/reference/builder/)

La documentation Docker est une excellente ressource pour apprendre à utiliser Docker et pour résoudre les problèmes que vous pourriez rencontrer.

### Docker Hub
[Docker Hub](https://hub.docker.com/) est un dépôt basé sur le cloud qui vous permet de stocker, de partager et de gérer des images Docker. Docker Hub comprend des dépôts publics et privés, ainsi que des constructions et des flux de travail automatisés. Vous pouvez utiliser Docker Hub pour stocker vos propres images Docker, ainsi que pour trouver des images préconstruites pour des applications et des outils logiciels courants.

Voici quelques-unes des fonctionnalités utiles de Docker Hub :

- [Rechercher des images Docker](https://hub.docker.com/search?type=image)
- [Stocker et gérer des images Docker dans des dépôts](https://hub.docker.com/repositories)
- La compilation automatique de Docker Hub est obsolète et prendra fin le 1er avril 2027. Consultez le [guide de migration](https://docs.docker.com/docker-hub/repos/manage/builds/migrate/) pour adopter un processus de compilation pris en charge.

Docker Hub est un outil essentiel pour travailler avec Docker, et il peut vous faire gagner beaucoup de temps et d'efforts lorsqu'il s'agit de gérer et de partager des images Docker.

## Conclusion

Docker est un outil puissant qui peut vous aider à rendre vos applications plus portables, plus efficaces et plus faciles à déployer. En suivant ces bonnes pratiques et ces conseils, vous pouvez créer des conteneurs Docker sécurisés, faciles à utiliser et rapides à déployer. Que vous créiez une nouvelle application ou que vous migriez une application existante vers Docker, ces étapes vous aideront à démarrer la création de conteneurs Docker.

