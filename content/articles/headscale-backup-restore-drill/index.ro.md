---
title: "Backup și restaurare Headscale pe un server de înlocuire"
date: 2026-12-29
lastmod: 2026-12-29
toc: true
draft: false
description: "Salvează Headscale cu SQLite, restaurează copia pe o gazdă izolată și verifică reconectarea, DNS și rutele."
genre: ["Securitatea rețelelor", "Găzduire proprie"]
tags: ["Headscale", "SQLite", "recuperare în caz de dezastru", "rutare de subrețea"]
cover: "/img/cover/headscale-backup-restore-drill.webp"
coverAlt: "Două carcase de server și o copie protejată a bazei de date în curs de transfer către carcasa de înlocuire."
coverCaption: ""
---

Serverul tău Headscale se defectează. Se vor reconecta dispozitivele înregistrate după ce muți copia bazei SQLite pe alt server? Restaurează împreună baza de date, configurația și cheile serverului. Apoi reactivează adresa URL de control inițială pe un server de înlocuire izolat și verifică dispozitivele față de rezultatele de referință.

Acest exercițiu de backup și restaurare Headscale îți oferă timpul de recuperare, lista verificărilor trecute de serverul de înlocuire și rezultatul revenirii la serverul inițial. Folosește date de laborator și clienți de laborator înregistrați dinainte pentru a ține exercițiul în afara rețelei tailnet de producție.

## Pregătește exercițiul de recuperare

