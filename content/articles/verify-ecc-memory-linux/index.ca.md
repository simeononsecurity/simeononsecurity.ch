---
title: "Com comprovar la memòria ECC a Linux"
date: 2026-12-29
lastmod: 2026-12-29
toc: true
draft: false
description: "Comprova si l’ECC és actiu a Linux amb les dades del maquinari, el microprogramari i els comptadors d’errors."
genre: ["Guies de maquinari","Fiabilitat del sistema"]
tags: ["Memòria ECC","Linux","EDAC","Errors de memòria","Laboratori domèstic"]
cover: "/img/cover/ecc-memory-linux-diagnostics.webp"
coverAlt: "Il·lustració d’un mòdul de memòria damunt d’una placa base fosca amb pistes de color cian"
coverCaption: ""
---

Per comprovar si la **memòria ECC** és activa a Linux, verifica la combinació de components, comprova el mode de memòria actiu al microprogramari i busca notificacions d’errors de memòria a l’equip. Un comptador llegible a zero indica que no s’han registrat errors d’aquell tipus per a aquell controlador durant l’interval de recompte. Sense comptadors, la notificació d’errors a Linux queda sense verificar.

Fes les comprovacions a l’**equip físic** del servidor del teu laboratori domèstic o al dispositiu d’emmagatzematge connectat a la xarxa (NAS). Una màquina virtual veu el maquinari i les dades de monitoratge que posa a disposició l’hipervisor. La [guia sobre memòria ECC](/articles/the-role-of-ecc-memory-in-mitigating-data-corruption/) explica com la correcció d’errors protegeix les dades.

## Comprova el maquinari i el microprogramari

Contrasta amb la documentació del fabricant els models exactes del **processador i de la placa base o el NAS, i les referències dels mòduls de memòria instal·lats**. Comprova el tipus de mòdul admès i quines ranures cal ocupar. Busca una confirmació explícita que la teva combinació de processador i memòria admet l’ECC a escala de sistema. L’ECC integrat de la DDR5 funciona dins de cada xip DRAM i deixa fora de cobertura la connexió amb el controlador de memòria. [Explicació de Kingston sobre l’ECC integrat als xips DDR5](https://www.kingston.com/en/blog/pc-performance/ddr5-overview)

A la **BIOS o la UEFI**, comprova el mode de memòria actiu si el fabricant el mostra. Anota la versió del microprogramari i el valor exacte que hi apareix. Si la placa només mostra `Auto`, consulta la descripció del fabricant per a la teva configuració. Una entrada de l’inventari no determina quin mode és actiu.

Fes servir [dmidecode](https://www.nongnu.org/dmidecode/) per llegir **SMBIOS**, l’inventari de maquinari que proporciona el microprogramari. El tipus 16 descriu el conjunt físic de memòria. El tipus 17 descriu els dispositius de memòria instal·lats. Llegeix la referència del mòdul de cada ranura ocupada i compara l’amplada de dades (`Data Width`) amb l’amplada total (`Total Width`) quan hi hagi tots dos valors.

```sh
sudo dmidecode --type 16
sudo dmidecode --type 17
```

Al tipus 16, un **tipus de correcció d’errors (`Error Correction Type`)** amb valor `Multi-bit ECC` indica que, segons el microprogramari, el conjunt admet l’ECC de més d’un bit. Una amplada total superior a l’amplada de dades n’és un altre indici. Abans de treure’n una conclusió, confirma el mode configurat amb dades del microprogramari o del controlador. [Especificació SMBIOS, tipus 16 i 17](https://www.dmtf.org/sites/default/files/standards/documents/DSP0134_3.9.0.pdf)

## Consulta les dades d’errors de memòria a Linux

A Linux, **EDAC** vol dir detecció i correcció d’errors. Un controlador de programari compatible amb la notificació d’errors posa a disposició els controladors de memòria amb noms com ara `mc0` i `mc1`. Executa aquesta comprovació de només lectura en un intèrpret d’ordres POSIX com `sh`. [Documentació d’EDAC a Linux](https://docs.kernel.org/driver-api/edac.html)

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

**`ce_count`** compta els errors corregibles. **`ue_count`** compta els errors no corregibles. Fes servir **`seconds_since_reset`** per interpretar l’interval de recompte si el controlador ofereix aquest camp. Si existeix, `dimm_edac_mode` dins d’un directori `dimm*` o `rank*` indica el mode que el controlador comunica per al mòdul o rang corresponent. [Interfície sysfs d’EDAC a Linux](https://www.kernel.org/doc/Documentation/ABI/testing/sysfs-devices-edac)

Si el bucle no mostra recomptes aprofitables, consulta el **registre del nucli de l’arrencada actual**. En un equip amb systemd, executa l’ordre següent. En altres sistemes, consulta el registre del nucli amb `sudo dmesg`. Busca un avís que esmenti explícitament la memòria. Un missatge d’inicialització del controlador o un error genèric de maquinari no confirma la notificació d’errors de memòria.

```sh
sudo journalctl -k -b --no-pager | grep -Ei 'EDAC|GHES|APEI|hardware error|ECC'
```

En alguns sistemes, **el microprogramari rep primer l’error** i en transmet un registre al sistema operatiu. Busca-hi un apartat de memòria. Llegeix l’entrada en el seu context al registre complet i consulta el registre de gestió del maquinari si el sistema en té un. Un registre sense avisos no confirma el lliurament d’esdeveniments. Si hi ha un error en accedir al registre, anota’l per separat. [Format dels registres d’errors del microprogramari a Linux](https://docs.kernel.org/firmware-guide/acpi/apei/output_format.html)

## Compara dos equips d’un laboratori domèstic

Aquests **exemples il·lustratius** mostren com interpretar una mateixa indicació de l’inventari del microprogramari amb proves diferents a Linux.

| Prova | Equip A, comptadors a Linux | Equip B, cap comptador aprofitable |
| --- | --- | --- |
| Maquinari | El fabricant admet el processador, la placa i els mòduls DIMM instal·lats | El fabricant admet el processador, la placa i els mòduls DIMM instal·lats |
| Microprogramari | SMBIOS indica `Multi-bit ECC`. El microprogramari mostra el mode ECC actiu | SMBIOS indica `Multi-bit ECC`. El mode actiu no està disponible |
| Linux | `mc0/ce_count 0` i `mc0/ue_count 0` | Cap recompte EDAC llegible ni registre d’errors de memòria de l’arrencada actual |
| Resultat | ECC actiu segons el microprogramari. Comptadors de Linux disponibles amb zero errors registrats | Compatibilitat amb ECC documentada. Mode actiu i notificació a Linux sense verificar |

*A l’equip A, el zero descriu l’interval observat. A l’equip B, anota les proves que falten i comprova el mecanisme de notificació documentat pel fabricant.*

## Desa la llista de comprovació

- **Maquinari:** Anota els models del processador i de la placa o el NAS i les referències dels mòduls DIMM instal·lats. Desa la configuració admesa pel fabricant.
- **Microprogramari:** Anota per separat la versió del microprogramari, el mode de memòria actiu si es mostra i el tipus de correcció d’SMBIOS.
- **Linux:** Anota la versió del nucli que retorna `uname -r`, el nom del controlador, els recomptes de CE i UE, el temps transcorregut des de la posada a zero dels comptadors si està disponible i les entrades del registre referides a la memòria.
- **Decisió:** Indica per separat si l’ECC és actiu i si Linux notifica errors. Desa una lectura de referència amb data. Si es repeteixen els errors corregits, compara les lectures dins del mateix interval de recompte i segueix les indicacions de diagnòstic del fabricant.
