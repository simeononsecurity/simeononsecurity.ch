---
title: "Cum verifici memoria ECC în Linux"
date: 2026-12-29
lastmod: 2026-12-29
toc: true
draft: false
description: "Verifică dacă ECC este activ în Linux. Verifică hardware-ul, firmware-ul și contoarele de erori de memorie."
genre: ["Ghiduri hardware","Fiabilitatea sistemului"]
tags: ["Memorie ECC","Linux","EDAC","Erori de memorie","Laborator de acasă"]
cover: "/img/cover/ecc-memory-linux-diagnostics.webp"
coverAlt: "Ilustrație cu un modul de memorie deasupra unei plăci de bază întunecate, cu trasee de culoare cyan"
coverCaption: ""
---

Pentru a verifica dacă **memoria ECC** este activă în Linux, verifică ce componente folosești, consultă modul de memorie activ în firmware și caută rapoarte de erori de memorie pe sistem. Un contor care poate fi citit și are valoarea zero arată că, în intervalul de numărare, nu s-au înregistrat erori de acel tip pentru controlerul respectiv. În lipsa contoarelor, raportarea erorilor în Linux rămâne neconfirmată.

Fă verificările pe **sistemul fizic** al serverului din laboratorul de acasă sau pe dispozitivul de stocare în rețea (NAS). O mașină virtuală vede componentele și datele de monitorizare pe care le pune la dispoziție hipervizorul. [Ghidul despre memoria ECC](/articles/the-role-of-ecc-memory-in-mitigating-data-corruption/) explică modul în care corectarea erorilor protejează datele.

## Verifică hardware-ul și firmware-ul

