---
title: "ECC-geheugen controleren onder Linux"
date: 2026-12-29
lastmod: 2026-12-29
toc: true
draft: false
description: "Controleer of ECC actief is onder Linux. Bekijk de hardware, firmware en tellers voor geheugenfouten."
genre: ["Hardwarehandleidingen","Systeembetrouwbaarheid"]
tags: ["ECC-geheugen","Linux","EDAC","Geheugenfouten","Thuislab"]
cover: "/img/cover/ecc-memory-linux-diagnostics.webp"
coverAlt: "Illustratie van een geheugenmodule boven een donker moederbord met cyaankleurige printbanen"
coverCaption: ""
---

Om te controleren of **ECC-geheugen** actief is onder Linux, controleer je de hardwarecombinatie en de actieve geheugenmodus in de firmware. Zoek vervolgens op de host naar meldingen over geheugenfouten. Een uitleesbare teller op nul betekent dat er voor die geheugencontroller in de telperiode geen fouten van dat type zijn vastgelegd. Zonder tellers blijft de foutmelding onder Linux onbevestigd.

Voer de controles uit op de **fysieke host** van je thuislabserver of op je netwerkopslag (NAS). Een virtuele machine ziet de hardware en telemetrie die de hypervisor beschikbaar stelt. De [uitleg over ECC-geheugen](/articles/the-role-of-ecc-memory-in-mitigating-data-corruption/) beschrijft hoe foutcorrectie gegevens beschermt.

## Controleer de hardware en firmware

