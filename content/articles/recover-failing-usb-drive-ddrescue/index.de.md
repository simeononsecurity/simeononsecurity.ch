---
title: "Dateien von einem fehlerhaften USB-Laufwerk mit GNU ddrescue retten"
date: 2026-12-29
lastmod: 2026-12-29
toc: true
draft: false
description: "Rette unter Linux Dateien von einem fehlerhaften USB-Laufwerk. Setze die Abbilderstellung mit GNU ddrescue und einer Mapdatei fort und prüfe die geretteten Dateien."
genre: ["Datenrettung", "Linux"]
tags: ["GNU ddrescue", "USB-Dateirettung", "Datenträgerabbilder", "PhotoRec"]
cover: "/img/cover/recover-failing-usb-drive-ddrescue.webp"
coverAlt: "Ein USB-Stick neben einem tragbaren Laufwerk, dazwischen eine blaue Lichtspur."
coverCaption: ""
---

Meldet dein USB-Laufwerk Lesefehler, obwohl Linux weiterhin die erwartete Kapazität anzeigt? Wenn das Laufwerk verbunden bleibt, **erstelle mit GNU ddrescue ein Abbild des gesamten Laufwerks**. Speichere das Abbild (eine Kopie des gesamten Geräts) und die Mapdatei (ein Protokoll des Kopierfortschritts) auf einem anderen physischen Laufwerk.

Setze den Kopiervorgang mit der Mapdatei fort und rette die Dateien aus dem Abbild. Wenn du dir den Verlust der Dateien nicht leisten kannst, brich ab und wende dich an einen professionellen Datenrettungsdienst.

In der folgenden Übung arbeitest du mit einem 16 MiB großen Abbild und zwei bekannten Dateien. Du kopierst das erste MiB, setzt den Vorgang mit derselben Mapdatei fort und prüfst die geretteten Dateien anhand ihrer ursprünglichen SHA-256-Prüfsummen.

## Entscheide, ob du abbrechen solltest

**Brich ab und wende dich an einen professionellen Datenrettungsdienst**, wenn die Dateien ungesichert sind und du dir ihren Verlust nicht leisten kannst. Das gilt auch, wenn der Stecker beschädigt ist, das Laufwerk ungewöhnlich heiß wird, Linux eine falsche Kapazität meldet oder das Gerät wiederholt die Verbindung verliert. Ziehe das Laufwerk ab, sobald die Abbilderstellung beendet ist. Vermeide wiederholtes Anschließen und Reparaturversuche.

