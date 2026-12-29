---
title: "Cum recuperezi fișiere de pe o unitate USB defectă cu GNU ddrescue"
date: 2026-12-29
lastmod: 2026-12-29
toc: true
draft: false
description: "Recuperează fișiere de pe o unitate USB defectă în Linux. Reia crearea imaginii cu GNU ddrescue folosind un fișier de hartă și verifică fișierele recuperate."
genre: ["Recuperarea datelor", "Linux"]
tags: ["GNU ddrescue", "recuperare fișiere de pe USB", "crearea imaginilor de disc", "PhotoRec"]
cover: "/img/cover/recover-failing-usb-drive-ddrescue.webp"
coverAlt: "Un stick USB lângă o unitate portabilă, cu o dâră de lumină albastră între ele."
coverCaption: ""
---

Unitatea ta USB dă erori la citire, deși Linux încă afișează capacitatea așteptată? Dacă unitatea rămâne conectată, **creează o imagine a întregii unități cu GNU ddrescue**. Salvează imaginea de disc (o copie a întregului dispozitiv) și fișierul de hartă (o evidență a progresului copierii) pe o altă unitate fizică.

Reia copierea cu fișierul de hartă și recuperează fișierele din imagine. Dacă pierderea fișierelor ar fi inacceptabilă, oprește-te și apelează la un serviciu profesionist de recuperare.

Exercițiul folosește o imagine de 16 MiB cu două fișiere cunoscute. Vei copia primul MiB, vei relua copierea cu același fișier de hartă și vei verifica fișierele recuperate cu ajutorul sumelor de control SHA-256 originale.

## Decide dacă trebuie să te oprești

**Oprește-te și apelează la un serviciu profesionist de recuperare** dacă nu ai o copie de rezervă și pierderea fișierelor ar fi inacceptabilă. Procedează la fel dacă mufa este deteriorată, unitatea se încălzește mai mult decât de obicei, Linux raportează o capacitate greșită sau dispozitivul se deconectează repetat. Deconectează unitatea după ce s-a oprit crearea imaginii. Evită reconectările și încercările repetate de reparare.

