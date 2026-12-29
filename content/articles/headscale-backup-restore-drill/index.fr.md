---
title: "Sauvegarder et restaurer Headscale sur un hôte de remplacement"
date: 2026-12-29
lastmod: 2026-12-29
toc: true
draft: false
description: "Sauvegardez Headscale avec SQLite, restaurez-le sur un hôte isolé et vérifiez les connexions, le DNS et les routes."
genre: ["Sécurité des réseaux", "Auto-hébergement"]
tags: ["Headscale", "SQLite", "reprise après sinistre", "routage de sous-réseau"]
cover: "/img/cover/headscale-backup-restore-drill.webp"
coverAlt: "Deux châssis de serveur entre lesquels une copie protégée de la base de données est transférée vers le serveur de remplacement."
coverCaption: ""
---

Votre serveur Headscale tombe en panne. Les appareils enregistrés se reconnecteront-ils après le transfert de la sauvegarde SQLite sur un autre hôte ? Restaurez ensemble la base de données, la configuration et les clés du serveur. Rendez ensuite l’URL d’origine du serveur de coordination accessible depuis un hôte de remplacement isolé, puis comparez l’état des appareils à leur état de référence.

Cet exercice de sauvegarde et de restauration de Headscale permet de mesurer le temps de reprise, de recenser les contrôles réussis et de vérifier le retour à l’hôte d’origine. Utilisez des données de test et des clients déjà enregistrés dans le laboratoire pour préserver votre tailnet de production.

## Préparer l’exercice de reprise