Folosește două servere Linux sau mașini virtuale cu aceeași versiune Headscale, un nume de gazdă pentru serviciul de control rezervat laboratorului și un certificat TLS de încredere pentru acel nume. Dacă vrei să păstrezi proprietarii fișierelor după ID-urile numerice, folosește pe ambele servere aceleași ID-uri pentru utilizatorul și grupul serviciului. Notează versiunea și tipul de instalare. Comenzile de mai jos presupun un pachet Linux standard cu systemd. Dacă folosești containere, oprește containerul Headscale și fă o copie a configurației și a datelor montate pe server. [Cerințe de instalare Headscale](https://headscale.net/stable/setup/requirements/)

Ține ambele servere, clienții, routerul de subrețea și serviciul de test într-un laborator izolat. Pune serviciul de test într-o subrețea la care clienții nu au acces direct. Restricționează accesul la infrastructura externă. Folosește un releu de laborator dacă topologia o cere. Înregistrează mai întâi cei doi clienți de test și routerul de subrețea pe serverul sursă. Păstrează intactă starea lor locală Tailscale pe tot parcursul exercițiului.

Înainte de a opri serverul sursă, notează **ID-ul și adresa IP din tailnet** ale fiecărui nod, numele MagicDNS al unui nod pereche și o rută de subrețea aprobată. Confirmă că un client ajunge la serviciul care ascultă și că accesul celuilalt este respins. De pe clientul respins, confirmă că o probă separată permisă către același server de aplicație reușește prin router, de exemplu o cerere către un al doilea port. Repetă toate cele trei probe după comutare și după revenire.

## Fă o copie pentru SQLite și identitatea serverului

Păstrează împreună **componentele aceleiași copii de siguranță**. Găsește căile în configurația instalării active înainte de a crea arhiva.

| Ce incluzi | Ce verifici |
|---|---|
| SQLite și directorul de date | Calea configurată către baza de date, fișierele jurnal, dacă există, și cheia Noise. Include cheia releului încorporat dacă acesta este activat. |
| Configurație și politică | Include politica dacă este stocată într-un fișier și eventualul fișier cu înregistrări DNS suplimentare. Politica stocată în baza de date se copiază odată cu SQLite. Salvează separat fișierele referite din afara directoarelor standard. |
| Dependențele punctului de acces | Păstrează configurația proxy-ului invers, materialul TLS de încredere sau procedura de emitere și înregistrarea DNS de laborator. Documentează setările specifice ale serviciului, regulile paravanului de protecție și cine gestionează fiecare dependență. |

[Instrucțiunile Headscale pentru copii de siguranță](https://headscale.net/stable/setup/upgrade/) indică să oprești serviciul și să copiezi ambele directoare standard. Oprește și orice alt proces care scrie în baza de date. În modul de jurnalizare înainte de scriere (WAL) al SQLite, o modificare confirmată se poate afla încă în WAL. Păstrează orice fișier WAL rămas alături de baza de date corespunzătoare. [Jurnalizarea înainte de scriere în SQLite](https://sqlite.org/wal.html)

Pe serverul sursă, folosește un cont cu acces la sudo. Aceste comenzi creează un director privat și arhivează căile standard. Dacă o cale din copie este o legătură simbolică, salvează și destinația ei. Comenzile de backup se opresc la prima eroare. Dacă eșuează după oprirea Headscale, investighează eroarea și repornește serverul sursă înainte de a reprograma exercițiul.

```bash
(
  set -e
  umask 077
  backup_dir=$(mktemp -d)
  printf '%s\n' "$backup_dir"
  sudo systemctl stop headscale
  sudo tar --numeric-owner -C / -cpf - etc/headscale var/lib/headscale \
    > "$backup_dir/headscale.tar"
  cd "$backup_dir"
  sha256sum headscale.tar > headscale.tar.sha256
  tar -tf headscale.tar
)
```

Compară lista de fișiere din arhivă cu inventarul. Stochează arhiva, suma de verificare și dependențele salvate separat în afara serverului, într-un spațiu criptat cu acces restricționat. O sumă de verificare detectează modificările accidentale când o compari cu o copie de încredere. Arhiva conține chei private și ar putea conține date de autentificare. Ține serverul sursă oprit pe durata comutării și păstrează-i starea inițială pentru revenire.

## Restaurează pe serverul de înlocuire

Pornește cronometrul de recuperare când declari serverul sursă indisponibil. Include în timpul măsurat preluarea arhivei și pregătirea serverului de înlocuire dacă au loc după acel moment. Notează dacă serverul de înlocuire era deja pregătit.

1. Copiază setul de backup într-un director privat de pe serverul de înlocuire izolat. Instalează aceeași versiune de Headscale. O actualizare Headscale poate migra baza de date, așa că programează schimbarea de versiune ca exercițiu separat. [Ordinea actualizării Headscale](https://headscale.net/stable/setup/upgrade/)
2. Oprește Headscale pe serverul de înlocuire. Mută în altă parte directoarele inițiale `/etc/headscale` și `/var/lib/headscale`, dacă există. Restaurează în directoare goale pentru a evita amestecarea fișierelor vechi de bază de date sau de jurnal cu cele restaurate.
3. Pe serverul de înlocuire, rulează comenzile următoare din directorul privat care conține copia. Extragerea are loc numai dacă verificarea sumei reușește.

   ```bash
   sha256sum -c headscale.tar.sha256 &&
     sudo tar --numeric-owner -C / -xpf headscale.tar
   ```

4. Restaurează dependențele externe. Confirmă proprietarii fișierelor și accesul cu contul serviciului de pe serverul de înlocuire, inclusiv dreptul de scriere în directorul SQLite. Confirmă că există cheile și politica specificate în configurație. [Ghidul de configurare Headscale](https://headscale.net/stable/ref/configuration/) arată cum să găsești setările pentru versiunea folosită. Cât timp Headscale este oprit, copiază directorul restaurat al bazei de date într-o locație separată cu drept de scriere și rulează `PRAGMA quick_check;` pe copie din interfața SQLite în linie de comandă. Rezultatul așteptat este `ok`.
5. Redirecționează **înregistrarea DNS de control rezervată laboratorului** către înlocuitor. Păstrează aceeași valoare `server_url` și ține serverul sursă în afara punctului de acces. Lasă să expire răspunsurile DNS din memoria cache a laboratorului.
6. Pe serverul de înlocuire, validează configurația și pornește Headscale. Oprește-te și investighează dacă oricare dintre comenzi eșuează.

   ```bash
   sudo headscale configtest &&
     sudo systemctl start headscale
   ```

7. Confirmă de pe clienți că numele de gazdă al serviciului de control îi duce la serverul de înlocuire și că certificatul său TLS este de încredere. Apoi examinează jurnalele serverului de înlocuire și listele de noduri și rute. Verificarea integrității bazei de date și aceste comenzi pe server îți oferă o evaluare inițială. Probele de pe clienți stabilesc dacă rețeaua restaurată funcționează.

   ```bash
   sudo journalctl -u headscale -n 50 --no-pager
   sudo headscale nodes list
   sudo headscale nodes list-routes
   ```

## Verifică reconectarea, DNS-ul, rutele și politica

Folosește ambii clienți deja înregistrați. Dacă trebuie să forțezi sesiuni noi, repornește serviciile Tailscale de pe clienți fără să închizi sesiunile de autentificare și fără a înregistra clienții din nou. Notează orice intervenție necesară pe clienți. Traficul dintre noduri și politica anterioară pot rămâne active în timpul unei întreruperi a serverului de control, deoarece clienții păstrează starea rețelei în memoria cache. Confirmă sesiunile de control noi pe serverul de înlocuire înainte de a număra reconectările. [Comportamentul Tailscale când serverul de coordonare nu este disponibil](https://tailscale.com/docs/reference/coordination-server-down)

| Verificare | Dovezi de înregistrat |
|---|---|
| **Reconectare** | Serverul de înlocuire indică activitate recentă a clienților. Compară ID-urile și adresele IP inițiale ale nodurilor. Notează câți clienți s-au reconectat din total și dacă a fost nevoie de o nouă autentificare. |
| **DNS** | Rulează `getent ahostsv4` cu numele MagicDNS complet al nodului pereche de pe un client Linux. Compară răspunsul cu adresa IP notată pentru acel nod. Dacă folosești DNS divizat sau înregistrări suplimentare, trimite câte o interogare pentru fiecare tip folosit. [DNS în Headscale](https://headscale.net/stable/ref/dns/) |
| **Rută de subrețea** | Compară prefixele aprobate și cele servite efectiv cu `headscale nodes list-routes`. De pe clientul autorizat, trimite o cerere către aplicația din spatele routerului și verifică corpul răspunsului. Clienții Linux trebuie să aibă activată acceptarea rutelor. [Rute de subrețea în Headscale](https://headscale.net/stable/ref/routes/) |
| **Politică de acces** | Deschide o conexiune nouă de la fiecare client către același serviciu care ascultă. Cererea permisă ar trebui să reușească, iar cea respinsă să eșueze în intervalul de așteptare ales. Confirmă ruta clientului neautorizat și efectuează o probă separată permisă înainte de a atribui eșecul politicii. [Politica de acces în Headscale](https://headscale.net/stable/ref/policy/) |

Pentru verificarea unui serviciu, folosește un URL de test din spatele routerului, cu un răspuns cunoscut. Înlocuiește adresa și portul din exemplu cu valorile din laborator. Rulează comanda de pe fiecare client și notează rezultatul. Depășirea timpului de așteptare nu identifică singură cauza.

```bash
curl --fail --silent --show-error --max-time 5 http://192.0.2.10:8080/health
```

Oprește cronometrul de recuperare după ce trec toate verificările obligatorii. Notează data și ora arhivei și ultima modificare cunoscută pe serverul sursă. Verifică ce s-a întâmplat după realizarea copiei, în special eliminarea nodurilor, înregistrările noi, aprobările de rute, modificările politicii și rotațiile cheilor. Aplică remedierile necesare înainte de a expune orice serviciu de producție restaurat.

## Revino la serverul inițial

Pornește un cronometru separat când decizi să revii la serverul inițial. Oprește serverul de înlocuire și scoate-l din punctul de acces al laboratorului. Redirecționează înregistrarea DNS sau destinația proxy-ului către serverul inițial și pornește serviciul original cu datele păstrate. Așteaptă să expire răspunsurile DNS ale punctului de acces din memoria cache. Confirmă sesiunile de control noi pe instanța inițială și repetă probele pentru DNS, rute și politică înainte de a opri cronometrul de revenire.

Dacă serverul inițial nu mai există, redirecționarea DNS către acel server nu restabilește serviciul. Folosește alt server curat, copia păstrată și aceeași versiune de software. Dacă serverul de înlocuire a acceptat modificări după comutare, reconciliază-le înainte de revenire. Menține un singur server activ la punctul de acces al serviciului de control în timpul tranziției.

## Înregistrează rezultatul exercițiului

Pe 29 decembrie 2026, am efectuat exercițiul cu Headscale v0.29.9, SQLite și Tailscale v1.106.6. Am folosit spații de nume de rețea și directoare de date separate pentru instanța inițială și cea de înlocuire, într-o singură mașină virtuală Linux fără conexiune externă. O adresă IP flotantă a păstrat neschimbat URL-ul de control HTTP. Am repornit Tailscale pe nodurile înregistrate fără să le modific starea locală.

| Verificare | Rezultat observat |
|---|---|
| Reconectarea clienților | S-au reconectat 3 din 3 noduri în fiecare direcție. Ambii clienți și routerul de subrețea și-au păstrat ID-urile de nod și adresele IP din tailnet, fără o nouă autentificare. |
| MagicDNS | După restaurare și revenire, ambii clienți au rezolvat numele MagicDNS complet al routerului la adresa IP inițială din tailnet. |
| Rută de subrețea | Prefixul restaurat a rămas aprobat și activ. Clientul autorizat a ajuns la aplicația din spatele routerului după ambele comutări. |
| Politică de acces | După ambele comutări, clientul fără acces a depășit timpul de așteptare pe portul restricționat și a ajuns la un port permis al aceluiași server de aplicație. |
| Timp de recuperare | **36,01 secunde** de la declararea întreruperii până la trecerea tuturor verificărilor pe instanța de înlocuire. Verificarea sumei arhivei și cea a integrității SQLite au avut de asemenea succes. |
| Rezultatul revenirii | **72,12 secunde** pentru a reveni la instanța inițială și a trece aceleași verificări. |

Timpii provin dintr-o singură execuție completă, cu o instanță de înlocuire pregătită dinainte și o arhivă locală. Un timp de așteptare mai scurt a întrerupt o execuție anterioară în timpul probelor TCP prin router. În laborator am interogat direct MagicDNS. Integrarea cu resolverul de sistem, modificările DNS ale punctului de acces, TLS și redirecționarea prin releu necesită verificări separate.

Păstrează timpii de recuperare și de revenire împreună cu inventarul copiei de siguranță și rezultatele probelor. Folosește aceleași verificări la exercițiul următor pentru a compara timpii și a depista dacă anumite scenarii nu mai sunt acoperite. Dacă trebuie să decizi cine va administra planul de control, consultă [comparația dintre Tailscale și Headscale](/articles/tailscale-vs-headscale-comparison-guide/).
