---
title: "Récupérer les fichiers d’une clé USB défaillante avec GNU ddrescue"
date: 2026-12-29
lastmod: 2026-12-29
toc: true
draft: false
description: "Récupérez les fichiers d’une clé USB défaillante sous Linux. Reprenez la copie GNU ddrescue avec son fichier de suivi."
genre: ["Récupération de données", "Linux"]
tags: ["GNU ddrescue", "récupération de fichiers USB", "image disque", "PhotoRec"]
cover: "/img/cover/recover-failing-usb-drive-ddrescue.webp"
coverAlt: "Une clé USB à côté d’un disque portable, séparés par un trait de lumière bleue."
coverCaption: ""
---

Votre clé USB présente des erreurs de lecture alors que Linux affiche la capacité attendue ? Si la clé reste connectée, **créez une image de la clé entière avec GNU ddrescue**. Enregistrez l’image (une copie du périphérique entier) et son fichier de suivi (le relevé de progression, aussi appelé mapfile) sur un autre support physique.

Servez-vous du fichier de suivi pour reprendre la copie, puis récupérez les fichiers depuis l’image. Si vous ne pouvez pas accepter leur perte, arrêtez et faites appel à un spécialiste.

L’exercice ci-dessous utilise une image de 16 Mio qui contient deux fichiers connus. Vous copierez le premier Mio, reprendrez la copie avec le même fichier de suivi, puis comparerez les sommes SHA-256 des fichiers récupérés à celles des originaux.

## Décider quand arrêter

**Arrêtez et contactez un spécialiste de la récupération de données** si les fichiers n’ont pas de sauvegarde et que leur perte serait inacceptable. Faites de même si le connecteur est abîmé, si la clé chauffe anormalement, si Linux affiche une capacité incorrecte ou si la clé se déconnecte à répétition. Débranchez-la une fois la copie arrêtée. Évitez les reconnexions et tentatives de réparation répétées.