Utilisez deux hôtes Linux ou machines virtuelles avec la même version de Headscale, un nom d’hôte de coordination réservé au laboratoire et un certificat TLS de confiance pour ce nom. Pour conserver les identifiants numériques des propriétaires, faites correspondre les identifiants d’utilisateur et de groupe du compte de service sur les deux hôtes. Notez la version et le mode d’installation. Les commandes ci-dessous supposent un paquet Linux standard avec systemd. En cas d’installation conteneurisée, arrêtez le conteneur Headscale et sauvegardez sur l’hôte la configuration et les données montées. [Prérequis d’installation de Headscale](https://headscale.net/stable/setup/requirements/)

Placez les deux serveurs, les clients, le routeur de sous-réseau et le service de test dans un laboratoire isolé. Placez le service de test sur un sous-réseau dépourvu de chemin direct depuis les clients. Limitez l’accès aux infrastructures externes. Utilisez un relais du laboratoire si votre topologie l’exige. Enregistrez d’abord les deux clients de test et le routeur de sous-réseau auprès de l’hôte source. Conservez leur état Tailscale local tout au long de l’exercice.

Avant d’arrêter le serveur source, notez **l’identifiant et l’adresse IP sur le tailnet** de chaque nœud, le nom MagicDNS d’un nœud pair et une route de sous-réseau approuvée. Vérifiez qu’un client atteint le service en écoute et que l’autre se voit refuser l’accès. Depuis le client refusé, effectuez un test distinct et autorisé vers le même service derrière le routeur, par exemple une requête sur un deuxième port. Répétez les trois tests après la bascule et après le retour en arrière.

## Sauvegarder SQLite et l’identité du serveur

Conservez ensemble **les fichiers d’un même jeu de sauvegarde**. Relevez les chemins dans la configuration de l’installation en service avant de créer l’archive.

| Éléments à inclure | Points à vérifier |
|---|---|
| SQLite et répertoire de données | Le chemin configuré de la base de données, les fichiers de journal éventuels et la clé Noise. Ajoutez la clé du relais intégré si celui-ci est activé. |
| Configuration et règles d’accès | Incluez le fichier de règles d’accès et le fichier d’enregistrements DNS supplémentaires, s’ils existent. Les règles stockées en base sont sauvegardées avec SQLite. Sauvegardez séparément les fichiers référencés qui se trouvent hors des répertoires standard. |
| Dépendances du point d’accès | Conservez la configuration du proxy inverse, les éléments TLS de confiance ou la procédure d’obtention du certificat, ainsi que l’enregistrement DNS du laboratoire. Documentez les surcharges de configuration du service, les règles du pare-feu et les responsables de chaque dépendance. |

Les [instructions de sauvegarde de Headscale](https://headscale.net/stable/setup/upgrade/) demandent d’arrêter le service et de copier les deux répertoires standard. Arrêtez aussi tout autre processus qui écrit dans la base. Lorsque SQLite utilise la journalisation anticipée, une modification validée peut encore se trouver dans le journal WAL. Si un fichier WAL subsiste, conservez-le avec la base correspondante. [Journalisation anticipée dans SQLite](https://sqlite.org/wal.html)

Sur l’hôte source, utilisez un compte disposant des droits sudo. Ces commandes créent un répertoire privé et archivent les chemins standard. Si un chemin sauvegardé est un lien symbolique, sauvegardez aussi sa cible. Les commandes de sauvegarde s’arrêtent à la première erreur. Si l’erreur survient après l’arrêt de Headscale, recherchez sa cause et redémarrez le service sur l’hôte source avant de reprogrammer l’exercice.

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

Comparez le contenu de l’archive à votre inventaire. Conservez l’archive, la somme de contrôle et les dépendances sauvegardées séparément hors de l’hôte, dans un espace chiffré à accès restreint. Comparez la somme de contrôle à une copie de confiance pour détecter les modifications accidentelles. L’archive contient des clés privées et peut contenir des identifiants. Maintenez Headscale à l’arrêt sur l’hôte source pendant la bascule et conservez son état d’origine pour le retour en arrière.

## Restaurer sur l’hôte de remplacement

Démarrez le chronomètre de reprise lorsque vous déclarez l’hôte source indisponible. Incluez la récupération de l’archive et la préparation de l’hôte de remplacement si elles ont lieu après ce point de départ. Notez si l’hôte de remplacement était déjà provisionné.

1. Copiez le jeu de sauvegarde dans un répertoire privé sur l’hôte de remplacement isolé. Installez la même version de Headscale. Une mise à niveau de Headscale peut migrer la base de données. Prévoyez donc un exercice distinct pour tout changement de version. [Ordre des mises à niveau de Headscale](https://headscale.net/stable/setup/upgrade/)
2. Arrêtez Headscale sur l’hôte de remplacement. Déplacez ses répertoires initiaux `/etc/headscale` et `/var/lib/headscale` s’ils existent. Restaurez dans des répertoires vides pour éviter de mélanger d’anciens fichiers de base ou de journal avec ceux de la sauvegarde.
3. Sur l’hôte de remplacement, exécutez les commandes suivantes depuis le répertoire privé qui contient la sauvegarde. L’extraction commence uniquement si la vérification de la somme de contrôle réussit.

   ```bash
   sha256sum -c headscale.tar.sha256 &&
     sudo tar --numeric-owner -C / -xpf headscale.tar
   ```

4. Restaurez les dépendances externes. Contrôlez les propriétaires des fichiers et vérifiez les droits du compte de service sur l’hôte de remplacement, y compris le droit d’écriture dans le répertoire SQLite. Vérifiez la présence des clés et des règles d’accès configurées. Le [guide de configuration de Headscale](https://headscale.net/stable/ref/configuration/) explique comment trouver les paramètres correspondant à votre version. Pendant que Headscale est à l’arrêt, copiez le répertoire de base de données restauré dans un emplacement distinct accessible en écriture et exécutez `PRAGMA quick_check;` sur la copie avec le client en ligne de commande SQLite. Le résultat attendu est `ok`.
5. Faites pointer **l’enregistrement DNS de coordination réservé au laboratoire** vers l’hôte de remplacement. Conservez la même `server_url` et maintenez l’hôte source à l’écart de ce point d’accès. Laissez expirer les réponses DNS mises en cache dans le laboratoire.
6. Sur l’hôte de remplacement, validez la configuration puis démarrez Headscale. Arrêtez-vous et recherchez la cause si l’une des commandes échoue.

   ```bash
   sudo headscale configtest &&
     sudo systemctl start headscale
   ```

7. Depuis les clients, vérifiez que le nom de l’hôte de coordination mène à l’hôte de remplacement et que son certificat TLS est reconnu comme fiable. Examinez ensuite les journaux et les listes de nœuds et de routes de l’hôte de remplacement. Le contrôle d’intégrité de la base de données et ces commandes donnent un premier aperçu. Les tests lancés depuis les clients établissent si le réseau restauré fonctionne.

   ```bash
   sudo journalctl -u headscale -n 50 --no-pager
   sudo headscale nodes list
   sudo headscale nodes list-routes
   ```

## Vérifier les reconnexions, le DNS, les routes et les règles d’accès

Utilisez les deux clients déjà enregistrés. Redémarrez leurs services Tailscale si nécessaire pour obtenir de nouvelles sessions, sans déconnecter les comptes ni réenregistrer les appareils. Notez les actions requises sur les clients. Les échanges entre nœuds et l’application des règles existantes peuvent se poursuivre pendant une panne du serveur de coordination, car les clients mettent l’état du réseau en cache. Confirmez que de nouvelles sessions de coordination s’ouvrent sur le serveur de remplacement avant de compter les reconnexions. [Comportement de Tailscale en cas de panne du serveur de coordination](https://tailscale.com/docs/reference/coordination-server-down)

| Contrôle | Éléments à consigner |
|---|---|
| **Reconnexion** | L’hôte de remplacement signale une activité récente des clients. Comparez les identifiants et les adresses IP avec les valeurs d’origine. Notez combien de clients se sont reconnectés sur le nombre total et si une nouvelle authentification a été nécessaire. |
| **DNS** | Exécutez `getent ahostsv4` depuis un client Linux avec le nom MagicDNS complet du nœud pair. Comparez la réponse à l’adresse IP relevée. Si vous utilisez un DNS à vues séparées ou des enregistrements supplémentaires, interrogez un nom par type de configuration utilisé. [DNS dans Headscale](https://headscale.net/stable/ref/dns/) |
| **Route de sous-réseau** | Comparez les préfixes approuvés et ceux effectivement desservis avec `headscale nodes list-routes`. Depuis le client autorisé, envoyez une requête à l’application derrière le routeur et vérifiez le corps de la réponse. Les clients Linux doivent accepter les routes. [Routes de sous-réseau dans Headscale](https://headscale.net/stable/ref/routes/) |
| **Règles d’accès** | Ouvrez une nouvelle connexion vers le même service en écoute depuis chaque client. La requête autorisée doit réussir et la requête interdite doit échouer dans le délai choisi. Vérifiez la route du client sans autorisation et effectuez un autre test autorisé avant d’attribuer l’échec aux règles d’accès. [Règles d’accès dans Headscale](https://headscale.net/stable/ref/policy/) |

Pour vérifier le service, utilisez une URL de test derrière le routeur dont la réponse est connue. Remplacez l’adresse et le port de l’exemple par les valeurs du laboratoire. Exécutez la commande depuis chaque client et notez le résultat. Un dépassement de délai ne suffit pas à en déterminer la cause.

```bash
curl --fail --silent --show-error --max-time 5 http://192.0.2.10:8080/health
```

Arrêtez le chronomètre de reprise une fois tous les contrôles requis passés. Notez la date et l’heure de création de l’archive ainsi que la dernière modification connue sur l’hôte source. Examinez les changements postérieurs à l’instantané, en particulier les suppressions de nœuds, les nouveaux enregistrements, les approbations de routes, les modifications des règles et les renouvellements de clés. Apportez les corrections nécessaires avant de rendre un service de production restauré accessible.

## Revenir à l’hôte d’origine

Lancez un chronomètre distinct lorsque vous décidez de revenir en arrière. Arrêtez l’hôte de remplacement et retirez-le du point d’accès du laboratoire. Faites de nouveau pointer l’enregistrement DNS ou la cible du proxy vers l’hôte d’origine et démarrez le service d’origine avec les données conservées. Attendez l’expiration des réponses DNS mises en cache pour le point d’accès. Confirmez que de nouvelles sessions de coordination s’ouvrent sur l’instance d’origine, puis répétez les tests du DNS, des routes et des règles d’accès avant d’arrêter le chronomètre.

Si l’hôte d’origine est perdu, rediriger l’enregistrement DNS vers cet hôte ne rétablira pas le service. Utilisez un autre hôte vierge, le jeu de sauvegarde conservé et la version logicielle correspondante. Si l’hôte de remplacement a accepté des changements après la bascule, prenez-les en compte avant de revenir en arrière. Un seul serveur doit répondre au point d’accès de coordination pendant la transition.

## Consigner le résultat de l’exercice

Le 29 décembre 2026, j’ai réalisé l’exercice avec Headscale v0.29.9, SQLite et Tailscale v1.106.6. J’ai utilisé des espaces de noms réseau et des répertoires de données distincts pour l’instance d’origine et celle de remplacement dans une seule machine virtuelle Linux hors ligne. Une adresse IP flottante a conservé la même URL HTTP de coordination. J’ai redémarré Tailscale sur les nœuds enregistrés en conservant leur état local.

| Contrôle | Résultat observé |
|---|---|
| Reconnexions des clients | Les 3 nœuds sur 3 se sont reconnectés dans les deux sens. Les deux clients et le routeur de sous-réseau ont conservé leurs identifiants de nœud et leurs adresses IP sur le tailnet sans nouvelle authentification. |
| MagicDNS | Après la restauration puis le retour en arrière, les deux clients ont résolu le nom MagicDNS complet du routeur vers son adresse IP d’origine sur le tailnet. |
| Route de sous-réseau | Le préfixe restauré est resté approuvé et desservi. Le client autorisé a atteint l’application derrière le routeur après chacune des deux bascules. |
| Règles d’accès | Après chaque bascule, la tentative du client non autorisé vers le port restreint a expiré, tandis que le même client a atteint un port autorisé sur le même service en aval. |
| Temps de reprise | **36,01 secondes** entre la déclaration de la panne et la réussite de tous les contrôles sur l’instance de remplacement. La vérification de la somme de contrôle de l’archive et le contrôle d’intégrité de SQLite ont également réussi. |
| Résultat du retour en arrière | **72,12 secondes** pour revenir à l’instance d’origine et réussir les mêmes contrôles. |

Ces temps proviennent d’un seul exercice complet avec une instance de remplacement préparée à l’avance et une archive locale. Un délai plus court a interrompu un essai précédent pendant les vérifications du trafic TCP routé. Le laboratoire a interrogé directement MagicDNS. L’intégration au résolveur de l’hôte, les changements DNS du point d’accès, TLS et le transfert via un relais nécessitent des contrôles distincts.

Conservez les temps de reprise et de retour en arrière avec l’inventaire de sauvegarde et les résultats des tests. Effectuez les mêmes contrôles lors du prochain exercice pour comparer les délais et repérer les contrôles manquants. Pour choisir qui doit exploiter le plan de coordination, consultez le [comparatif entre Tailscale et Headscale](/articles/tailscale-vs-headscale-comparison-guide/).
