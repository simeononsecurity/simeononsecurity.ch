---
title: "So laden Sie eine saubere Windows-ISO herunter und installieren sie von Grund auf neu"
date: 2023-02-20
lastmod: 2027-01-01
toc: true
draft: false
description: "In dieser Schritt-für-Schritt-Anleitung erfahren Sie, wie Sie eine saubere Windows-ISO-Datei herunterladen und Windows von Grund auf installieren."
tags: ["Windows 10", "Fenster 11", "ISO-Datei", "Saubere Installation", "Werkzeug zur Medienerstellung", "Bootfähiger USB", "Installationsmedien", "BIOS", "UEFI-Firmware", "Benutzerdefinierte Installation", "Produktschlüssel", "64-Bit-System", "32-Bit-System", "Rufus", "ImgBurn", "CDBurnerXP", "HashCalc", "MD5 & SHA Prüfsummen-Dienstprogramm", "Systemtyp"]
cover: "/img/cover/A_cartoon_image_of_a_person_holding_a_USB_stick.webp"
coverAlt: "Ein Cartoon-Bild einer Person, die einen USB-Stick mit einem Windows-Logo und einem Häkchen in der Hand hält und vor einem Computerbildschirm mit einem Windows-Logo steht."
coverCaption: ""
---

**So laden Sie eine saubere Windows 10- oder 11-ISO herunter und installieren Windows von Grund auf neu**

Wenn Sie planen, Windows auf einem neuen Computer zu installieren, oder wenn Sie eine saubere Installation durchführen möchten, um Probleme zu beseitigen, ist der Download einer sauberen Windows-ISO-Datei ein wichtiger erster Schritt. In diesem Artikel beschreiben wir die Schritte zum Herunterladen einer sauberen Windows 10- oder 11-ISO und führen Sie durch den Installationsprozess.

## Teil 1: Herunterladen einer sauberen Windows-ISO-Datei

### Schritt 1: Überprüfen Sie Ihren Systemtyp

Der erste Schritt zum Herunterladen einer sauberen Windows-ISO-Datei ist die Überprüfung Ihres Systemtyps. Sie müssen wissen, ob Sie ein 32-Bit- oder ein 64-Bit-System haben, denn davon hängt ab, welche ISO-Datei Sie herunterladen müssen.

Gehen Sie folgendermaßen vor, um Ihren Systemtyp unter Windows 10 zu überprüfen:

1. Öffnen Sie das Startmenü und klicken Sie auf "Einstellungen".
2. Klicken Sie auf "System".
3. Klicken Sie auf "Info".
4. Prüfen Sie unter "Gerätespezifikationen" den Eintrag "Systemtyp".

Wenn Sie ein 32-Bit-System haben, müssen Sie die 32-Bit-Version von Windows herunterladen. Wenn Sie ein 64-Bit-System haben, können Sie entweder die 32-Bit- oder die 64-Bit-Version herunterladen, wir empfehlen jedoch die 64-Bit-Version, um eine bessere Leistung zu erzielen.

### Schritt 2: Laden Sie das Tool zur Medienerstellung herunter.

Um eine saubere Windows-ISO herunterzuladen, verwenden wir das Media Creation Tool von Microsoft. Sie können es direkt von der Microsoft-Website herunterladen, indem Sie die folgenden Schritte ausführen:

