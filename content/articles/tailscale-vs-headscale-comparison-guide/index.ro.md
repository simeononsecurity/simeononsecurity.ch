---
title: "Tailscale comparat cu Headscale"
date: 2026-05-24
lastmod: 2026-12-31
toc: true
draft: false
description: "Compară Tailscale și Headscale după modelul de găzduire, gestionarea identității, funcționalități, costuri, administrare și asistență pentru a alege un VPN de tip mesh bazat pe WireGuard, potrivit nevoilor tale."
genre: ["VPN", "Securitatea rețelelor", "Găzduire proprie", "WireGuard", "Zero Trust", "Rețele mesh", "Sursă deschisă", "Infrastructură cloud", "Acces la distanță", "Administrarea rețelelor"]
tags: ["tailscale comparat cu headscale", "headscale comparat cu tailscale", "vpn cu găzduire proprie", "vpn wireguard", "vpn de tip mesh", "rețele zero trust", "alternativă la tailscale", "configurare headscale", "comparație între vpn-uri", "vpn cu sursă deschisă", "tarife tailscale", "funcționalități headscale", "rețea mesh wireguard", "rețea privată", "performanță vpn", "funcționalități tailscale", "instalare headscale", "rețele mesh", "acces securizat la distanță", "securitate vpn", "coordonarea rețelei", "tailnet", "implementare vpn", "vpn pentru companii", "vpn pentru laboratorul de acasă", "rețele cu găzduire proprie", "cost tailscale", "headscale docker", "administrare vpn", "server de coordonare wireguard"]
cover: "/img/cover/tailscale-vs-headscale-comparison-guide.webp"
coverAlt: "O ilustrație a unei rețele mesh, cu dispozitive legate prin linii luminoase pe un fundal întunecat. Dispozitivele apar ca pictograme stilizate în culori vii, care reprezintă conexiuni securizate."
coverCaption: ""
---

## Introducere