Compară modelele exacte ale **procesorului și plăcii de bază sau ale sistemului NAS, precum și codurile modulelor de memorie instalate**, cu documentația producătorului. Verifică tipul de modul acceptat și ce sloturi trebuie ocupate. Caută o confirmare explicită că sistemul acceptă ECC pentru combinația ta de procesor și memorie. ECC-ul integrat în DDR5 funcționează în interiorul fiecărui cip DRAM și nu acoperă legătura cu controlerul de memorie. [Explicația Kingston despre ECC-ul integrat în cipurile DDR5](https://www.kingston.com/en/blog/pc-performance/ddr5-overview)

În **BIOS sau UEFI**, verifică modul de memorie activ dacă producătorul îl afișează. Notează versiunea firmware-ului și valoarea exactă afișată. Dacă placa afișează doar `Auto`, consultă descrierea producătorului pentru configurația ta. O intrare în inventar nu precizează ce setare este activă.

Folosește [dmidecode](https://www.nongnu.org/dmidecode/) pentru a citi **SMBIOS**, inventarul hardware furnizat de firmware. Tipul 16 descrie ansamblul fizic de memorie. Tipul 17 descrie dispozitivele de memorie instalate. Citește codul modulului din fiecare slot ocupat și compară lățimea datelor (`Data Width`) cu lățimea totală (`Total Width`) când sunt disponibile ambele valori.

```sh
sudo dmidecode --type 16
sudo dmidecode --type 17
```

În tipul 16, câmpul **tip de corectare a erorilor (`Error Correction Type`)** cu valoarea `Multi-bit ECC` indică faptul că, potrivit firmware-ului, ansamblul acceptă ECC pentru mai mulți biți. O lățime totală mai mare decât lățimea datelor este un alt indiciu. Înainte de a trage o concluzie, confirmă modul configurat folosind date de la firmware sau de la driver. [Specificația SMBIOS, tipurile 16 și 17](https://www.dmtf.org/sites/default/files/standards/documents/DSP0134_3.9.0.pdf)

## Citește datele despre erorile de memorie în Linux

În Linux, **EDAC** desemnează detectarea și corectarea erorilor. Un driver compatibil cu raportarea erorilor pune la dispoziție controlerele de memorie sub numele `mc0`, `mc1` și așa mai departe. Execută această verificare doar în citire într-un interpretor POSIX, cum ar fi `sh`. [Documentația EDAC pentru Linux](https://docs.kernel.org/driver-api/edac.html)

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

**`ce_count`** numără erorile corectabile. **`ue_count`** numără erorile necorectabile. Folosește **`seconds_since_reset`** pentru a interpreta intervalul de numărare dacă driverul pune la dispoziție acest câmp. Dacă există, `dimm_edac_mode` dintr-un director `dimm*` sau `rank*` arată modul raportat de driver pentru modulul sau rangul respectiv. [Interfața sysfs a EDAC în Linux](https://www.kernel.org/doc/Documentation/ABI/testing/sysfs-devices-edac)

Dacă bucla nu afișează valori utilizabile, consultă **jurnalul nucleului pentru pornirea curentă**. Pe un sistem cu systemd, execută comanda de mai jos. Pe alte sisteme, consultă jurnalul nucleului cu `sudo dmesg`. Caută un mesaj care menționează explicit memoria. Un mesaj de inițializare a driverului sau o eroare hardware generică nu confirmă raportarea erorilor de memorie.

```sh
sudo journalctl -k -b --no-pager | grep -Ei 'EDAC|GHES|APEI|hardware error|ECC'
```

Pe unele sisteme, **firmware-ul primește primul eroarea** și transmite o înregistrare a erorii către sistemul de operare. Caută o secțiune despre memorie în acea înregistrare. Citește intrarea în contextul jurnalului complet și consultă jurnalul de administrare hardware dacă sistemul are unul. Absența mesajelor nu confirmă livrarea evenimentelor. Dacă accesul la jurnal eșuează, notează separat eroarea de acces. [Formatul înregistrărilor de erori ale firmware-ului în Linux](https://docs.kernel.org/firmware-guide/acpi/apei/output_format.html)

## Compară două sisteme dintr-un laborator de acasă

Aceste **exemple ilustrative** arată cum interpretezi aceeași informație din inventarul firmware-ului pe baza unor date diferite din Linux.

| Dovadă | Sistemul A, contoare în Linux | Sistemul B, fără contoare utilizabile |
| --- | --- | --- |
| Hardware | Producătorul acceptă procesorul, placa și modulele DIMM instalate | Producătorul acceptă procesorul, placa și modulele DIMM instalate |
| Firmware | SMBIOS indică `Multi-bit ECC`. Firmware-ul afișează modul ECC activ | SMBIOS indică `Multi-bit ECC`. Modul activ nu este disponibil |
| Linux | `mc0/ce_count 0` și `mc0/ue_count 0` | Fără contoare EDAC care pot fi citite și fără înregistrări de erori de memorie pentru pornirea curentă |
| Rezultat consemnat | ECC activ conform firmware-ului. Contoare Linux disponibile, cu zero erori înregistrate | Suportul pentru ECC este documentat. Modul activ și raportarea în Linux rămân neconfirmate |

*Pe sistemul A, zero descrie intervalul observat. Pe sistemul B, notează dovezile lipsă și verifică mecanismul de raportare documentat de producător.*

## Păstrează lista de verificare

- **Hardware:** Notează modelele procesorului și plăcii sau sistemului NAS și codurile modulelor DIMM instalate. Salvează configurația acceptată de producător.
- **Firmware:** Notează separat versiunea firmware-ului, modul de memorie activ când este afișat și tipul de corectare din SMBIOS.
- **Linux:** Notează versiunea nucleului afișată de `uname -r`, numele controlerului, valorile contoarelor CE și UE, timpul scurs de la resetarea contoarelor dacă este disponibil și eventualele înregistrări referitoare la erorile de memorie.
- **Decizie:** Marchează separat dacă ECC este activ și dacă Linux raportează erori. Salvează o măsurătoare de referință cu data ei. Dacă erorile corectate reapar, compară valorile din același interval de numărare și urmează indicațiile de diagnosticare ale producătorului.
