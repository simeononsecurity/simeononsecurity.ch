---
title: "Comment vérifier la mémoire ECC sous Linux"
date: 2026-12-29
lastmod: 2026-12-29
toc: true
draft: false
description: "Vérifiez si l’ECC est actif sous Linux. Examinez le matériel, le micrologiciel et les compteurs d’erreurs."
genre: ["Guides matériels","Fiabilité du système"]
tags: ["Mémoire ECC","Linux","EDAC","Erreurs de mémoire","Laboratoire informatique domestique"]
cover: "/img/cover/ecc-memory-linux-diagnostics.webp"
coverAlt: "Illustration d’une barrette de mémoire au-dessus d’une carte mère sombre aux pistes cyan"
coverCaption: ""
---

Pour vérifier si la **mémoire ECC** est active sous Linux, vérifiez la combinaison de composants, consultez le mode mémoire actif dans le micrologiciel et recherchez les signalements d’erreurs mémoire sur l’hôte. Un compteur lisible à zéro indique qu’aucune erreur de ce type n’a été enregistrée pour ce contrôleur pendant la période de comptage. En l’absence de compteurs, le signalement sous Linux reste à vérifier.

Effectuez les vérifications sur l’**hôte physique** de votre serveur de laboratoire domestique ou sur le périphérique de stockage en réseau (NAS). Une machine virtuelle voit le matériel et la télémétrie que son hyperviseur expose. Le [guide sur la mémoire ECC](/articles/the-role-of-ecc-memory-in-mitigating-data-corruption/) explique comment la correction des erreurs protège les données.

## Vérifiez le matériel et le micrologiciel