Versuche einen ersten Kopierdurchlauf, wenn das USB-Laufwerk verbunden bleibt, die erwartete Kapazität meldet und du das Risiko eines Datenverlusts akzeptierst. Lass den Quelldatenträger ausgehängt. Formatiere das fehlerhafte Laufwerk nicht, repariere das Dateisystem nicht und speichere nichts darauf. Beachte die [Sicherheitshinweise zu GNU ddrescue](https://www.gnu.org/software/ddrescue/manual/ddrescue_manual.html#Important-advice).

## Übe mit einem entbehrlichen Abbild

Öffne unter Debian oder Ubuntu ein Terminal und installiere die Werkzeuge für die Übung mit Administratorrechten. Das Paket heißt `gddrescue`. Der Befehl zum Erstellen des Abbilds lautet `ddrescue`.

```bash
sudo apt install gddrescue dosfstools mtools
```

### Erstelle die Quelle und erfasse die Prüfsummen

Öffne für die Übung eine neue Shell. Nach dem Anlegen des temporären Verzeichnisses führst du alle Übungsbefehle mit deinem normalen Benutzerkonto aus. Die Befehle arbeiten mit gewöhnlichen Dateien. Das FAT-Dateisystem beginnt direkt am Anfang des Abbilds. Eine Partitionstabelle und ein Einhängen des Abbilds sind deshalb überflüssig.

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

### Kopiere das erste MiB und setze den Vorgang fort

Der erste Befehl begrenzt den Kopiervorgang auf **1 MiB**. Bei den intakten Testdaten endet der Lauf daher an einer vorhersehbaren Stelle. Die Übung verursacht keine Lesefehler.

```bash
ddrescue --no-scrape --size=1MiB source.img rescue.img rescue.map
ddrescuelog --show-status rescue.map
wc -c < rescue.img
```

Das Abbild sollte 1.048.576 Byte groß sein. Die Mapdatei hält fest, welche Bereiche ddrescue kopiert hat. Behalte **dieselbe Eingabe, Ausgabe und Mapdatei** bei und entferne die Größenbegrenzung. Ddrescue überspringt die fertigen Bereiche und kopiert den Rest. Details findest du im [Handbuch zu GNU ddrescue](https://www.gnu.org/software/ddrescue/manual/ddrescue_manual.html#Algorithm).

```bash
ddrescue --no-scrape source.img rescue.img rescue.map
ddrescuelog --show-status rescue.map
wc -c < rescue.img
cmp source.img rescue.img
```

Wenn die Abbilder übereinstimmen, ist das Abbild 16.777.216 Byte groß und `cmp` gibt nichts aus. Bei einem echten Laufwerk können Bereiche unlesbar bleiben. Für ein vollständiges Abbild muss der Wert `rescued` in der Mapdatei der Größe der Quelle entsprechen. Die Werte für `non-tried`, `non-trimmed`, `non-scraped` und `bad-sector` müssen alle bei null liegen. Das Ende eines Durchlaufs reicht als Nachweis nicht aus.

### Extrahiere und prüfe beide Dateien

Lies die Dateien aus `rescue.img` und schreibe sie in das separate Verzeichnis `recovered`. Gleiche dort die Prüfsummen mit der Liste für die Originaldateien ab.

```bash
mcopy -i rescue.img ::REPORT.TXT recovered/REPORT.TXT
mcopy -i rescue.img ::SAMPLE.BIN recovered/SAMPLE.BIN
(cd recovered && sha256sum -c ../SHA256SUMS)
```

In der englischen Terminalausgabe sollten beide Zeilen mit `OK` enden. Bei einer abweichenden Prüfsumme oder einer fehlenden Datei schlägt die Prüfung fehl. Wenn bei einer echten Datenrettung keine vorherigen Prüfsummen vorliegen, öffne oder teste die geretteten Dateien auf einem intakten Datenträger. Das erfolgreiche Öffnen bietet weniger Gewissheit als eine übereinstimmende Prüfsumme.

## Erstelle unter Linux ein Abbild des fehlerhaften Laufwerks

### Prüfe Quelle und Ziel

Identifiziere das **gesamte USB-Gerät** anhand der Anschlussart, des Modells, der Seriennummer, sofern vorhanden, und der Größe. Verwende für das Abbild den Eintrag für das Laufwerk, zum Beispiel `/dev/sdb`. Hänge alle eingehängten Partitionen der Quelle über die Dateiverwaltung oder mit `umount` aus. Prüfe, dass für den Quelldatenträger und seine Partitionen keine Einhängepunkte angezeigt werden.

```bash
lsblk -o NAME,SIZE,MODEL,SERIAL,TRAN,TYPE,MOUNTPOINTS
ls -l /dev/disk/by-id/
```

Verwende **einen anderen physischen Datenträger** mit Platz für die gesamte Kapazität des USB-Laufwerks und für die geretteten Dateien. Wähle ein Dateisystem, das eine Abbilddatei dieser Größe unterstützt. Ersetze `/mnt/healthy` durch den tatsächlichen Einhängepunkt des Ziels. Ordne die von `findmnt` angezeigte Quelle dem Gerätebaum aus `lsblk` zu.

Wenn `findmnt` zum Beispiel `/dev/sdc1` meldet, prüfe, ob `lsblk` diese Partition unter `/dev/sdc` anzeigt und das fehlerhafte USB-Laufwerk ein anderes Gerät ist, etwa `/dev/sdb`. Brich ab, wenn der Einhängepunkt fehlt oder du nicht sicher feststellen kannst, dass das Ziel auf einem anderen physischen Laufwerk liegt.

```bash
findmnt --mountpoint /mnt/healthy
df -h /mnt/healthy
```

Setze `source` auf den geprüften Link zum gesamten Gerät unter `/dev/disk/by-id/`, ohne Partitionssuffix. Lege `recovery` auf dem intakten Laufwerk fest. Erstelle für jedes USB-Gerät ein neues Verzeichnis. Wenn sich das Verzeichnis nicht erstellen lässt oder der Link zur Quelle unklar ist, brich ab und prüfe die Pfade.

```bash
source=/dev/disk/by-id/REPLACE_WITH_VERIFIED_USB_ID
recovery=/mnt/healthy/usb-recovery
lsblk -o NAME,SIZE,MODEL,SERIAL,TRAN,TYPE,MOUNTPOINTS -- "$source"
mkdir -- "$recovery"
```

### Führe den ersten Kopierdurchlauf aus

Prüfe die Reihenfolge der Argumente, bevor du die Abfrage bestätigst. Zuerst kommt die Quelle, dann die Abbilddatei und zuletzt die Mapdatei. `--no-scrape` überspringt die Phase der detaillierten Leseversuche, damit ddrescue im ersten Durchlauf weniger Aufwand für schwer lesbare Bereiche betreibt.

```bash
sudo ddrescue --ask --no-scrape "$source" "$recovery/usb.img" "$recovery/usb.map"
ddrescuelog --show-status "$recovery/usb.map"
```

Wenn du abbrechen musst, drücke **Ctrl+C** und warte, bis ddrescue die Mapdatei gespeichert und sich beendet hat. Prüfe vor dem Fortsetzen erneut die Geräteidentität und den Einhängestatus. Führe denselben Befehl mit demselben Abbild und derselben Mapdatei erneut aus. Bewahre beide Dateien während und nach der Rettung zusammen auf. Siehe die [Optionen von GNU ddrescue](https://www.gnu.org/software/ddrescue/manual/ddrescue_manual.html#Invoking-ddrescue).

### Rette die Dateien aus dem Abbild

Wenn dein Datenrettungswerkzeug das Dateisystem im Abbild lesen kann, versuche, die Dateien mit ihren Namen und Ordnern zu kopieren. Verwende ein Werkzeug, das das Abbild schreibgeschützt öffnet. Arbeite mit einer Kopie des Abbilds, wenn du das Dateisystem zu reparieren versuchst.

Wenn das Dateisystem unlesbar ist, versuche es mit **PhotoRec** auf dem Abbild. Installiere unter Debian oder Ubuntu das Paket `testdisk`, um den Befehl `photorec` zu erhalten. PhotoRec sucht nach Dateisignaturen. Die ursprünglichen Dateinamen und die Verzeichnisstruktur gehen dabei meist verloren.

```bash
mkdir -- "$recovery/photorec-output"
photorec "$recovery/usb.img"
```

Wähle die relevante Partition im Abbild und dann **Search** (Suchen). Wähle **Other** (Andere) für FAT, exFAT oder NTFS. Wenn PhotoRec für ein beschädigtes Dateisystem **Whole** (Gesamte Partition) anbietet, wähle diese Option, um die ausgewählte Partition vollständig zu durchsuchen.

Wähle `photorec-output` auf dem intakten Laufwerk. PhotoRec speichert die geretteten Dateien in Ordnern namens `recup_dir.*`. Die [Schritt-für-Schritt-Anleitung zu PhotoRec](https://www.cgsecurity.org/wiki/PhotoRec_Step_By_Step) zeigt dir die Auswahlmenüs.

### Entscheide, ob sich ein erneuter Leseversuch lohnt

Prüfe die geretteten Dateien, bevor du erneut auf das USB-Laufwerk zugreifst. Wenn wichtige Dateien noch fehlen und das Laufwerk stabil bleibt, prüfe die Identität und den Einhängestatus des Quelldatenträgers vor einem erneuten Durchlauf. Dieser Befehl erlaubt auch die detaillierten Leseversuche. Die Zahl der Wiederholungen begrenzt die Laufzeit nicht.

```bash
sudo ddrescue --ask --retry-passes=1 "$source" "$recovery/usb.img" "$recovery/usb.map"
ddrescuelog --show-status "$recovery/usb.map"
```

Brich ab, wenn das Laufwerk die Verbindung verliert, sich erhitzt oder die Leseprobleme zunehmen. Wenn ddrescue weitere Daten rettet, wiederhole die Extraktion in einem neuen Ausgabeverzeichnis, damit die bisherigen Dateien erhalten bleiben. Wende dich an einen professionellen Datenrettungsdienst, wenn die fehlenden Dateien den Aufwand rechtfertigen.

## Bewahre die geprüften Dateien auf

Kopiere die geprüften geretteten Dateien an einen anderen intakten Speicherort. Bewahre das Abbild und die Mapdatei zusammen auf, bis du die benötigten Dateien geprüft hast. Für weitere Plattformen und Rettungsfälle siehe die [Übersicht über Werkzeuge zur Datenrettung](/articles/best-data-recovery-tools-recover-lost-files/).