Si la clé reste connectée, affiche la capacité attendue et que vous acceptez le risque de perte de données, tentez une première passe. Gardez la source démontée. Ne formatez pas la clé, ne lancez pas de réparation du système de fichiers et n’y écrivez rien. Consultez les [consignes de sécurité de GNU ddrescue](https://www.gnu.org/software/ddrescue/manual/ddrescue_manual.html#Important-advice).

## S’exercer sur une image jetable

Ouvrez un terminal sous Debian ou Ubuntu avec des droits d’administration pour installer les outils de l’exercice. Le paquet s’appelle `gddrescue`, et la commande de copie `ddrescue`.

```bash
sudo apt install gddrescue dosfstools mtools
```

### Créer la source et relever les sommes de contrôle

Ouvrez une nouvelle session de terminal pour l’exercice. Une fois le répertoire temporaire créé, exécutez les commandes avec votre compte habituel. Elles manipulent de simples fichiers. Le système de fichiers FAT commence au début de l’image, sans table de partitions ni montage.

```bash
lab=$(mktemp -d) && cd "$lab" || exit 1
mkdir originals recovered
printf '123,456\n' > originals/REPORT.TXT
head -c 2097152 /dev/zero | LC_ALL=C tr '\000' 'A' > originals/SAMPLE.BIN
(cd originals && sha256sum REPORT.TXT SAMPLE.BIN) > SHA256SUMS

truncate -s 16M source.img
mkfs.fat source.img
mcopy -i source.img originals/REPORT.TXT originals/SAMPLE.BIN ::
```

### Copier le premier Mio, puis reprendre

La première commande limite la copie à **1 Mio**. Vous obtenez ainsi un point d’arrêt prévisible sur des données de test saines. L’exercice ne provoque aucune erreur de lecture.

```bash
ddrescue --no-scrape --size=1MiB source.img rescue.img rescue.map
ddrescuelog --show-status rescue.map
wc -c < rescue.img
```

L’image doit faire 1 048 576 octets. Le fichier de suivi indique les plages copiées par ddrescue. Gardez **la même source, la même image de sortie et le même fichier de suivi**, puis retirez la limite de taille. Ddrescue saute les plages déjà copiées et poursuit avec le reste. Consultez le [manuel de GNU ddrescue](https://www.gnu.org/software/ddrescue/manual/ddrescue_manual.html#Algorithm).

```bash
ddrescue --no-scrape source.img rescue.img rescue.map
ddrescuelog --show-status rescue.map
wc -c < rescue.img
cmp source.img rescue.img
```

Attendez-vous à 16 777 216 octets. Si les images sont identiques, `cmp` n’affiche rien. Une clé défaillante risque de laisser des plages illisibles. Pour une image complète, le total `rescued` doit correspondre à la taille de la source, et les totaux `non-tried`, `non-trimmed`, `non-scraped` et `bad-sector` doivent tous être à zéro. La fin de la copie ne suffit pas à le garantir.

### Extraire et vérifier les deux fichiers

Lisez les fichiers depuis `rescue.img` et écrivez-les dans le répertoire distinct `recovered`. Depuis ce répertoire, comparez leurs sommes de contrôle à celles des originaux.

```bash
mcopy -i rescue.img ::REPORT.TXT recovered/REPORT.TXT
mcopy -i rescue.img ::SAMPLE.BIN recovered/SAMPLE.BIN
(cd recovered && sha256sum -c ../SHA256SUMS)
```

Les deux lignes doivent indiquer une vérification réussie, affichée sous la forme `OK` avec les paramètres régionaux anglais. Une somme différente ou un fichier manquant indique un échec. Lors d’une vraie récupération sans sommes de contrôle d’origine, ouvrez ou testez les fichiers récupérés sur un support sain. Une ouverture réussie offre moins de garanties qu’une somme identique.

## Créer une image de la clé défaillante sous Linux

### Vérifier la source et la destination

Repérez **le périphérique USB entier** grâce au mode de connexion, au modèle, au numéro de série s’il est disponible et à la capacité. Choisissez l’entrée du disque, par exemple `/dev/sdb`, pour créer l’image. Démontez toutes les partitions montées de la source à l’aide du gestionnaire de fichiers ou de `umount`. Vérifiez ensuite que la source et ses partitions n’affichent aucun point de montage.

```bash
lsblk -o NAME,SIZE,MODEL,SERIAL,TRAN,TYPE,MOUNTPOINTS
ls -l /dev/disk/by-id/
```

Utilisez **un autre support physique**, avec assez de place pour la capacité totale de la clé et les fichiers récupérés. Choisissez un système de fichiers qui accepte une image de cette taille. Remplacez `/mnt/healthy` par le point de montage de la destination. Retrouvez dans l’arborescence de `lsblk` la source indiquée par `findmnt`.

Par exemple, si `findmnt` indique `/dev/sdc1`, vérifiez que `lsblk` affiche cette partition sous `/dev/sdc` et que la clé USB défaillante correspond à un autre périphérique, par exemple `/dev/sdb`. Arrêtez si le point de montage est absent ou si vous ne pouvez pas confirmer que la destination se trouve sur un autre support physique.

```bash
findmnt --mountpoint /mnt/healthy
df -h /mnt/healthy
```

Affectez à `source` le lien vérifié sous `/dev/disk/by-id/` correspondant au disque entier, sans suffixe de partition. Faites pointer `recovery` vers le support sain. Créez un répertoire neuf pour chaque périphérique USB. Si sa création échoue ou si vous avez un doute sur le lien de la source, arrêtez et vérifiez les chemins.

```bash
source=/dev/disk/by-id/REPLACE_WITH_VERIFIED_USB_ID
recovery=/mnt/healthy/usb-recovery
lsblk -o NAME,SIZE,MODEL,SERIAL,TRAN,TYPE,MOUNTPOINTS -- "$source"
mkdir -- "$recovery"
```

### Lancer la première passe

Vérifiez l’ordre des arguments avant de confirmer l’invite. Le premier désigne la source, le deuxième l’image de sortie et le troisième le fichier de suivi. L’option `--no-scrape` saute la phase de lecture fine, afin de consacrer moins de temps aux zones difficiles pendant la première passe.

```bash
sudo ddrescue --ask --no-scrape "$source" "$recovery/usb.img" "$recovery/usb.map"
ddrescuelog --show-status "$recovery/usb.map"
```

Pour interrompre la copie, appuyez sur **Ctrl+C**. Laissez ddrescue enregistrer le fichier de suivi et quitter. Avant de reprendre, vérifiez de nouveau l’identité du périphérique et l’absence de montage. Relancez la même commande avec la même image et le même fichier de suivi. Gardez-les ensemble pendant et après la récupération. Consultez les [options de GNU ddrescue](https://www.gnu.org/software/ddrescue/manual/ddrescue_manual.html#Invoking-ddrescue).

### Récupérer les fichiers depuis l’image

Si votre outil de récupération lit le système de fichiers de l’image, essayez de copier les fichiers en conservant leurs noms et dossiers. Utilisez un outil qui ouvre l’image en lecture seule. Travaillez sur une copie de l’image si vous comptez réparer le système de fichiers.

Si le système de fichiers est illisible, essayez **PhotoRec** sur l’image. Sous Debian ou Ubuntu, installez le paquet `testdisk` pour obtenir la commande `photorec`. PhotoRec recherche des signatures de fichiers et perd généralement les noms d’origine et l’arborescence.

```bash
mkdir -- "$recovery/photorec-output"
photorec "$recovery/usb.img"
```

Sélectionnez la partition concernée dans l’image et choisissez **Search** (rechercher). Choisissez **Other** (autre système de fichiers) pour FAT, exFAT ou NTFS. Si PhotoRec propose **Whole** (partition entière) pour un système de fichiers endommagé, choisissez cette option pour analyser toute la partition sélectionnée.

Sélectionnez `photorec-output` sur le support sain. PhotoRec place les fichiers dans les dossiers `recup_dir.*`. Consultez le [guide pas à pas de PhotoRec](https://www.cgsecurity.org/wiki/PhotoRec_Step_By_Step) pour les écrans de sélection.

### Décider s’il faut relire les zones illisibles

Vérifiez les fichiers récupérés avant de solliciter de nouveau la clé. Si des fichiers essentiels manquent encore et que la clé reste stable, vérifiez son identité et l’absence de montage avant de tenter une passe de relance. Cette commande autorise aussi la lecture fine. La limite du nombre de passes ne fixe pas de durée maximale.

```bash
sudo ddrescue --ask --retry-passes=1 "$source" "$recovery/usb.img" "$recovery/usb.map"
ddrescuelog --show-status "$recovery/usb.map"
```

Arrêtez si la clé commence à se déconnecter, chauffe ou présente davantage de problèmes de lecture. Si ddrescue récupère plus de données, relancez l’extraction vers un nouveau répertoire pour conserver les fichiers déjà obtenus. Faites appel à un spécialiste si les fichiers encore manquants le justifient.

## Conserver les fichiers vérifiés

Copiez les fichiers récupérés et vérifiés vers un autre support sain. Gardez l’image et son fichier de suivi ensemble jusqu’à la vérification des fichiers recherchés. Pour d’autres systèmes et cas de récupération, consultez le [comparatif des outils de récupération de données](/articles/best-data-recovery-tools-recover-lost-files/).