Încearcă o primă trecere de copiere dacă unitatea USB rămâne conectată, raportează capacitatea așteptată și accepți riscul de a pierde date. Lasă sursa demontată. Nu formata unitatea defectă, nu repara sistemul de fișiere și nu salva nimic pe unitate. Consultă [recomandările de siguranță pentru GNU ddrescue](https://www.gnu.org/software/ddrescue/manual/ddrescue_manual.html#Important-advice).

## Exersează pe o imagine de test

Deschide un terminal în Debian sau Ubuntu cu drepturi de administrator ca să instalezi instrumentele pentru exercițiu. Pachetul se numește `gddrescue`, iar comanda pentru crearea imaginii este `ddrescue`.

```bash
sudo apt install gddrescue dosfstools mtools
```

### Creează sursa și înregistrează sumele de control

Deschide o sesiune nouă de terminal pentru exercițiu. După ce creezi directorul temporar, rulează toate comenzile cu contul tău obișnuit, folosind fișiere normale. Sistemul de fișiere FAT începe chiar la începutul imaginii. Exercițiul nu necesită un tabel de partiții sau montarea imaginii.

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

### Copiază primul MiB și reia copierea

Prima comandă limitează copierea la **1 MiB**. Copierea datelor de test intacte se oprește astfel într-un punct previzibil. Exercițiul nu introduce erori la citire.

```bash
ddrescue --no-scrape --size=1MiB source.img rescue.img rescue.map
ddrescuelog --show-status rescue.map
wc -c < rescue.img
```

Imaginea ar trebui să aibă 1.048.576 de octeți. Fișierul de hartă înregistrează intervalele copiate de ddrescue. Păstrează **aceeași intrare, aceeași ieșire și același fișier de hartă**, apoi elimină limita de dimensiune. Ddrescue sare peste intervalele copiate și le copiază pe cele rămase. Consultă [manualul GNU ddrescue](https://www.gnu.org/software/ddrescue/manual/ddrescue_manual.html#Algorithm).

```bash
ddrescue --no-scrape source.img rescue.img rescue.map
ddrescuelog --show-status rescue.map
wc -c < rescue.img
cmp source.img rescue.img
```

Dacă imaginile coincid, dimensiunea va fi de 16.777.216 octeți, iar `cmp` nu va afișa nimic. Pe o unitate reală pot rămâne intervale imposibil de citit. Pentru ca imaginea să fie completă, totalul `rescued` din hartă trebuie să corespundă dimensiunii sursei, iar valorile `non-tried`, `non-trimmed`, `non-scraped` și `bad-sector` trebuie să fie toate zero. Finalizarea unei treceri nu oferă singură această garanție.

### Extrage și verifică ambele fișiere

Citește fișierele din `rescue.img` și scrie-le în directorul separat `recovered`. Verifică acolo sumele de control folosind lista creată pe baza fișierelor originale.

```bash
mcopy -i rescue.img ::REPORT.TXT recovered/REPORT.TXT
mcopy -i rescue.img ::SAMPLE.BIN recovered/SAMPLE.BIN
(cd recovered && sha256sum -c ../SHA256SUMS)
```

În ieșirea în limba engleză, ambele rânduri ar trebui să se termine cu `OK`. Verificarea eșuează dacă o sumă diferă sau lipsește un fișier. Într-o recuperare reală, dacă nu ai sume de control anterioare, deschide sau testează fișierele recuperate pe un suport de stocare în stare bună. Faptul că un fișier se deschide oferă mai puțină certitudine decât potrivirea sumelor de control.

## Creează o imagine a unității defecte în Linux

### Verifică sursa și destinația

Identifică **întregul dispozitiv USB** după tipul conexiunii, model, numărul de serie dacă este disponibil și dimensiune. Pentru imagine, folosește intrarea discului, de exemplu `/dev/sdb`. Demontează fiecare partiție montată a sursei din managerul de fișiere sau cu `umount`, apoi verifică dacă atât sursa, cât și partițiile ei nu mai afișează puncte de montare.

```bash
lsblk -o NAME,SIZE,MODEL,SERIAL,TRAN,TYPE,MOUNTPOINTS
ls -l /dev/disk/by-id/
```

Folosește **o altă unitate fizică** cu spațiu pentru întreaga capacitate a unității USB și pentru fișierele recuperate. Alege un sistem de fișiere care acceptă o imagine de această dimensiune. Înlocuiește `/mnt/healthy` cu punctul real de montare al destinației. Identifică în arborele de dispozitive afișat de `lsblk` sursa indicată de `findmnt`.

De exemplu, dacă `findmnt` afișează `/dev/sdc1`, verifică dacă `lsblk` listează partiția sub `/dev/sdc` și dacă unitatea USB defectă este un alt dispozitiv, cum ar fi `/dev/sdb`. Oprește-te dacă punctul de montare lipsește sau dacă nu poți confirma că destinația se află pe o altă unitate fizică.

```bash
findmnt --mountpoint /mnt/healthy
df -h /mnt/healthy
```

Atribuie variabilei `source` legătura verificată către întregul dispozitiv din `/dev/disk/by-id/`, fără sufixul unei partiții. Alege pentru `recovery` o cale de pe unitatea în stare bună. Creează un director nou pentru fiecare dispozitiv USB. Dacă nu reușești să creezi directorul sau nu ești sigur de legătura către sursă, oprește-te și verifică traseele.

```bash
source=/dev/disk/by-id/REPLACE_WITH_VERIFIED_USB_ID
recovery=/mnt/healthy/usb-recovery
lsblk -o NAME,SIZE,MODEL,SERIAL,TRAN,TYPE,MOUNTPOINTS -- "$source"
mkdir -- "$recovery"
```

### Fă prima trecere de copiere

Verifică ordinea argumentelor înainte să răspunzi la cererea de confirmare. Sursa este prima, fișierul imagine al doilea și fișierul de hartă al treilea. Opțiunea `--no-scrape` sare peste etapa de citire amănunțită, astfel încât ddrescue să petreacă mai puțin timp în zonele greu de citit la prima trecere.

```bash
sudo ddrescue --ask --no-scrape "$source" "$recovery/usb.img" "$recovery/usb.map"
ddrescuelog --show-status "$recovery/usb.map"
```

Dacă ai nevoie să te oprești, apasă **Ctrl+C** și lasă ddrescue să salveze fișierul de hartă și să se închidă. Înainte de a relua copierea, confirmă din nou identitatea dispozitivului și starea de montare. Rulează aceeași comandă cu aceeași imagine și același fișier de hartă. Păstrează cele două fișiere împreună în timpul recuperării și după aceea. Consultă [opțiunile GNU ddrescue](https://www.gnu.org/software/ddrescue/manual/ddrescue_manual.html#Invoking-ddrescue).

### Recuperează fișierele din imagine

Dacă instrumentul de recuperare citește sistemul de fișiere din imagine, încearcă să copiezi fișierele păstrând numele și directoarele. Folosește un instrument care deschide imaginea doar pentru citire. Lucrează pe o copie a imaginii dacă vrei să încerci repararea sistemului de fișiere.

Dacă sistemul de fișiere nu poate fi citit, încearcă **PhotoRec** pe imagine. În Debian sau Ubuntu, instalează pachetul `testdisk` pentru a obține comanda `photorec`. PhotoRec caută semnături de fișiere și, de obicei, nu păstrează numele originale și structura directoarelor.

```bash
mkdir -- "$recovery/photorec-output"
photorec "$recovery/usb.img"
```

Selectează partiția dorită din imagine și alege **Search** (Caută). Alege **Other** (Altele) pentru FAT, exFAT sau NTFS. Dacă PhotoRec oferă opțiunea **Whole** (Partiția întreagă) pentru un sistem de fișiere deteriorat, alege-o pentru a scana întreaga partiție selectată.

Selectează `photorec-output` pe unitatea în stare bună. PhotoRec salvează fișierele recuperate în directoare `recup_dir.*`. Urmează [ghidul PhotoRec pas cu pas](https://www.cgsecurity.org/wiki/PhotoRec_Step_By_Step) pentru ecranele de selecție.

### Decide dacă merită să încerci din nou citirea zonelor inaccesibile

Verifică fișierele recuperate înainte de a citi din nou unitatea USB. Dacă mai lipsesc fișiere importante și unitatea este stabilă, confirmă identitatea sursei și starea de montare înainte de a încerca o trecere suplimentară. Comanda permite și etapa de citire amănunțită. Numărul de reîncercări nu limitează durata.

```bash
sudo ddrescue --ask --retry-passes=1 "$source" "$recovery/usb.img" "$recovery/usb.map"
ddrescuelog --show-status "$recovery/usb.map"
```

Oprește-te dacă unitatea începe să se deconecteze, se încălzește sau dă probleme mai grave la citire. Dacă ddrescue recuperează date suplimentare, repetă extragerea într-un director nou de ieșire ca să păstrezi și fișierele obținute anterior. Apelează la un serviciu profesionist de recuperare dacă fișierele rămase justifică acest lucru.

## Păstrează fișierele recuperate și verificate

Copiază fișierele recuperate pe care le-ai verificat într-un alt loc de stocare în stare bună. Păstrează imaginea și fișierul de hartă împreună până verifici fișierele de care aveai nevoie. Pentru alte platforme și situații de recuperare, consultă [lista instrumentelor de recuperare a datelor](/articles/best-data-recovery-tools-recover-lost-files/).
