---
title: "Bestanden herstellen van een defecte USB-schijf met GNU ddrescue"
date: 2026-12-29
lastmod: 2026-12-29
toc: true
draft: false
description: "Herstel bestanden van een defecte USB-schijf onder Linux. Hervat het maken van een schijfkopie met GNU ddrescue en een kaartbestand en controleer de herstelde bestanden."
genre: ["Gegevensherstel", "Linux"]
tags: ["GNU ddrescue", "bestandsherstel van USB", "schijfkopieën maken", "PhotoRec"]
cover: "/img/cover/recover-failing-usb-drive-ddrescue.webp"
coverAlt: "Een USB-stick naast een draagbare schijf, met een blauw lichtspoor ertussen."
coverCaption: ""
---

Geeft je USB-schijf leesfouten terwijl Linux nog de verwachte capaciteit toont? Als de schijf verbonden blijft, **maak dan met GNU ddrescue een kopie van de volledige schijf**. Bewaar de schijfkopie (een kopie van het hele apparaat) en het kaartbestand (een overzicht van de voortgang van het kopiëren) op een andere fysieke schijf.

Hervat het kopiëren met het kaartbestand en herstel bestanden vanuit de schijfkopie. Stop en schakel een professionele gegevenshersteldienst in als je de bestanden beslist niet mag kwijtraken.

Bij de volgende oefening gebruik je een schijfkopie van 16 MiB met twee bekende bestanden. Je kopieert de eerste MiB, hervat het kopiëren met hetzelfde kaartbestand en vergelijkt de SHA-256-controlesommen van de herstelde bestanden met de oorspronkelijke waarden.

## Bepaal of je moet stoppen

**Stop en schakel een professionele gegevenshersteldienst in** als er geen reservekopie is en verlies van de bestanden onaanvaardbaar zou zijn. Doe hetzelfde als de stekker beschadigd is, de schijf ongewoon heet wordt, Linux de verkeerde capaciteit meldt of de verbinding herhaaldelijk wegvalt. Koppel de schijf los zodra het maken van de schijfkopie is gestopt. Sluit de schijf niet telkens opnieuw aan en vermijd herhaalde herstelpogingen.