Comparez à la documentation du fabricant les modèles exacts du **processeur et de la carte mère ou du NAS, ainsi que les références des barrettes installées**. Vérifiez le type de barrette compatible et les emplacements à occuper. Recherchez une confirmation explicite de la prise en charge de l’ECC à l’échelle du système pour votre combinaison de processeur et de mémoire. L’ECC intégré de la DDR5 agit au sein de chaque puce DRAM et laisse hors de son périmètre la liaison avec le contrôleur mémoire. [Explication de Kingston sur l’ECC intégré aux puces DDR5](https://www.kingston.com/en/blog/pc-performance/ddr5-overview)

Dans le **BIOS ou l’UEFI**, vérifiez le mode mémoire actif si le fabricant l’affiche. Notez la version du micrologiciel et le réglage exact affiché. Si la carte affiche seulement `Auto`, consultez la description du fabricant pour votre configuration. Une fiche d’inventaire ne suffit pas à déterminer le réglage actif.

Utilisez [dmidecode](https://www.nongnu.org/dmidecode/) pour lire **SMBIOS**, l’inventaire matériel fourni par le micrologiciel. Le type 16 décrit l’ensemble physique de mémoire. Le type 17 décrit les dispositifs de mémoire installés. Relevez la référence de chaque barrette dans les emplacements occupés et comparez la largeur de données (`Data Width`) à la largeur totale (`Total Width`) lorsque les deux valeurs sont disponibles.

```sh
sudo dmidecode --type 16
sudo dmidecode --type 17
```

Dans le type 16, un **type de correction d’erreurs (`Error Correction Type`)** de valeur `Multi-bit ECC` indique que le micrologiciel signale la prise en charge de l’ECC multibit pour cet ensemble. Une largeur totale supérieure à la largeur de données constitue un autre indice. Avant de conclure, confirmez le mode configuré à l’aide du micrologiciel ou du pilote. [Spécification SMBIOS, types 16 et 17](https://www.dmtf.org/sites/default/files/standards/documents/DSP0134_3.9.0.pdf)

## Consultez les données d’erreurs mémoire sous Linux

Sous Linux, **EDAC** désigne la détection et la correction des erreurs. Un pilote compatible avec le signalement d’erreurs expose les contrôleurs mémoire sous les noms `mc0`, `mc1`, etc. Exécutez cette vérification en lecture seule dans un interpréteur POSIX comme `sh`. [Documentation d’EDAC sous Linux](https://docs.kernel.org/driver-api/edac.html)

```sh
for mc in /sys/devices/system/edac/mc/mc[0-9]*; do
  [ -d "$mc" ] || continue
  for field in mc_name ce_count ue_count seconds_since_reset; do
    [ -r "$mc/$field" ] || continue
    printf '%s/%s ' "${mc##*/}" "$field"
    cat "$mc/$field"
  done
done
```

**`ce_count`** compte les erreurs corrigibles. **`ue_count`** compte les erreurs non corrigibles. Utilisez **`seconds_since_reset`** pour interpréter la période de comptage lorsque le pilote expose ce champ. S’il existe, le fichier `dimm_edac_mode` dans un répertoire `dimm*` ou `rank*` indique le mode que le pilote signale pour la barrette ou le rang correspondant. [Interface sysfs d’EDAC sous Linux](https://www.kernel.org/doc/Documentation/ABI/testing/sysfs-devices-edac)

Si la boucle n’affiche aucun compteur exploitable, consultez le **journal du noyau pour le démarrage en cours**. Sur un hôte avec systemd, exécutez la commande ci-dessous. Sur les autres systèmes, consultez le journal du noyau avec `sudo dmesg`. Cherchez un signalement qui mentionne explicitement la mémoire. Un message d’initialisation du pilote ou une erreur matérielle générique ne suffit pas à confirmer le signalement des erreurs mémoire.

```sh
sudo journalctl -k -b --no-pager | grep -Ei 'EDAC|GHES|APEI|hardware error|ECC'
```

Sur certains systèmes, **le micrologiciel reçoit l’erreur en premier** puis transmet un enregistrement d’erreur au système d’exploitation. Cherchez une section consacrée à la mémoire dans cet enregistrement. Lisez l’événement dans son contexte, dans le journal complet, et consultez le journal de gestion du matériel si votre système en possède un. L’absence de messages ne confirme pas la transmission des événements. En cas d’échec d’accès au journal, consignez cet échec séparément. [Format des enregistrements d’erreurs du micrologiciel sous Linux](https://docs.kernel.org/firmware-guide/acpi/apei/output_format.html)

## Comparez deux hôtes d’un laboratoire domestique

Ces **exemples illustratifs** montrent comment interpréter une même indication de l’inventaire du micrologiciel selon les éléments disponibles sous Linux.

| Élément observé | Hôte A, compteurs Linux | Hôte B, aucun compteur exploitable |
| --- | --- | --- |
| Matériel | Le fabricant prend en charge le processeur, la carte et les barrettes DIMM installés | Le fabricant prend en charge le processeur, la carte et les barrettes DIMM installés |
| Micrologiciel | SMBIOS indique `Multi-bit ECC`. Le mode ECC actif s’affiche | SMBIOS indique `Multi-bit ECC`. Le mode actif est indisponible |
| Linux | `mc0/ce_count 0` et `mc0/ue_count 0` | Aucun compteur EDAC lisible ni enregistrement d’erreur mémoire pour le démarrage en cours |
| Bilan | ECC actif selon le micrologiciel. Les compteurs Linux sont disponibles et indiquent zéro erreur enregistrée | Prise en charge de l’ECC documentée. Mode actif et signalement sous Linux à vérifier |

*Sur l’hôte A, zéro décrit la période observée. Sur l’hôte B, consignez les éléments manquants et vérifiez le mécanisme de signalement documenté par le fabricant.*

## Conservez votre liste de vérification

- **Matériel:** Relevez le modèle du processeur, celui de la carte ou du NAS et les références des barrettes DIMM installées. Conservez la configuration prise en charge par le fabricant.
- **Micrologiciel:** Notez séparément la version du micrologiciel, le mode mémoire actif s’il s’affiche et le type de correction indiqué par SMBIOS.
- **Linux:** Notez la version du noyau renvoyée par `uname -r`, le nom du contrôleur, les compteurs CE et UE, le temps écoulé depuis la réinitialisation des compteurs si cette donnée est disponible et les entrées de journal propres à la mémoire.
- **Décision:** Indiquez séparément si l’ECC est actif et si Linux signale des erreurs. Conservez un relevé de référence daté. Si les erreurs corrigées se répètent, comparez les relevés sur la même période de comptage et suivez le diagnostic du fabricant.
