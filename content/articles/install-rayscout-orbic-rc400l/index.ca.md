---
title: "Instal·la RayScout en un Orbic RC400L amb accés USB autoritzat"
date: 2026-12-03
lastmod: 2026-12-03
toc: true
draft: false
description: "Executa la demo de RayScout o instal·la el concentrador en un Orbic RC400L amb accés administratiu USB autoritzat."
genre: ["Seguretat sense fil", "Privadesa", "Diagnòstic de xarxa"]
tags: ["RayScout", "Orbic RC400L", "Rayhunter", "Android Debug Bridge", "instal·lació"]
cover: "/img/cover/install-rayscout-orbic-rc400l.webp"
coverAlt: "Il·lustració editorial d'un punt d'accés compacte connectat a un portàtil per USB."
coverCaption: ""
---

Instal·la RayScout copiant el concentrador ARMv7 del projecte a un Orbic RC400L la **sessió de depuració USB existent del qual ja té accés d'administrador**. Inicia el concentrador en primer pla i obre el tauler mitjançant el reenviament USB. En un Orbic d'origen o en un dispositiu sense accés administratiu previ, comença amb la demo d'escriptori següent. Veuràs la mateixa interfície amb observacions simulades.

Aquesta guia tracta la versió **v1.0.1**. Els executables d'escriptori són instal·ladors per als sistemes operatius corresponents. El fitxer separat `rayscout-linux-armv7` és el binari del concentrador que fem servir aquí. L'instal·lador i el README etiquetat ofereixen opcions de menú diferents, i l'instal·lador de xarxa depèn d'una via d'accés privilegiat al dispositiu. El procediment de còpia directa següent fa servir la sessió USB existent. S'ha comprovat amb el codi font etiquetat. L'execució al dispositiu encara no s'ha verificat. [Versió RayScout v1.0.1](https://github.com/anubisdarkwatch/RayScout/releases/tag/v1.0.1)

## Comprova el dispositiu i baixa els fitxers

1. Llegeix l'etiqueta del maquinari. Fes servir un **Orbic RC400L** amb EFF Rayhunter operatiu. Un RC400LX d'aspecte semblant o un altre dispositiu compatible amb Rayhunter requereix proves pròpies de compatibilitat. [Requisits de maquinari de RayScout](https://github.com/anubisdarkwatch/RayScout/tree/v1.0.1#hardware-capabilities)
2. Exporta els enregistraments de Rayhunter que necessitis i desa'ls fora del punt d'accés. Carrega el dispositiu i connecta'l a un ordinador amb un cable USB de dades i Android Debug Bridge (ADB). [Controls d'enregistrament d'EFF](https://efforg.github.io/rayhunter/using-rayhunter.html#the-web-ui) · [Documentació d'Android Debug Bridge](https://developer.android.com/tools/adb)
3. Baixa `rayscout-linux-armv7` de la versió etiquetada i [`rules.json` de la mateixa etiqueta](https://raw.githubusercontent.com/anubisdarkwatch/RayScout/v1.0.1/rules.json). Calcula el SHA-256 del binari amb `shasum -a 256 rayscout-linux-armv7` a macOS, `sha256sum rayscout-linux-armv7` a Linux o `Get-FileHash rayscout-linux-armv7 -Algorithm SHA256` a PowerShell. Compara el valor complet amb `digest` de l'actiu ARMv7 a les [metadades de la versió GitHub v1.0.1](https://api.github.com/repos/anubisdarkwatch/RayScout/releases/tags/v1.0.1). La coincidència confirma que la baixada correspon al fitxer publicat.

## Copia i inicia el concentrador per USB

A l'ordinador, comprova la sessió USB. Connecta només l'Orbic per a aquest procediment. Continua quan ADB mostri el dispositiu esperat com a `device` i el shell existent indiqui `uid=0`. Si ADB mostra `unauthorized` o el shell té un altre identificador d'usuari, atura't abans de copiar fitxers. [Documentació d'ADB sobre dispositius i shell](https://developer.android.com/tools/adb)

```sh
adb devices -l
adb shell id
```

A la carpeta que conté els dos fitxers baixats, desa el contingut següent com a `config.json`. Tots dos listeners s'associen a la interfície loopback del dispositiu. L'exemple utilitza un directori de dades propi i manté desactivat el reenviament GPS mentre revises el tauler.

```json
{
  "listen_addr": "127.0.0.1:8090",
  "nmea_listen_addr": "127.0.0.1:10110",
  "data_dir": "/data/rayscout-local/data",
  "rules_path": "/data/rayscout-local/rules.json",
  "cell_baseline_path": "/data/rayscout-local/cell_baseline.csv",
  "rayhunter_forward_gps": false
}
```

Crea un directori nou de preparació. Aquests passos instal·len una còpia independent del binari i deixen intactes els paràmetres d'inici i del tallafoc. [Codi font de la configuració de RayScout](https://github.com/anubisdarkwatch/RayScout/blob/v1.0.1/orbic-hub/internal/config/config.go)

```sh
adb shell 'mkdir /data/rayscout-local && chmod 700 /data/rayscout-local && echo "Staging directory created"'
```

Continua només si ADB imprimeix **Staging directory created**. Executa les ordres següents en ordre i atura't si falla una transferència o un canvi de permisos.

```sh
adb push rayscout-linux-armv7 /data/rayscout-local/rayscout
adb push rules.json /data/rayscout-local/rules.json
adb push config.json /data/rayscout-local/config.json
adb shell chmod 700 /data/rayscout-local/rayscout
adb shell
```

Al shell de l'Orbic, inicia el concentrador en primer pla.

```sh
/data/rayscout-local/rayscout -config /data/rayscout-local/config.json
```

Deixa aquest terminal obert. En un segon terminal, configura el reenviament cap a l'ordinador. `--no-rebind` impedeix que ADB substitueixi un reenviament existent al port de l'ordinador. [Referència de les ordres d'ADB](https://android.googlesource.com/platform/packages/modules/adb/+/refs/heads/main/docs/user/adb.1.md)

```sh
adb forward --no-rebind tcp:8090 tcp:8090
```

Quan el reenviament s'hagi completat, obre **`http://127.0.0.1:8090`** a l'ordinador connectat. Si ADB indica un conflicte, atura't i comprova l'assignació existent. Verifica que el tauler es carregui i mostri l'estat de Rayhunter. Compara'l amb el tauler de Rayhunter per Wi-Fi del punt d'accés. Una observació nova del teu punt d'accés comprova la via de recollida. Espera que s'actualitzin els col·lectors i consulta el registre en primer pla per diagnosticar problemes.

Quan acabis, prem **Ctrl+C** al terminal on s'executa RayScout. Si has creat el reenviament anterior, elimina'l amb `adb forward --remove tcp:8090`. Els fitxers preparats i qualsevol sessió desada continuen a `/data/rayscout-local`. Amb aquest procediment, cal iniciar manualment el concentrador després de reiniciar. Una instal·lació configurada per a l'accés Wi-Fi utilitza **`http://192.168.1.1:8090`** per defecte. Aquesta configuració USB fa servir l'adreça reenviada de l'ordinador. [Codi font d'inici de RayScout](https://github.com/anubisdarkwatch/RayScout/blob/v1.0.1/orbic-hub/cmd/rayscout/main.go) · [Documentació del tauler de RayScout](https://github.com/anubisdarkwatch/RayScout/tree/v1.0.1#accessing-the-dashboard-pc-vs-phone)

## Prova el tauler sense Orbic

A macOS o Linux, instal·la una cadena d'eines Go compatible. El mòdul requereix com a mínim Go 1.22. Baixa i descomprimeix el codi font v1.0.1 en un directori nou, entra a `orbic-hub` i compila l'executable del concentrador. Fes servir una configuració independent perquè la demo mantingui localment HTTP, l'entrada GPS i els fitxers de sessió. [Instal·la Go](https://go.dev/doc/install) · [Mòdul RayScout](https://github.com/anubisdarkwatch/RayScout/blob/v1.0.1/orbic-hub/go.mod)

```sh
go build -o ./rayscout-demo ./cmd/rayscout
cat > demo-config.json <<'EOF'
{
  "listen_addr": "127.0.0.1:8090",
  "nmea_listen_addr": "127.0.0.1:10110",
  "data_dir": "./demo-data",
  "rayhunter_forward_gps": false
}
EOF
./rayscout-demo -demo -config ./demo-config.json -rules ../rules.json
```

Obre **`http://127.0.0.1:8090`** i espera les observacions simulades. Una prova d'escriptori en un Mac amb Apple Silicon va confirmar el tauler de la demo i les observacions d'exemple. El codi font etiquetat v1.0.1 indica internament `1.0.0`; identifica la baixada amb l'etiqueta o el digest publicat. Atura la demo amb **Ctrl+C**. [Inici de la demo RayScout](https://github.com/anubisdarkwatch/RayScout/blob/v1.0.1/orbic-hub/cmd/rayscout/main.go)

## Comença amb el maquinari adequat

STS Collective ofereix [unitats Orbic preparades amb selector de firmware](https://stscollective.com/discount/SIMEONONSECURITY?redirect=%2Fproducts%2Forbic-rc400l-rayhunter-firmware-condition). Busca RayScout quan l'oferta indiqui DagShell. Si vols instal·lar el concentrador pel teu compte, confirma l'etiqueta RC400L i l'accés administratiu USB existent abans de fer la comanda. Fes servir **SIMEONONSECURITY** per obtenir fins a un 20% de descompte en articles elegibles.

Llegeix [què afegeix RayScout a Rayhunter](/articles/rayscout-orbic-rc400l-rf-monitoring/) abans d'afegir sensors o exportacions. Fes servir la [guia del laboratori de privadesa d'Orbic](/articles/orbic-rc400l-rayhunter-dagshell-rayscout-privacy-lab/) per comprovar els tres serveis, o la [guia de resolució de problemes de Rayhunter](/articles/advanced-rayhunter-techniques-troubleshooting-2026/) per diagnosticar enregistraments i el dispositiu.