Probeer een eerste kopieerronde als de USB-schijf verbonden blijft, de verwachte capaciteit meldt en je het risico op gegevensverlies aanvaardt. Laat het bronapparaat ontkoppeld in het bestandssysteem. Formatteer de defecte schijf niet, herstel het bestandssysteem niet en sla niets op de schijf op. Lees de [veiligheidsinstructies voor GNU ddrescue](https://www.gnu.org/software/ddrescue/manual/ddrescue_manual.html#Important-advice).

## Oefen met een tijdelijke schijfkopie

Open een terminal onder Debian of Ubuntu en installeer de benodigdheden voor de oefening met beheerdersrechten. Het pakket heet `gddrescue` en de opdracht om de schijfkopie te maken is `ddrescue`.

```bash
sudo apt install gddrescue dosfstools mtools
```

### Maak de bron aan en leg de controlesommen vast

Open een nieuwe shell voor de oefening. Nadat je de tijdelijke map hebt gemaakt, voer je alle opdrachten voor de oefening uit als gewone gebruiker. De opdrachten werken met gewone bestanden. Het FAT-bestandssysteem begint aan het begin van de schijfkopie. Daardoor heb je geen partitietabel nodig en hoef je de schijfkopie niet aan te koppelen.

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

### Kopieer de eerste MiB en hervat het kopiëren

De eerste opdracht beperkt de kopie tot **1 MiB**. Bij intacte testgegevens stopt de kopie daardoor op een voorspelbaar punt. De oefening veroorzaakt geen leesfouten.

```bash
ddrescue --no-scrape --size=1MiB source.img rescue.img rescue.map
ddrescuelog --show-status rescue.map
wc -c < rescue.img
```

De schijfkopie hoort 1.048.576 bytes groot te zijn. Het kaartbestand houdt bij welke delen ddrescue heeft gekopieerd. Gebruik **dezelfde invoer, uitvoer en hetzelfde kaartbestand** en verwijder de groottelimiet. Ddrescue slaat de delen over die al klaar zijn en kopieert de rest. Raadpleeg de [handleiding van GNU ddrescue](https://www.gnu.org/software/ddrescue/manual/ddrescue_manual.html#Algorithm).

```bash
ddrescue --no-scrape source.img rescue.img rescue.map
ddrescuelog --show-status rescue.map
wc -c < rescue.img
cmp source.img rescue.img
```

Als de schijfkopieën identiek zijn, is de grootte 16.777.216 bytes en geeft `cmp` geen uitvoer. Op een echte schijf kunnen sommige delen onleesbaar blijven. Voor een volledige kopie moet het totaal bij `rescued` in het kaartbestand overeenkomen met de brongrootte en moeten `non-tried`, `non-trimmed`, `non-scraped` en `bad-sector` allemaal nul zijn. Alleen het einde van een ronde geeft die zekerheid niet.

### Haal beide bestanden op en controleer ze

Lees de bestanden uit `rescue.img` en schrijf ze naar de aparte map `recovered`. Controleer daar de controlesommen aan de hand van de lijst die je voor de originele bestanden hebt gemaakt.

```bash
mcopy -i rescue.img ::REPORT.TXT recovered/REPORT.TXT
mcopy -i rescue.img ::SAMPLE.BIN recovered/SAMPLE.BIN
(cd recovered && sha256sum -c ../SHA256SUMS)
```

In de Engelstalige uitvoer horen beide regels te eindigen op `OK`. De controle mislukt als een controlesom afwijkt of een bestand ontbreekt. Open of test bij echt gegevensherstel zonder bekende controlesommen de herstelde bestanden op een goed werkende schijf. Een bestand kunnen openen biedt minder zekerheid dan een overeenkomende controlesom.

## Maak onder Linux een kopie van de defecte schijf

### Controleer bron en bestemming

Identificeer **het volledige USB-apparaat** aan de hand van het verbindingstype, het model, het serienummer indien beschikbaar en de grootte. Gebruik voor de schijfkopie de schijf zelf, bijvoorbeeld `/dev/sdb`. Ontkoppel alle aangekoppelde bronpartities via je bestandsbeheerder of met `umount`. Controleer daarna of er bij de bron en de bijbehorende partities geen aankoppelpunten meer staan.

```bash
lsblk -o NAME,SIZE,MODEL,SERIAL,TRAN,TYPE,MOUNTPOINTS
ls -l /dev/disk/by-id/
```

Gebruik **een andere fysieke schijf** met ruimte voor de volledige USB-capaciteit en de herstelde bestanden. Kies een bestandssysteem dat een schijfkopie van deze grootte ondersteunt. Vervang `/mnt/healthy` door het daadwerkelijke aankoppelpunt van de bestemming. Zoek de bron die `findmnt` meldt op in de apparaatstructuur van `lsblk`.

Als `findmnt` bijvoorbeeld `/dev/sdc1` meldt, controleer dan of `lsblk` deze partitie onder `/dev/sdc` vermeldt en of de defecte USB-schijf een ander apparaat is, zoals `/dev/sdb`. Stop als het aankoppelpunt ontbreekt of als je niet zeker weet of de bestemming op een andere fysieke schijf staat.

```bash
findmnt --mountpoint /mnt/healthy
df -h /mnt/healthy
```

Stel `source` in op de geverifieerde koppeling naar het volledige apparaat onder `/dev/disk/by-id/`, zonder partitieachtervoegsel. Kies voor `recovery` een locatie op de goed werkende schijf. Maak voor elk USB-apparaat een nieuwe map. Stop en controleer de paden als je de map niet kunt maken of niet zeker bent van de koppeling naar de bron.

```bash
source=/dev/disk/by-id/REPLACE_WITH_VERIFIED_USB_ID
recovery=/mnt/healthy/usb-recovery
lsblk -o NAME,SIZE,MODEL,SERIAL,TRAN,TYPE,MOUNTPOINTS -- "$source"
mkdir -- "$recovery"
```

### Voer de eerste kopieerronde uit

Controleer de volgorde van de argumenten voordat je de vraag om bevestiging beantwoordt. De bron komt eerst, daarna het bestand met de schijfkopie en als laatste het kaartbestand. Met `--no-scrape` slaat ddrescue de fase voor nauwkeurig lezen over, zodat het tijdens de eerste ronde minder moeite doet voor moeilijk leesbare gedeelten.

```bash
sudo ddrescue --ask --no-scrape "$source" "$recovery/usb.img" "$recovery/usb.map"
ddrescuelog --show-status "$recovery/usb.map"
```

Als je moet stoppen, druk je op **Ctrl+C**. Laat ddrescue het kaartbestand opslaan en stoppen. Controleer vóór het hervatten opnieuw om welk apparaat het gaat en of het is aangekoppeld. Voer dezelfde opdracht opnieuw uit met dezelfde schijfkopie en hetzelfde kaartbestand. Bewaar beide bestanden bij elkaar tijdens en na het herstel. Zie de [opties van GNU ddrescue](https://www.gnu.org/software/ddrescue/manual/ddrescue_manual.html#Invoking-ddrescue).

### Herstel bestanden vanuit de schijfkopie

Als je herstelprogramma het bestandssysteem in de schijfkopie kan lezen, probeer dan de bestanden te kopiëren met behoud van hun namen en mappen. Gebruik een programma dat de schijfkopie alleen-lezen opent. Werk met een extra kopie als je het bestandssysteem wilt proberen te repareren.

Als het bestandssysteem onleesbaar is, probeer dan **PhotoRec** op de schijfkopie. Installeer op Debian of Ubuntu het pakket `testdisk` om de opdracht `photorec` te krijgen. PhotoRec zoekt naar bestandssignaturen. De originele bestandsnamen en mapstructuur gaan daarbij meestal verloren.

```bash
mkdir -- "$recovery/photorec-output"
photorec "$recovery/usb.img"
```

Selecteer de juiste partitie in de schijfkopie en kies **Search** (Zoeken). Kies **Other** (Overige) voor FAT, exFAT of NTFS. Als PhotoRec bij een beschadigd bestandssysteem **Whole** (Gehele partitie) aanbiedt, kies je die optie om de geselecteerde partitie helemaal te doorzoeken.

Selecteer `photorec-output` op de goed werkende schijf. PhotoRec plaatst de herstelde bestanden in mappen met de naam `recup_dir.*`. Bekijk de [stapsgewijze handleiding voor PhotoRec](https://www.cgsecurity.org/wiki/PhotoRec_Step_By_Step) voor de keuzeschermen.

### Bepaal of je onleesbare delen nogmaals wilt proberen

Controleer de herstelde bestanden voordat je de USB-schijf opnieuw uitleest. Ontbreken er nog belangrijke bestanden en blijft de schijf stabiel, controleer dan om welk bronapparaat het gaat en of het is aangekoppeld voordat je één extra leesronde probeert. Deze opdracht staat ook de fase voor nauwkeurig lezen toe. Het aantal pogingen begrenst de looptijd niet.

```bash
sudo ddrescue --ask --retry-passes=1 "$source" "$recovery/usb.img" "$recovery/usb.map"
ddrescuelog --show-status "$recovery/usb.map"
```

Stop als de schijf de verbinding begint te verliezen, warm wordt of meer leesproblemen geeft. Als ddrescue meer gegevens terughaalt, haal je de bestanden opnieuw op naar een nieuwe uitvoermap, zodat de eerdere bestanden behouden blijven. Schakel professioneel gegevensherstel in als de ontbrekende bestanden de moeite waard zijn.

## Bewaar de gecontroleerde bestanden

Kopieer de herstelde bestanden die je hebt gecontroleerd naar een andere goed werkende opslaglocatie. Bewaar de schijfkopie en het kaartbestand samen totdat je de benodigde bestanden hebt gecontroleerd. Raadpleeg het [overzicht van hulpmiddelen voor gegevensherstel](/articles/best-data-recovery-tools-recover-lost-files/) voor andere platforms en herstelsituaties.