1. Gehen Sie auf die Seite [Microsoft Windows 10 download page](https://www.microsoft.com/en-us/software-download/windows10)
2. Scrollen Sie nach unten zum Abschnitt "Windows 10-Installationsmedien erstellen" und klicken Sie auf "Tool jetzt herunterladen".
3. Speichern Sie die Datei auf Ihrem Computer.

Wenn Sie Windows 11 herunterladen möchten, ist der Vorgang ähnlich. Sie können das Tool zur Erstellung von Installationsmedien von der folgenden Website herunterladen [Microsoft Windows 11 download page](https://www.microsoft.com/en-us/software-download/windows11) und befolgen Sie die gleichen Schritte.

### Schritt 3: Führen Sie das Tool zur Medienerstellung aus.

Sobald Sie das Media Creation Tool heruntergeladen haben, führen Sie es auf Ihrem Computer aus. Sie werden gefragt, ob Sie Ihren aktuellen PC aktualisieren oder ein Installationsmedium erstellen möchten. Wählen Sie die Option "Installationsmedien erstellen" und klicken Sie auf "Weiter".

### Schritt 4: Wählen Sie Ihre Sprache, Edition und Architektur

Im nächsten Schritt wählen Sie Ihre Sprache, Edition und Architektur. Sie können die Sprachoption auf Ihrer aktuellen Sprache belassen oder eine andere Sprache wählen, wenn Sie dies wünschen.

Als Edition wählen Sie die Version von Windows, die Sie installieren möchten. Sie haben die Wahl zwischen Windows 10 Home und Windows 10 Pro, oder Windows 11 Home und Windows 11 Pro.

Wählen Sie als Architektur den Systemtyp aus, den Sie in Schritt 1 festgelegt haben. Wenn Sie ein 64-Bit-System haben, empfehlen wir Ihnen, die 64-Bit-Version auszuwählen, um eine bessere Leistung zu erzielen.

### Schritt 5: Wählen Sie Ihren Medientyp

Im nächsten Schritt wählen Sie den Medientyp aus. Sie können entweder ein bootfähiges USB-Laufwerk erstellen oder eine ISO-Datei herunterladen.

Wenn Sie sich für die Erstellung eines bootfähigen USB-Laufwerks entscheiden, benötigen Sie ein USB-Laufwerk mit mindestens 8 GB Speicherplatz. Das Media Creation Tool formatiert das Laufwerk automatisch und kopiert die erforderlichen Dateien.

Wenn Sie sich für den Download einer ISO-Datei entscheiden, lädt das Medienerstellungs-Tool die Datei herunter und speichert sie auf Ihrem Computer. Sie können dann ein Tool eines Drittanbieters verwenden, um ein bootfähiges USB-Laufwerk zu erstellen oder die ISO-Datei auf eine DVD zu brennen.

### Schritt 6: Herunterladen der ISO-Datei

Wenn Sie sich für den Download einer ISO-Datei entschieden haben, beginnt das Media Creation Tool mit dem Herunterladen der Datei. Dies kann je nach Geschwindigkeit Ihrer Internetverbindung einige Zeit in Anspruch nehmen.

Sobald der Download abgeschlossen ist, prüft das Tool die Datei, um sicherzustellen, dass es sich um eine saubere ISO-Datei handelt.

### Schritt 7: Überprüfen der ISO-Datei

Die Überprüfung der ISO-Datei ist ein wichtiger Schritt, um sicherzustellen, dass die heruntergeladene Datei sauber ist und nicht verändert wurde. Um die Datei zu überprüfen, können Sie ein Tool wie [HashCalc](https://www.slavasoft.com/hashcalc/) oder [MD5 & SHA Checksum Utility](https://raylin.wordpress.com/downloads/md5-sha-1-checksum-utility/).

Sobald Sie das Verifizierungstool heruntergeladen und installiert haben, öffnen Sie es und wählen Sie die heruntergeladene ISO-Datei aus. Das Tool berechnet den Hash-Wert der Datei und vergleicht ihn mit dem von Microsoft auf der Windows-Download-Seite angegebenen Hash-Wert. Wenn die Hash-Werte übereinstimmen, ist die ISO-Datei sauber und kann zur Installation von Windows verwendet werden.

## Teil 2: Installieren von Windows aus einer sauberen ISO-Datei

Sobald Sie eine saubere Windows-ISO-Datei haben, können Sie diese verwenden, um Windows auf Ihrem Computer zu installieren. Gehen Sie dazu wie folgt vor:

### Schritt 1: Installationsmedium erstellen

Bevor Sie Windows aus der ISO-Datei installieren können, müssen Sie ein Installationsmedium erstellen. Dazu können Sie ein bootfähiges USB-Laufwerk oder eine DVD verwenden.

Um ein bootfähiges USB-Laufwerk zu erstellen, können Sie ein Tool wie [Rufus](https://rufus.ie/) oder [Windows USB/DVD Download Tool](https://www.microsoft.com/en-us/download/windows-usb-dvd-download-tool). Schließen Sie einfach das USB-Laufwerk an, öffnen Sie das Tool, und folgen Sie den Anweisungen, um das bootfähige Laufwerk zu erstellen.

Wenn Sie lieber eine DVD verwenden möchten, können Sie ein Tool wie [ImgBurn](https://www.imgburn.com/) oder [CDBurnerXP](https://cdburnerxp.se/en/home). Legen Sie die DVD ein, öffnen Sie das Programm und folgen Sie den Anweisungen, um die ISO-Datei auf die DVD zu brennen.

### Schritt 2: Booten vom Installationsmedium

Nachdem Sie das Installationsmedium erstellt haben, müssen Sie Ihren Computer von diesem Medium booten. Dazu müssen Sie möglicherweise die Startreihenfolge im BIOS oder in der UEFI-Firmware Ihres Computers ändern.

Um das BIOS oder die UEFI-Firmware aufzurufen, starten Sie Ihren Computer neu und drücken Sie die Taste, die auf dem Bildschirm erscheint. Dies ist normalerweise F2, F10 oder Entf. Sobald Sie sich im BIOS oder in der UEFI-Firmware befinden, suchen Sie das Menü "Booten" und ändern Sie die Boot-Reihenfolge so, dass Ihr Installationsmedium ganz oben in der Liste steht.

### Schritt 3: Windows installieren

Sobald Ihr Computer von dem Installationsmedium gebootet hat, wird der Windows-Setup-Bildschirm angezeigt. Folgen Sie den Anweisungen, um Windows auf Ihrem Computer zu installieren.

Sie werden aufgefordert, Ihre Sprache, die Zeitzone und das Tastaturlayout auszuwählen. Anschließend werden Sie aufgefordert, Ihren Product Key einzugeben. Wenn Sie keinen Product Key haben, können Sie die Option "Ich habe keinen Product Key" wählen und mit der Installation fortfahren. Sie können Windows später aktivieren, sobald es installiert ist.

Als Nächstes werden Sie aufgefordert, die Art der Installation auszuwählen. Wählen Sie die Option "Benutzerdefiniert", um eine saubere Installation durchzuführen.

Sie werden dann aufgefordert, die Partition auszuwählen, auf der Sie Windows installieren möchten. Wenn Sie Windows auf einem neuen Computer oder einem Computer mit einer leeren Festplatte installieren, wird nicht zugewiesener Speicherplatz angezeigt. Wählen Sie den nicht zugewiesenen Speicherplatz aus und klicken Sie auf "Weiter", um eine neue Partition zu erstellen und Windows zu installieren.

Sobald die Installation abgeschlossen ist, wird Windows neu gestartet, und Sie werden aufgefordert, Ihr Benutzerkonto einzurichten.

## Aktuelle Prüfungen für eine saubere Installation

Microsoft veröffentlicht aktuelle Downloadoptionen für Windows 11 auf der [Softwaredownloadseite für Windows 11](https://www.microsoft.com/en-us/software-download/windows11). Am 10. Oktober 2026 listet die Seite das Windows 11 2026 Update, Version 26H2. Auf der [Windows-10-ISO-Seite](https://www.microsoft.com/en-us/software-download/windows10iso) stehen weiterhin Medien für Windows 10 22H2 bereit.

Der Support für Windows 10 endete am 14. Oktober 2025. Microsoft stellt dafür keine kostenlosen Funktionsupdates oder Sicherheitskorrekturen mehr bereit. Wählen Sie Windows 11 für eine neue Installation, wenn die Hardware die Anforderungen erfüllt. Nutzen Sie Windows 10 bei einem konkreten Kompatibilitätsbedarf und lesen Sie Microsofts [Hinweise zum Supportende von Windows 10](https://support.microsoft.com/en-us/windows/deployment/updates-lifecycle/windows-10-support-has-ended-on-october-14-2025) sowie die Option Consumer Extended Security Updates (ESU).

| Prüfung | Windows 10 | Windows 11 |
|---|---|---|
| Architektur | 32- oder 64-Bit-Medien passend zur CPU | 64-Bit-CPU erforderlich |
| Firmware | Anforderungen des Geräteherstellers prüfen | UEFI- und Secure-Boot-fähig |
| Vertrauenswürdige Hardware | Windows-10-Anforderungen unterscheiden sich je Gerät | TPM 2.0 erforderlich |
| Support am 10. Oktober 2026 | Beendet, begrenzte ESU-Optionen | Aktuelle Release-Seite nennt Version 26H2 |

Prüfen Sie diese Punkte, bevor Sie das Laufwerk löschen:

1. Sichern Sie Dateien, Browserexporte, Wiederherstellungsschlüssel und Anwendungslizenzen. Bei einer benutzerdefinierten Installation bleibt das alte Windows nicht erhalten, wenn Sie dessen Partitionen löschen.
2. Bestätigen Sie das Ziellaufwerk und notieren Sie seine Größe. Trennen Sie andere Laufwerke nach Möglichkeit, damit Sie nicht versehentlich das falsche auswählen.
3. Prüfen Sie für Windows 11 UEFI-Firmware, Secure-Boot-Unterstützung, TPM 2.0, mindestens 4 GB Arbeitsspeicher und mindestens 64 GB Speicherplatz. Siehe Microsofts [Windows-11-Anforderungen](https://learn.microsoft.com/en-us/windows/whats-new/windows-11-requirements).
4. Erstellen Sie den USB-Installer mit offiziellen Microsoft-Medien. Downloadspiegel von Drittanbietern schaffen ein zusätzliches Problem für die Quellenintegrität.
5. Vergleichen Sie bei einem direkt heruntergeladenen ISO den SHA-256-Wert mit einem vertrauenswürdigen Wert desselben Herausgebers. Führen Sie dies in PowerShell aus:

```powershell
Get-FileHash .\Win.iso -Algorithm SHA256
```

Microsofts ISO-Seiten zeigen SHA-256-Werte, nachdem Sie Edition und Sprache ausgewählt haben. Vergleichen Sie den Wert für die genaue Architektur, Sprache und Version Ihres Downloads. Ein Hash belegt die Übereinstimmung mit der veröffentlichten Datei. Ohne vertrauenswürdigen Herausgeberwert belegt er nicht die Echtheit.

Installieren Sie nach der Einrichtung Firmware- und Netzwerktreiber des Geräteherstellers, führen Sie Windows Update aus, bis keine weiteren Updates erscheinen, prüfen Sie, ob Microsoft Defender aktiv ist, und aktivieren Sie BitLocker, wenn Edition und Hardware dies unterstützen. Bewahren Sie den Wiederherstellungsschlüssel getrennt und geschützt auf. Microsoft beschreibt Neuinstallation und Wiederherstellung auch unter [Windows mit Installationsmedien neu installieren](https://support.microsoft.com/en-us/windows/deployment/install-upgrade/reinstall-windows-with-the-installation-media).

### UEFI, Secure Boot und TPM prüfen

Führen Sie in einer vorhandenen Windows-Installation `msinfo32` aus. Prüfen Sie, ob `BIOS Mode` (BIOS-Modus) `UEFI` und `Secure Boot State` (Secure-Boot-Status) `On` (Ein) anzeigt. Führen Sie `tpm.msc` aus und bestätigen Sie, dass der Sicherheitsprozessor Spezifikationsversion 2.0 meldet. Microsoft nennt UEFI, Secure-Boot-Fähigkeit und TPM 2.0 als Mindestanforderungen für Windows 11.

Um die Zertifikataktualisierung separat zu bestätigen, [prüfen Sie die Secure-Boot-Zertifikate von Windows 11 aus dem Jahr 2023 (auf Englisch)](https://simeononsecurity.com/articles/windows-11-secure-boot-2023-certificates/) in Windows-Sicherheit oder in der Ereignisanzeige.

Wenn die Firmware den Legacy- oder CSM-Modus verwendet, ändern Sie die Einstellung nicht ohne Sicherung. Eine Änderung kann den Start der vorhandenen Installation verhindern. Wählen Sie für eine saubere Windows-11-Installation im Startmenü den USB-Eintrag, der mit `UEFI:` beginnt. Wenn die Einrichtung Secure Boot vorübergehend deaktivieren muss, folgen Sie den Anweisungen des Geräteherstellers und aktivieren Sie Secure Boot danach wieder.

### Installationsweg auswählen

Die Windows-11-Downloadseite bietet Installation Assistant, Media Creation Tool und ein x64-ISO mit mehreren Editionen. Wählen Sie das Media Creation Tool für einen einfachen USB-Installer. Wählen Sie das ISO, wenn Sie die Datei speichern, mit Rufus Medien erstellen oder eine Kopie für eine virtuelle Maschine behalten möchten. Produktschlüssel oder digitale Lizenz wählen die passende Edition aus dem ISO mit mehreren Editionen.

Die Windows-10-Seite bietet ein Media Creation Tool und eine direkte ISO-Seite. Das Media Creation Tool für Windows 11 erstellt x64-Medien, keine Arm64-Medien. Nutzen Sie für ein kompatibles Arm-Gerät die Arm64-Downloadoption auf Microsofts Windows-11-Seite.

Wenn Rufus oder ein anderes USB-Schreibprogramm nach dem Partitionsschema fragt, wählen Sie GPT und UEFI für ein modernes Windows-11-System. Bestätigen Sie vor dem Start das USB-Ziel. Der Schreibvorgang löscht das ausgewählte USB-Laufwerk.

### Aktivierung und passende Edition

Für die Windows-Aktivierung benötigen Sie eine digitale Lizenz oder einen 25-stelligen Produktschlüssel. Wählen Sie bei einer Neuinstallation auf einem Gerät mit digitaler Lizenz `I don't have a product key` (Ich habe keinen Product Key). Installieren Sie dieselbe Edition wie die vorhandene Lizenz, etwa Home oder Pro. Eine andere Edition benötigt eine eigene gültige Lizenz oder einen Produktschlüssel. Prüfen Sie die Aktivierung nach der Einrichtung unter `Settings > System > Activation` in Windows 11 oder `Settings > Update & Security > Activation` in Windows 10. Siehe Microsofts Anleitung [Windows aktivieren](https://support.microsoft.com/en-us/windows/activation/activate-windows).

Windows 11 Home und Windows 11 Pro für die private Nutzung benötigen bei der Ersteinrichtung Internetzugang und ein Microsoft-Konto. Bereiten Sie den Kontozugriff vor. Ein neues Gerät ohne digitale Lizenz benötigt einen gültigen Produktschlüssel oder eine Lizenz, die nach der Installation erworben wird.

### Ersten Start absichern

Führen Sie diese Prüfungen durch, bevor Sie normale Anwendungen installieren:

1. Führen Sie Windows Update aus, starten Sie neu und prüfen Sie erneut, bis keine weiteren Updates erscheinen.
2. Installieren Sie Firmware-, Chipsatz-, Speicher-, Grafik- und Netzwerktreiber des Computer- oder Mainboardherstellers.
3. Öffnen Sie Windows Security. Prüfen Sie Virus & threat protection, Firewall & network protection und App & browser control. Lesen Sie Microsofts [Hinweise zur Gerätesicherheit](https://support.microsoft.com/en-us/windows/security/windows-security/device-security-in-the-windows-security-app).
4. Prüfen Sie unter Device security den Status von Secure Boot und des Sicherheitsprozessors. Aktivieren Sie Memory integrity erst, nachdem Sie inkompatible Treiber geprüft haben.
5. Aktivieren Sie Device Encryption oder BitLocker, wenn Edition und Hardware dies unterstützen. Device Encryption gibt es in mehr Editionen, darunter auf manchen Windows-Home-Geräten. BitLocker Drive Encryption ist in Pro, Enterprise und Education verfügbar. Speichern Sie den Wiederherstellungsschlüssel außerhalb des Computers und prüfen Sie seinen Speicherort anhand von Microsofts [Hinweisen zum BitLocker-Wiederherstellungsschlüssel](https://support.microsoft.com/en-us/windows/security/encryption/find-your-bitlocker-recovery-key).
6. Verwenden Sie für die tägliche Arbeit ein Standardkonto, wenn das Gerät getrennten Administratorzugriff unterstützt. Behalten Sie Administratorzugriff für Softwareinstallationen und Systemänderungen.
7. Installieren Sie Anwendungen aus Quellen des Herstellers oder von Microsoft. Entfernen Sie ungenutzte Herstellerprogramme und Browsererweiterungen. Aktivieren Sie verfügbare Updatefunktionen in Anwendungen.

Lesen Sie bei verwalteten Geräten Microsofts [Windows-Sicherheitsdokumentation](https://learn.microsoft.com/en-us/windows/security/) und wenden Sie eine passende Sicherheitsbaseline erst nach Tests mit den Geschäftsanwendungen an.

## Häufige Probleme

| Problem | Maßnahme |
|---|---|
| USB wird nicht angezeigt | Öffnen Sie das einmalige Startmenü, wählen Sie den USB-Eintrag mit `UEFI:` am Anfang und lesen Sie die Firmwarehinweise des Herstellers. |
| Windows 11 lehnt das Gerät ab | Prüfen Sie CPU, UEFI-Modus, Secure Boot, TPM 2.0, Arbeitsspeicher und Speicherplatz. Umgehen Sie Anforderungen nicht bei einem Gerät, das Microsoft-Support und Updateberechtigung benötigt. |
| Aktivierung schlägt fehl | Stellen Sie eine Internetverbindung her, melden Sie sich mit dem mit der digitalen Lizenz verknüpften Konto an und bestätigen Sie, dass installierte Edition und Lizenz übereinstimmen. |
| SHA-256-Werte unterscheiden sich | Verwenden Sie das ISO nicht. Laden Sie es erneut von Microsofts ISO-Seite herunter und vergleichen Sie den Wert für Sprache, Architektur und Version. |
| Nach der Einrichtung gibt es kein Netzwerk | Laden Sie den Netzwerktreiber des Computer- oder Mainboardherstellers auf einem anderen Gerät herunter und installieren Sie ihn von einem Wechselmedium. |

## Schlussfolgerung

Eine saubere Windows-ISO herunterzuladen und Windows von Grund auf neu zu installieren, wirkt vielleicht aufwendig, ist aber ein klarer Ablauf. Mit den Schritten in dieser Anleitung erhalten Sie eine saubere Windows-Installation, ein aktiviertes System und einen sichereren ersten Start. Verwenden Sie offizielle Microsoft-Medien, stimmen Sie Lizenz und Edition aufeinander ab, prüfen Sie das ISO und sichern Sie den Wiederherstellungsschlüssel, bevor Sie das Laufwerk löschen.