Vergelijk de exacte modellen van de **processor en het moederbord of de NAS, plus de onderdeelnummers van de geïnstalleerde geheugenmodules**, met de documentatie van de fabrikant. Controleer het ondersteunde moduletype en welke sleuven bezet moeten zijn. Zoek naar een expliciete bevestiging dat jouw combinatie van processor en geheugen ECC op systeemniveau ondersteunt. Het ingebouwde ECC van DDR5 werkt binnen elke DRAM-chip en biedt geen bescherming voor de verbinding met de geheugencontroller. [Uitleg van Kingston over ingebouwd ECC in DDR5-chips](https://www.kingston.com/en/blog/pc-performance/ddr5-overview)

Controleer in het **BIOS of UEFI** de actieve geheugenmodus als de fabrikant die weergeeft. Noteer de firmwareversie en de exacte instelling op het scherm. Als het moederbord alleen `Auto` toont, raadpleeg dan de beschrijving van de fabrikant voor jouw configuratie. Een inventarisvermelding maakt de actieve instelling niet duidelijk.

Gebruik [dmidecode](https://www.nongnu.org/dmidecode/) om **SMBIOS** uit te lezen, de hardware-inventaris die de firmware levert. Type 16 beschrijft de fysieke geheugenstructuur. Type 17 beschrijft de geïnstalleerde geheugeneenheden. Lees het onderdeelnummer van de module in elke bezette sleuf en vergelijk de databreedte (`Data Width`) met de totale breedte (`Total Width`) wanneer beide waarden beschikbaar zijn.

```sh
sudo dmidecode --type 16
sudo dmidecode --type 17
```

Het **foutcorrectietype (`Error Correction Type`)** `Multi-bit ECC` bij type 16 geeft aan dat de firmware ondersteuning voor meerbits-ECC meldt voor de geheugengroep. Een grotere totale breedte dan de databreedte is een extra aanwijzing. Bevestig de ingestelde modus met informatie uit de firmware of het stuurprogramma voordat je een conclusie trekt. [SMBIOS-specificatie, typen 16 en 17](https://www.dmtf.org/sites/default/files/standards/documents/DSP0134_3.9.0.pdf)

## Lees gegevens over geheugenfouten onder Linux

**EDAC** staat in Linux voor foutdetectie en foutcorrectie. Een stuurprogramma met ondersteuning voor foutrapportage maakt de geheugencontrollers beschikbaar als `mc0`, `mc1`, enzovoort. Voer deze alleen-lezencontrole uit in een POSIX-shell zoals `sh`. [Linux-documentatie over EDAC](https://docs.kernel.org/driver-api/edac.html)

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

**`ce_count`** telt corrigeerbare fouten. **`ue_count`** telt niet-corrigeerbare fouten. Gebruik **`seconds_since_reset`** om de telperiode te interpreteren als het stuurprogramma dit veld beschikbaar stelt. Als `dimm_edac_mode` in een map `dimm*` of `rank*` staat, geeft dit veld de modus aan die het stuurprogramma voor de bijbehorende module of rang meldt. [Sysfs-interface van EDAC onder Linux](https://www.kernel.org/doc/Documentation/ABI/testing/sysfs-devices-edac)

Als de lus geen bruikbare tellerstanden toont, controleer dan het **kernellogboek van de huidige opstart**. Voer op een host met systemd de onderstaande opdracht uit. Lees op andere systemen het kernellogboek met `sudo dmesg`. Zoek naar een melding die uitdrukkelijk het geheugen betreft. Een opstartmelding van het stuurprogramma of een algemene hardwarefout bevestigt de rapportage van geheugenfouten niet.

```sh
sudo journalctl -k -b --no-pager | grep -Ei 'EDAC|GHES|APEI|hardware error|ECC'
```

Op sommige systemen **ontvangt de firmware de fout als eerste** en geeft ze een foutregistratie door aan het besturingssysteem. Zoek in de registratie naar een sectie over geheugen. Lees de gebeurtenis in haar context in het volledige logboek en controleer ook het logboek voor hardwarebeheer als je systeem er een heeft. Een stil logboek bevestigt niet dat de gebeurtenissen aankomen. Noteer een eventuele fout bij het openen van het logboek afzonderlijk. [Indeling van firmwarefoutregistraties onder Linux](https://docs.kernel.org/firmware-guide/acpi/apei/output_format.html)

## Vergelijk twee hosts in een thuislab

Deze **voorbeelden** laten zien hoe je dezelfde vermelding in de firmware-inventaris beoordeelt met verschillende bevindingen onder Linux.

| Bevinding | Host A, Linux-tellers | Host B, geen bruikbare tellers |
| --- | --- | --- |
| Hardware | De fabrikant ondersteunt de geïnstalleerde processor, het moederbord en de DIMM’s | De fabrikant ondersteunt de geïnstalleerde processor, het moederbord en de DIMM’s |
| Firmware | SMBIOS vermeldt `Multi-bit ECC`. De firmware toont de actieve ECC-modus | SMBIOS vermeldt `Multi-bit ECC`. De actieve modus is niet beschikbaar |
| Linux | `mc0/ce_count 0` en `mc0/ue_count 0` | Geen uitleesbare EDAC-tellers of meldingen van geheugenfouten voor de huidige opstart |
| Vast te leggen resultaat | ECC is actief volgens de firmware. Linux-tellers beschikbaar met nul geregistreerde fouten | ECC-ondersteuning gedocumenteerd. Actieve modus en foutmeldingen onder Linux onbevestigd |

*Op host A beschrijft nul de waargenomen periode. Noteer op host B welke gegevens ontbreken en controleer hoe het systeem volgens de fabrikant fouten meldt.*

## Bewaar je controlelijst

- **Hardware:** Noteer het model van de processor en het moederbord of de NAS, plus de onderdeelnummers van de geïnstalleerde DIMM’s. Bewaar de door de fabrikant ondersteunde configuratie.
- **Firmware:** Noteer de firmwareversie, de actieve geheugenmodus als die wordt getoond en het SMBIOS-foutcorrectietype afzonderlijk.
- **Linux:** Noteer de kernelversie uit `uname -r`, de naam van de geheugencontroller, de CE- en UE-tellerstanden, de tijd sinds de tellerreset indien beschikbaar en logboekmeldingen die specifiek over geheugen gaan.
- **Besluit:** Noteer afzonderlijk of ECC actief is en of Linux fouten meldt. Bewaar een referentiemeting met datum. Als gecorrigeerde fouten terugkomen, vergelijk metingen binnen dezelfde telperiode en volg de diagnose-instructies van de fabrikant.