**Tailscale** administrează serviciul de coordonare pentru rețeaua ta VPN de tip plasă, bazată pe [WireGuard](https://www.wireguard.com/). **Headscale** îți permite să rulezi propriul server de coordonare compatibil și să folosești în continuare clienții Tailscale pe dispozitive. Alegi între un serviciu administrat de furnizor și răspunderea directă pentru server, date și recuperare.

Ambele configurații acceptă conexiuni directe între noduri. Dacă nodurile au nevoie de un releu, traseul traficului depinde de configurația releelor și de serverele la care au acces ambele dispozitive.

______

## Cum funcționează rețelele VPN de tip mesh și WireGuard

Înainte de comparație, merită să înțelegi tehnologia pe care se bazează cele două soluții:

### Ce este WireGuard?

**WireGuard** este un protocol VPN modern, de înaltă performanță, care oferă:
- **Performanță excepțională:** De până la 10 ori mai rapid decât OpenVPN
- **Suprafață minimă de atac:** Doar aproximativ 4.000 de linii de cod, față de peste 100.000 în OpenVPN
- **Criptografie modernă:** Curve25519, ChaCha20, Poly1305
- **Integrare în nucleul Linux:** Începând cu Linux 5.6 (2020)

### Ce este un VPN de tip mesh?

Un **VPN de tip mesh** stabilește conexiuni directe între dispozitive, fără a direcționa tot traficul printr-un server central:
- **Conexiuni directe:** Dispozitivele se conectează direct între ele când este posibil
- **Traversare NAT:** Traversează automat firewallurile și dispozitivele NAT
- **Latență redusă:** Evită salturile inutile prin servere centrale
- **Performanță mai bună:** Folosește întreaga lățime de bandă disponibilă între dispozitive

### Rolul serverelor de coordonare

WireGuard este un protocol. Pentru a crea un VPN de tip mesh, ai nevoie de un **server de coordonare** (sau plan de control) care:
- Gestionează autentificarea și autorizarea dispozitivelor
- Distribuie cheile publice ale nodurilor
- Facilitează traversarea NAT și descoperirea celorlalte dispozitive
- Gestionează politicile de control al accesului
- Asigură rezoluția DNS în rețea

Atât **Tailscale**, cât și **Headscale** oferă servere de coordonare care îndeplinesc aceste sarcini.

______

## Tailscale și Headscale: prezentare generală

| Criteriu | Tailscale | Headscale |
| --- | --- | --- |
| **Plan de control** | Tailscale găzduiește și întreține serviciul | Tu găzduiești și întreții serverul |
| **Licențiere** | Serviciu găzduit cu componente client cu sursă deschisă | Server sub licența BSD 3-Clause |
| **Aplicații client** | Clienți Tailscale | Clienți Tailscale compatibili |
| **Domeniul rețelei** | Rețea tailnet administrată din consola de administrare | O rețea tailnet pentru fiecare server Headscale |
| **Costuri** | Tarife de abonament și de utilizare, după caz | Găzduire, lățime de bandă și timpul echipei |

______

{{< section-alias "planuri-și-stadiul-dezvoltării" "planurile-tailscale-2026" "stadiul-headscale-2026" >}}

## Comparație detaliată a funcționalităților

Tabelele compară serviciul găzduit de Tailscale cu **Headscale v0.29.9**. Verifică limitele abonamentului Tailscale și ale platformei client. Când implementezi Headscale, consultă documentația versiunii instalate pe server și testează clienții și politicile pe care intenționezi să le folosești. [Documentația funcțiilor Tailscale](https://tailscale.com/docs/features) · [Lista funcțiilor pentru Headscale v0.29.9](https://github.com/juanfont/headscale/blob/v0.29.9/docs/about/features.md)

### Funcționalități de bază ale rețelei

| Funcție | Tailscale | Headscale v0.29.9 |
| --- | --- | --- |
| **Rețea de tip plasă WireGuard și traversarea NAT** | Disponibile | Disponibile prin clienții Tailscale |
| **Rutere de subrețea și noduri de ieșire** | Disponibile | Disponibile |
| **Comutarea rutelor în caz de defecțiune** | Rutere redundante anunță același prefix | Comutare la o rută cu același prefix. Planifică separat recuperarea serverului de control |
| **MagicDNS și DNS divizat** | Disponibile | Disponibile, cu posibilitatea de a adăuga înregistrări DNS |
| **IPv4 și IPv6** | Disponibile | Disponibile |

Consultă [comutarea rutelor în caz de defecțiune în Headscale](https://headscale.net/stable/ref/routes/#high-availability).

### Controlul accesului și securitate

| Funcție | Tailscale | Headscale v0.29.9 |
| --- | --- | --- |
| **Liste de control al accesului (ACL), Grants și etichete** | Disponibile | Disponibile, cu limite privind sintaxa politicilor |
| **Furnizor de identitate** | Autentificare gestionată prin furnizorii compatibili | Înregistrare prin OIDC. Informațiile despre grupuri transmise prin OIDC nu completează grupurile din ACL |
| **Reguli bazate pe starea de securitate a dispozitivelor** | Atributele disponibile depind de abonament | Indisponibile |
| **Tailnet Lock** | Disponibil | Indisponibil |

Consultă [limitele politicilor Headscale](https://headscale.net/stable/ref/policy/), [suportul OIDC în Headscale](https://headscale.net/stable/ref/oidc/) și [Tailnet Lock în Tailscale](https://tailscale.com/docs/features/tailnet-lock).

### Gestionare și administrare

| Funcție | Tailscale | Headscale v0.29.9 |
| --- | --- | --- |
| **Administrare** | Consolă de administrare găzduită și API REST | Linie de comandă a serverului, API REST și API gRPC. Interfețele web ale comunității sunt proiecte separate |
| **Clienți mobili** | Tailscale pentru Android și iOS | Aceleași aplicații, configurate pentru un server de coordonare propriu |
| **Jurnale ale fluxurilor de rețea** | Disponibile pentru abonamentele eligibile | Indisponibile. Pentru diagnosticare, folosește jurnalele serverului și ale clienților |

Consultă [documentația API pentru Headscale](https://headscale.net/stable/ref/api/) și [jurnalele fluxurilor de rețea în Tailscale](https://tailscale.com/docs/features/logging/network-flow-logs).

### Funcționalități avansate

| Funcție | Tailscale | Headscale v0.29.9 |
| --- | --- | --- |
| **Tailscale SSH** | Disponibil pe clienții compatibili | Disponibil. Verifică platforma client și politica SSH |
| **Taildrop și Taildrive** | Disponibile | Disponibile |
| **Serve și Funnel** | Partajare privată prin Serve și partajare publică prin Funnel | Ambele funcții sunt indisponibile în această versiune |
| **DERP** | Lista releelor Tailscale, cu opțiunea de a folosi relee proprii | Lista releelor Tailscale în mod implicit, cu opțiunea de a folosi un releu DERP integrat sau propriu |
| **Peer Relay** | Necesită un dispozitiv de retransmisie configurat și accesibil | Disponibil cu clienți compatibili și o politică de retransmisie |

______

## Comparația costurilor (2026)

### Tarifele Tailscale

Verifică limitele pentru utilizatori și resurse, funcțiile disponibile și condițiile de facturare din abonamentul curent. Abonamentul **Personal** este gratuit pentru uz personal. Acesta include până la șase utilizatori, un număr nelimitat de dispozitive ale utilizatorilor și o cotă separată pentru resursele etichetate. Dimensionează implementările plătite după condițiile abonamentului aplicabil. [Tarifele Tailscale](https://tailscale.com/pricing)

### Costurile Headscale

Headscale nu percepe o taxă pentru licența software. Include în buget **găzduirea, lățimea de bandă a releelor, monitorizarea, copiile de rezervă și timpul echipei**. Când compari costul total, include și lucrările de recuperare și orice infrastructură separată de identitate sau retransmisie.

______

## Comparația performanței

{{< section-alias "teste-de-performanță-în-condiții-reale-2026" "teste-de-debit-conexiuni-directe-între-dispozitive" "teste-de-latență" >}}

### Latență și debit

**Conexiunile directe** transportă traficul WireGuard de la un nod la altul prin UDP. Dacă păstrezi aceleași noduri, versiuni de client și condiții de rețea, schimbarea serverului de coordonare nu este suficientă pentru a anticipa o diferență de viteză. Procesoarele nodurilor, capacitatea traseului și condițiile de rețea influențează în continuare rezultatul. Căile directe au de obicei latență mai mică și debit mai mare, deoarece evită trecerea prin releu. [Tipurile de conexiuni Tailscale](https://tailscale.com/docs/reference/connection-types)

**Conexiunile prin releu** transportă același trafic criptat de la un capăt la altul printr-un alt dispozitiv. Clienții Tailscale încep de obicei prin **DERP**, apoi încearcă o conexiune directă prin UDP. Dacă legătura directă eșuează, folosesc un **Peer Relay** configurat, dacă este disponibil și accesibil. În caz contrar, continuă să folosească DERP. Distanța, lățimea de bandă disponibilă și sarcina releului influențează latența și debitul. În mod implicit, Headscale folosește lista releelor DERP de la Tailscale. Poți adăuga relee integrate sau proprii. Dacă elimini toate celelalte relee, singurul server DERP integrat devine un punct unic de defecțiune. [Configurarea DERP în Headscale](https://headscale.net/stable/ref/derp/)

Pentru a compara traseele din rețeaua ta, rulează `tailscale ping <peer>` și verifică `tailscale status` în timpul transferului. Dacă după primul răspuns prin DERP primești un răspuns direct, traseul s-a schimbat. Repetă același transfer între aceleași noduri, cu aceleași versiuni ale clienților și în aceeași direcție. Notează separat timpul dus-întors și debitul pentru fiecare traseu confirmat. Dacă traficul continuă să treacă prin releu, rulează `tailscale netcheck` la ambele capete. [Referința comenzilor Tailscale](https://tailscale.com/docs/reference/tailscale-cli)

{{< section-alias "consum-de-resurse" >}}

### Scalabilitate

Headscale recomandă **SQLite**. Suportul pentru PostgreSQL este în regim de întreținere. Dimensionează implementarea pe baza unui proiect-pilot care reflectă numărul de noduri, modificările rutelor, înlocuirea dispozitivelor și traficul prin relee. [Întrebări frecvente despre Headscale](https://headscale.net/stable/about/faq/)

______

## Comparația securității

### Securitatea infrastructurii

| Criteriu | Tailscale | Headscale |
| --- | --- | --- |
| **Securitatea serverului de control** | Tailscale întreține serviciul găzduit | Tu securizezi gazda, TLS, configurația și accesul administrativ |
| **Traficul dintre noduri** | WireGuard criptează datele utile de la un capăt la altul | Aceeași criptare WireGuard pe partea clienților |
| **Autorizarea nodurilor** | Când activezi Tailnet Lock, acesta adaugă semnături de la nodurile de încredere | Tailnet Lock este indisponibil |

### Aspecte legate de confidențialitate

Headscale îți permite să alegi unde stochezi **baza de date de coordonare**. Ia în calcul și metadatele prelucrate de furnizorul de identitate, furnizorul de infrastructură și orice releu terț pe care îl folosești. De exemplu, lista implicită de relee DERP trimite clienții tot către releele Tailscale când aceștia au nevoie de DERP. Nodurile criptează datele utile de la un capăt la altul atât pe traseele directe, cât și pe cele prin relee. [Configurarea DERP în Headscale](https://headscale.net/stable/ref/derp/) · [Tipurile de conexiuni Tailscale](https://tailscale.com/docs/reference/connection-types)

______

## Comparația configurării și a implementării

### Configurarea Tailscale

**Timp necesar:** 5-10 minute

1. **Creează un cont** pe [tailscale.com](https://tailscale.com/)
2. **Instalează clientul** pe fiecare dispozitiv (printr-o singură comandă sau prin descărcarea aplicației)
3. **Autentifică-te** prin OAuth (Google, Microsoft, GitHub etc.)
4. **Configurează ACL-urile** (opțional, și mai târziu)
5. **Gata!** Rețeaua funcționează imediat

**Exemplu de instalare (Linux):**

> **Verifică scriptul de instalare înainte de a-l rula.** Descarcă-l într-un fișier temporar, inspectează-l și confirmă distribuția sistemului gazdă și sursa pachetului. După instalare, rulează `tailscale version` și `tailscale status` pentru a verifica rezultatul. Dacă instalarea eșuează, elimină pachetul cu managerul de pachete al distribuției și restabilește starea anterioară a pachetului folosind copia de rezervă a sistemului.

```bash
curl -fsSL https://tailscale.com/install.sh -o /tmp/tailscale-install.sh
less /tmp/tailscale-install.sh
sh /tmp/tailscale-install.sh
sudo tailscale up
```

### Configurarea Headscale

**Timp necesar:** 30-90 de minute (la prima configurare)

1. **Pregătește serverul** (VPS cu adresă IP publică, recomandat cel puțin 1GB RAM)
2. **Configurează DNS** (înregistrare A care indică serverul)
3. **Instalează Headscale** (prin managerul de pachete sau Docker)
4. **Configurează Headscale** (în config.yaml, cu URL-ul serverului, baza de date etc.)
5. **Configurează certificatele TLS** (se recomandă Let's Encrypt)
6. **Pornește serviciul Headscale**
7. **Creează utilizatori** din linia de comandă: `headscale users create alice`
8. **Instalează clientul Tailscale** pe fiecare dispozitiv
9. **Configurează clienții** să folosească serverul de coordonare personalizat
10. **Înregistrează nodurile** prin autentificare web sau prin chei de preautentificare
11. **Configurează ACL-urile** (fișierul policy.json)

**Exemplu de instalare Headscale (Ubuntu):**
```bash
# Instalează Headscale
curl -fsSL https://github.com/juanfont/headscale/releases/download/v0.29.9/headscale_0.29.9_linux_amd64.deb -o headscale.deb
sudo apt install ./headscale.deb

# Configurează Headscale
sudo nano /etc/headscale/config.yaml
# Setează server_url la https://headscale.example.com

# Pornește serviciul
sudo systemctl enable --now headscale

# Creează un utilizator
headscale users create myuser

# Pe mașina clientului
sudo tailscale up --login-server=https://headscale.example.com
```

Pentru a înregistra un dispozitiv fără OIDC, deschide adresa URL de înregistrare afișată de client și aprobă dispozitivul pe server. [Autentificarea web în Headscale](https://headscale.net/stable/ref/registration/#web-authentication)

**Soluția mai ușor de configurat:** Configurarea inițială este mult mai simplă în **Tailscale**.

______

## Complexitatea administrării

### Administrarea de zi cu zi

| Sarcină | Tailscale | Headscale |
| --- | --- | --- |
| **Actualizări** | Tailscale actualizează planul de control găzduit. Tu gestionezi actualizările clienților și ale dispozitivelor | Tu actualizezi Headscale, gazda acestuia și clienții |
| **Copii de rezervă** | Tailscale răspunde de copiile de rezervă ale platformei sale. Tu păstrezi copii ale politicii tailnet și ale setărilor de implementare | Tu faci copii de rezervă ale bazei de date, configurației, politicilor și cheilor serverului |
| **Recuperare** | Tailscale își restabilește serviciul. Tu restabilești accesul prin furnizorul de identitate și recuperezi dispozitivele, apoi verifici rutele și politicile | Tu restaurezi starea serviciului de coordonare și releele găzduite de tine, apoi verifici clienții, rutele și politicile |

### Efortul de întreținere

**Tailscale.** Păstrează o copie a politicii tailnet și un plan de recuperare pentru furnizorul de identitate, dispozitivele terminale, ruterele de subrețea și nodurile de ieșire. Dacă serviciul de coordonare se întrerupe, dispozitivele active care au starea în memoria cache și chei valabile se pot conecta în continuare la nodurile cunoscute. Înregistrarea dispozitivelor noi și modificarea politicilor depind de serviciul de coordonare. [Documentația politicii tailnet](https://tailscale.com/docs/features/tailnet-policy-file) · [Comportamentul Tailscale când serviciul de coordonare este indisponibil](https://tailscale.com/docs/reference/coordination-server-down) · [Securitatea platformei Tailscale](https://tailscale.com/security)

**Headscale.** Înainte de actualizare, oprește serviciul și salvează copii de rezervă ale bazei de date și ale configurației pe altă gazdă. Include fișierele cu politici stocate separat, cheile serverului și secretele TLS sau OIDC păstrate în afara directoarelor standard. Parcurge în ordine versiunile minore stabile specificate în documentație. Folosește cea mai recentă versiune de corecție pentru fiecare și verifică în notele de lansare modificările de configurație. Înainte de a te baza pe copia de rezervă, verifică dacă poți restaura baza de date și configurația corespunzătoare aceluiași moment. După recuperare, verifică înregistrarea, regulile de acces, rutele, DNS și o conexiune prin releu. [Ghidul Headscale pentru actualizări și copii de rezervă](https://headscale.net/stable/setup/upgrade/)

Dacă administrezi planul de control, exersează [salvarea și restaurarea Headscale pe un server de înlocuire](/articles/headscale-backup-restore-drill/).

**Monitorizare.** Desemnează o persoană care să verifice accesibilitatea planului de control, expirarea certificatelor TLS și eșecurile copiilor de rezervă. Trimite alertele printr-un canal independent de serverul Headscale. Păstrează privat [punctul de acces la metricile Headscale](https://headscale.net/stable/ref/debug/).

______

## Recomandări în funcție de situație

### Alege Tailscale dacă:

Alege **Tailscale** dacă vrei ca furnizorul să administreze planul de control, dacă ai nevoie de funcții precum Tailnet Lock sau Funnel ori dacă îți trebuie un contract de asistență comercială. Verifică ce permite abonamentul și desemnează o persoană care să răspundă de actualizarea clienților și recuperarea dispozitivelor terminale.

### Alege Headscale dacă:

Alege **Headscale** dacă vrei să găzduiești baza de date de coordonare și ai un administrator care va aplica remedierile pe server, va menține accesul la relee și va testa recuperarea. Înainte de migrare, testează într-un proiect-pilot toate funcțiile și platformele client de care ai nevoie.

### Abordare hibridă: folosește ambele soluții

Unele organizații folosesc **ambele soluții**:

1. **Tailscale pentru producție** - Infrastructură critică, cu SLA și asistență
2. **Headscale pentru dezvoltare și testare** - Medii de dezvoltare cu cost redus
3. **Tailscale pentru utilizatorii fără experiență tehnică** - Angajații se conectează ușor
4. **Headscale pentru echipele tehnice** - Ingineri obișnuiți cu găzduirea proprie

______

## Scenarii de migrare

### Migrarea de la Tailscale la Headscale

**Motivație:** Reducerea costurilor, suveranitatea datelor, mai mult control

**Pași:**
1. Implementează serverul Headscale și verifică dacă funcționează
2. Testează Headscale pe o parte dintre dispozitivele necritice
3. Exportă ACL-urile din Tailscale și adaptează-le pentru Headscale
4. Migrează treptat dispozitivele către serverul de coordonare Headscale
5. Actualizează configurațiile DNS și rutele către subrețele
6. Închide abonamentul Tailscale

**Dificultăți:**
- Nu există un instrument de migrare automată
- Trebuie să autentifici din nou toate dispozitivele
- Sintaxa ACL este compatibilă, dar trebuie testată

**Timp necesar:** 5-20 de ore, în funcție de complexitate

### Migrarea de la Headscale la Tailscale

**Motivație:** Mai puțin efort de administrare, funcționalități pentru companii, asistență mai bună

**Pași:**
1. Creează un cont Tailscale și configurează ACL-urile
2. Instalează clienții Tailscale (îi poți înlocui pe cei existenți pe același dispozitiv)
3. Autentifică fiecare dispozitiv în rețeaua tailnet găzduită pe care vrei să o folosești. În interfețele de linie de comandă compatibile, rulează `tailscale login --login-server=https://controlplane.tailscale.com`
4. Verifică starea conexiunilor și regulile de acces
5. Scoate din funcțiune serverul Headscale

**Dificultăți:**
- Trebuie să autentifici din nou toate dispozitivele
- Unii utilizatori ar putea avea nevoie de conturi Tailscale (prin e-mail sau SSO)
- Gestionarea schimbării și informarea utilizatorilor

**Timp necesar:** 2-8 ore, în funcție de dimensiunea rețelei

______

## Comunitate și ecosistem

### Ecosistemul Tailscale

| Resursă | Disponibilitate |
|----------|--------------|
| **Documentație oficială** | ✅ Detaliată și bine întreținută |
| **Forumul comunității** | ✅ Forum activ, cu participarea echipei Tailscale |
| **Server Discord** | ✅ Foarte activ, echipa răspunde prompt |
| **GitHub Issues** | ❌ Sursă închisă (feedback prin forum) |
| **Stack Overflow** | ✅ Etichetă activă, cu peste 2.000 de întrebări |
| **Tutoriale YouTube** | ✅ Conținut oficial și creat de comunitate |
| **Integrări** | ✅ Docker, Kubernetes, Terraform, Synology, QNAP etc. |

### Ecosistemul Headscale

| Resursă | Disponibilitate |
|----------|--------------|
| **Documentație oficială** | ✅ Bună, întreținută de comunitate |
| **Forumul comunității** | ⚠️ GitHub Discussions ține loc de forum |
| **Server Discord** | ✅ Server activ al comunității |
| **GitHub Issues** | ✅ Sursă deschisă, sistem activ de urmărire a problemelor (peste 38.900 de stele) |
| **Stack Overflow** | ⚠️ Comunitate mai mică (~100 de întrebări) |
| **Tutoriale YouTube** | ⚠️ Conținut creat de comunitate |
| **Interfețe web** | ⚠️ Mai multe opțiuni dezvoltate de comunitate (Headscale-UI, Headplane, ouroboros) |
| **Operator Kubernetes** | ⚠️ Operator întreținut de comunitate |

**Dimensiunea comunității (2026):**
- **Tailscale:** Peste 100.000 de membri activi în comunitate, cu sprijinul unei companii bine finanțate
- **Headscale:** Peste 10.000 de membri activi în comunitatea proiectului cu sursă deschisă

______

## Exemple de configurare avansată

### Headscale cu Docker Compose

```yaml
version: '3'
services:
  headscale:
    image: headscale/headscale:0.29.9
    container_name: headscale
    restart: unless-stopped
    ports:
      - "127.0.0.1:8080:8080"  # API/web
      - "443:443"              # HTTPS
      - "3478:3478/udp"        # STUN
    volumes:
      - ./config:/etc/headscale
      - ./data:/var/lib/headscale
    command: serve
    environment:
      - TZ=UTC
```

### Exemplu de reguli ACL pentru Headscale

```json
{
  "groups": {
    "group:admin": ["alice@", "bob@"],
    "group:developers": ["charlie@", "diana@"]
  },
  "hosts": {
    "production-db": "100.64.0.10/32",
    "staging-db": "100.64.0.20/32"
  },
  "acls": [
    {
      "action": "accept",
      "src": ["group:admin"],
      "dst": ["*:*"]
    },
    {
      "action": "accept",
      "src": ["group:developers"],
      "dst": ["staging-db:5432", "autogroup:self:*"]
    }
  ]
}
```

### Configurarea clientului Tailscale cu Headscale

```bash
# Linux
sudo tailscale up \
  --login-server=https://headscale.example.com \
  --accept-routes \
  --advertise-tags=tag:server

# Cu o cheie de preautentificare
headscale preauthkeys create --user engineering --expiration 1h

sudo tailscale up \
  --login-server=https://headscale.example.com \
  --authkey=<YOUR_AUTH_KEY>
```

______

## Depanarea problemelor frecvente

### Probleme în Tailscale

| Problemă | Soluție |
|---------|----------|
| **Conexiunea la serverul de coordonare eșuează** | Verifică firewallul și conexiunea la internet |
| **Conexiunea directă eșuează** | Verifică ambele dispozitive cu `tailscale netcheck`. Folosește `tailscale status` pentru a vedea ce cale cu releu este în uz |
| **Latență ridicată** | Verifică dacă s-a stabilit o conexiune directă, fără retransmisie |
| **Cheia a expirat** | Autentifică-te din nou sau dezactivează expirarea cheilor din consola de administrare |
| **ACL-ul blochează traficul** | Verifică regulile ACL și testează configurația |

### Probleme în Headscale

| Problemă | Soluție |
|---------|----------|
| **Nodurile nu se înregistrează** | Verifică dacă URL-ul Headscale este accesibil și verifică certificatul TLS |
| **Rezoluția DNS eșuează** | Verifică dacă ai configurat corect MagicDNS în config.yaml |
| **Serverul de retransmisie DERP nu funcționează** | Verifică dacă portul STUN (3478/udp) este deschis și dacă DERP este configurat corect |
| **Nodurile sunt deconectate după repornire** | Verifică dacă ai configurat clienții să pornească odată cu sistemul |
| **Modificările ACL nu se aplică** | Reîncarcă Headscale: `systemctl reload headscale` |
| **Baza de date este coruptă** | Restaurează baza de date și configurația corespunzătoare dintr-o copie de rezervă verificată |

### Comenzi de diagnosticare

```bash
# Diagnosticare Tailscale
tailscale status
tailscale netcheck
tailscale ping <hostname>
tailscale debug derp

# Diagnosticare Headscale
headscale nodes list
headscale nodes list-routes
journalctl -u headscale -f  # Afișează jurnalele
```

______

## Bune practici de securitate

### Pentru ambele soluții

1. **Activează expirarea cheilor** - Impune reautentificarea periodică
2. **Aplică principiul privilegiului minim** - Acordă prin ACL-uri accesul minim necesar
3. **Etichetează nodurile de infrastructură** - Separă dispozitivele utilizatorilor de servere
4. **Activează MFA** - Cere autentificare multifactor pentru conectarea utilizatorilor
5. **Verifică jurnalele** - Consultă jurnalele de audit și de diagnosticare disponibile în configurația ta
6. **Menține clienții la zi** - Aplică rapid corecțiile de securitate

### Măsuri de securitate specifice Headscale

1. **Consolidează securitatea sistemului de operare al serverului** - Urmează recomandările CIS și dezactivează serviciile inutile
2. **Folosește Let's Encrypt** - Automatizează gestionarea certificatelor TLS
3. **Configurează fail2ban** - Împiedică tentativele de autentificare prin forță brută
4. **Fă periodic copii de rezervă** - Automatizează copierea bazei de date într-o locație separată
5. **Aplică rapid actualizările** - Urmărește versiunile Headscale care includ corecții de securitate
6. **Segmentează rețeaua** - Izolează serverul Headscale într-un VLAN de administrare
7. **Activează firewallul** - Expune doar porturile necesare (443, 3478/udp)

______

## Concluzie

Alege **Tailscale** pentru un serviciu de coordonare administrat de furnizor sau **Headscale** dacă vrei să răspunzi de coordonare și recuperare. Decide în funcție de funcțiile de care ai nevoie și de traseele folosite în practică de dispozitivele tale. Înainte de schimbare, testează câte o conexiune reprezentativă din fiecare rețea.

______

## Referințe și resurse

1. [Site-ul oficial Tailscale](https://tailscale.com/)
2. [Documentația Tailscale](https://tailscale.com/kb/)
3. [Documentația oficială Headscale](https://headscale.net/)
4. [Depozitul Headscale pe GitHub](https://github.com/juanfont/headscale)
5. [Site-ul oficial WireGuard](https://www.wireguard.com/)
6. [Blogul Tailscale - Cum funcționează Tailscale](https://tailscale.com/blog/how-tailscale-works/)
7. [Arhitectura Zero Trust a NIST](https://csrc.nist.gov/publications/detail/sp/800-207/final)
8. [Lucrarea tehnică despre WireGuard](https://www.wireguard.com/papers/wireguard.pdf)
