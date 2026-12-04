---
title: "Instalează RayScout pe un Orbic RC400L cu acces USB autorizat"
date: 2026-12-03
lastmod: 2026-12-03
toc: true
draft: false
description: "Rulează demonstrația RayScout sau instalează hubul pe un Orbic RC400L cu acces administrativ USB autorizat."
genre: ["Securitate wireless", "Confidențialitate", "Diagnosticare de rețea"]
tags: ["RayScout", "Orbic RC400L", "Rayhunter", "Android Debug Bridge", "instalare"]
cover: "/img/cover/install-rayscout-orbic-rc400l.webp"
coverAlt: "Ilustrație editorială a unui hotspot compact conectat la un laptop prin USB."
coverCaption: ""
---

Instalează RayScout copiind hubul ARMv7 al proiectului pe un Orbic RC400L a cărui **sesiune USB de depanare existentă are deja acces de administrator**. Pornește hubul în prim-plan și deschide tabloul de bord prin redirecționare USB. Pe un Orbic standard sau pe un dispozitiv fără acces administrativ existent, începe cu demonstrația pentru desktop de mai jos. Vei obține aceeași interfață, cu observații simulate.

Acest ghid descrie versiunea **v1.0.1**. Fișierele executabile pentru desktop sunt programe de instalare pentru sistemele de operare respective. Fișierul separat `rayscout-linux-armv7` este binarul hubului folosit aici. Programul de instalare și README-ul cu etichetă au opțiuni de meniu diferite, iar instalatorul de rețea depinde de o cale privilegiată de acces la dispozitiv. Procedura de copiere directă de mai jos folosește sesiunea USB existentă. A fost verificată în raport cu sursa etichetată. Rularea pe dispozitiv nu a fost încă verificată. [Versiunea RayScout v1.0.1](https://github.com/anubisdarkwatch/RayScout/releases/tag/v1.0.1)

## Verifică dispozitivul și descarcă fișierele

1. Citește eticheta hardware. Folosește un **Orbic RC400L** pe care funcționează EFF Rayhunter. Un RC400LX asemănător sau un alt dispozitiv acceptat de Rayhunter necesită dovezi separate de compatibilitate. [Cerințele hardware RayScout](https://github.com/anubisdarkwatch/RayScout/tree/v1.0.1#hardware-capabilities)
2. Exportă înregistrările Rayhunter de care ai nevoie și salvează-le în afara hotspotului. Încarcă dispozitivul și conectează-l la un computer cu Android Debug Bridge (ADB), folosind un cablu USB care transferă date. [Comenzile de înregistrare EFF](https://efforg.github.io/rayhunter/using-rayhunter.html#the-web-ui) · [Documentația Android Debug Bridge](https://developer.android.com/tools/adb)
3. Descarcă `rayscout-linux-armv7` din versiunea etichetată și [`rules.json` din aceeași etichetă](https://raw.githubusercontent.com/anubisdarkwatch/RayScout/v1.0.1/rules.json). Calculează SHA-256 al binarului cu `shasum -a 256 rayscout-linux-armv7` pe macOS, `sha256sum rayscout-linux-armv7` pe Linux sau `Get-FileHash rayscout-linux-armv7 -Algorithm SHA256` în PowerShell. Compară valoarea completă cu `digest` pentru resursa ARMv7 din [metadatele versiunii GitHub v1.0.1](https://api.github.com/repos/anubisdarkwatch/RayScout/releases/tags/v1.0.1). O potrivire confirmă că descărcarea corespunde resursei publicate.

## Transferă și pornește hubul prin USB

Pe computer, verifică sesiunea USB. Pentru această procedură, conectează numai Orbic. Continuă când ADB afișează dispozitivul așteptat ca `device`, iar shell-ul existent raportează `uid=0`. Dacă ADB raportează `unauthorized` sau shell-ul are alt ID de utilizator, oprește-te înainte să copiezi fișierele. [Documentația ADB despre dispozitive și shell](https://developer.android.com/tools/adb)

```sh
adb devices -l
adb shell id
```

În dosarul care conține cele două fișiere descărcate, salvează următorul conținut ca `config.json`. Ambii ascultători sunt legați de interfața loopback a dispozitivului. Exemplul folosește un director separat pentru date și păstrează redirecționarea GPS oprită cât timp verifici tabloul de bord.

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

Creează un director nou de pregătire. Acești pași instalează o copie separată a binarului și lasă neschimbate setările de pornire și firewall. [Sursa configurației RayScout](https://github.com/anubisdarkwatch/RayScout/blob/v1.0.1/orbic-hub/internal/config/config.go)

```sh
adb shell 'mkdir /data/rayscout-local && chmod 700 /data/rayscout-local && echo "Staging directory created"'
```

Continuă numai dacă ADB afișează **Staging directory created**. Execută comenzile de mai jos în ordine și oprește-te dacă eșuează un transfer sau o modificare a permisiunilor.

```sh
adb push rayscout-linux-armv7 /data/rayscout-local/rayscout
adb push rules.json /data/rayscout-local/rules.json
adb push config.json /data/rayscout-local/config.json
adb shell chmod 700 /data/rayscout-local/rayscout
adb shell
```

În shell-ul Orbic, pornește hubul în prim-plan.

```sh
/data/rayscout-local/rayscout -config /data/rayscout-local/config.json
```

Lasă terminalul deschis. Într-un al doilea terminal, configurează redirecționarea către computer. Opțiunea `--no-rebind` împiedică ADB să înlocuiască o redirecționare existentă pe portul computerului. [Referința comenzilor ADB](https://android.googlesource.com/platform/packages/modules/adb/+/refs/heads/main/docs/user/adb.1.md)

```sh
adb forward --no-rebind tcp:8090 tcp:8090
```

După ce redirecționarea reușește, deschide **`http://127.0.0.1:8090`** pe computerul conectat. Dacă ADB raportează un conflict, oprește-te și verifică asocierea existentă. Confirmă că tabloul de bord se încarcă și afișează starea Rayhunter. Compar-o cu tabloul Rayhunter accesat prin Wi-Fi-ul hotspotului. O observație nouă a propriului punct de acces verifică traseul de colectare. Așteaptă actualizarea colectoarelor și folosește jurnalul din prim-plan pentru a diagnostica problemele.

La final, apasă **Ctrl+C** în terminalul în care rulează RayScout. Dacă ai creat redirecționarea de mai sus, elimin-o cu `adb forward --remove tcp:8090`. Fișierele pregătite și orice sesiune salvată rămân în `/data/rayscout-local`. Prin această procedură, trebuie să pornești manual hubul după repornire. O instalare configurată pentru acces Wi-Fi folosește implicit **`http://192.168.1.1:8090`**. Această configurație USB folosește adresa computerului redirecționată. [Sursa pornirii RayScout](https://github.com/anubisdarkwatch/RayScout/blob/v1.0.1/orbic-hub/cmd/rayscout/main.go) · [Documentația tabloului RayScout](https://github.com/anubisdarkwatch/RayScout/tree/v1.0.1#accessing-the-dashboard-pc-vs-phone)

## Încearcă tabloul de bord fără Orbic

Pe macOS sau Linux, instalează o versiune Go acceptată. Modulul necesită cel puțin Go 1.22. Descarcă și extrage sursa v1.0.1 într-un director nou, intră în `orbic-hub`, apoi compilează executabilul hubului. Folosește o configurație separată, astfel încât demonstrația să păstreze local HTTP, intrarea GPS și fișierele sesiunii. [Instalarea Go](https://go.dev/doc/install) · [Modulul RayScout](https://github.com/anubisdarkwatch/RayScout/blob/v1.0.1/orbic-hub/go.mod)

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

Deschide **`http://127.0.0.1:8090`** și așteaptă observațiile simulate. Un test pe desktop cu un Mac cu Apple Silicon a confirmat tabloul demonstrației și observațiile de exemplu. Sursa etichetată v1.0.1 raportează intern versiunea `1.0.0`, așa că identifică descărcarea după etichetă sau după digest-ul publicat. Oprește demonstrația cu **Ctrl+C**. [Pornirea demonstrației RayScout](https://github.com/anubisdarkwatch/RayScout/blob/v1.0.1/orbic-hub/cmd/rayscout/main.go)

## Începe cu hardware-ul potrivit

STS Collective oferă [unități Orbic pregătite cu selector de firmware](https://stscollective.com/discount/SIMEONONSECURITY?redirect=%2Fproducts%2Forbic-rc400l-rayhunter-firmware-condition). Caută RayScout când oferta menționează DagShell. Dacă vrei să instalezi singur hubul, verifică eticheta RC400L și accesul administrativ USB existent înainte să comanzi. Folosește **SIMEONONSECURITY** pentru o reducere de până la 20% la articole eligibile.

Citește [ce adaugă RayScout la Rayhunter](/articles/rayscout-orbic-rc400l-rf-monitoring/) înainte să adaugi senzori sau exporturi. Folosește [ghidul laboratorului de confidențialitate Orbic](/articles/orbic-rc400l-rayhunter-dagshell-rayscout-privacy-lab/) pentru a verifica toate cele trei servicii sau [ghidul de depanare Rayhunter](/articles/advanced-rayhunter-techniques-troubleshooting-2026/) pentru diagnosticarea înregistrărilor și a dispozitivului.
