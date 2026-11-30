---
title: "Ghid SSH: acces la distanță în siguranță, chei și transfer de fișiere"
date: 2023-06-14
lastmod: 2026-11-29
toc: true
draft: false
description: "Află ce face SSH, cum creezi chei, verifici cheile de gazdă, transferi fișiere și gestionezi setările clientului și serverului."
tags: ["SSH", "Secure Shell", "acces la distanță", "administrare la distanță", "criptare", "autentificare", "integritatea datelor", "portabilitate", "transfer de fișiere", "SCP", "SFTP", "chei SSH", "Ed25519", "configurare SSH", "gazde cunoscute", "protocol de rețea", "executare de comenzi la distanță", "OpenSSH", "autentificare în doi pași", "criptografie cu cheie publică", "adresă IP", "nume de domeniu", "terminal", "linie de comandă", "securitate", "administratori de sistem", "dezvoltatori", "metode de autentificare", "tunelare"]
cover: "/img/cover/A_cartoon_illustration_of_a_person_securely_connecting.webp"
coverAlt: "O ilustrație arată o persoană care se conectează în siguranță la un server prin SSH."
coverCaption: ""
---

**Ce este SSH și cum îl folosești?**

**SSH** (Secure Shell) este un protocol de rețea pentru autentificare la distanță criptată, executarea comenzilor, redirecționarea porturilor și transferul de fișiere. Un client SSH se conectează la un server SSH printr-o rețea neîncrezătoare. Serverul își dovedește identitatea printr-o cheie de gazdă, apoi utilizatorul se autentifică prin parolă, cheie publică sau altă metodă configurată.

[Manualul OpenBSD `ssh(1)`](https://man.openbsd.org/ssh) descrie clientul drept un instrument pentru comunicare criptată sigură între gazde neîncrezătoare. Acest ghid se concentrează pe **OpenSSH**, implementarea întâlnită în multe sisteme Linux, macOS, BSD și Windows.

{{< youtube id="Atbl7D_yPug" enable="true" >}}

**Nivel:** Începător. **Durată:** 15 minute.

## Idei principale

- SSH verifică cheia de gazdă a serverului înainte de autentificarea utilizatorului.
- O cheie Ed25519 protejată cu o expresie-parolă este punctul de pornire recomandat pentru utilizatorii noi.
- Folosește `ssh` pentru comenzi la distanță, `scp` pentru copierea fișierelor și `sftp` pentru transferuri interactive.
- Testează o cheie nouă într-o sesiune separată înainte de a dezactiva autentificarea prin parolă.

## Înainte să începi

- Instalează un client OpenSSH pe computerul local.
- Pregătește numele gazdei sau adresa IP a serverului, numele contului, portul SSH și o metodă de autentificare aprobată.
- Obține amprenta cheii de gazdă a serverului dintr-o consolă de încredere, din evidențele administratorului sau din altă sursă independentă.
- Păstrează disponibilă o autentificare existentă cu parolă sau o sesiune de consolă locală când instalezi o cheie publică ori modifici setările serverului.

Comenzile shell din acest ghid folosesc sintaxa POSIX pe Linux, macOS, BSD sau într-un mediu compatibil. Utilizatorii OpenSSH din Windows trebuie să adapteze căile fișierelor și comenzile de permisiuni pentru PowerShell sau WSL. Rulează comenzile clientului pe computerul local. Rulează comenzile serverului, inclusiv `sshd -t`, pe serverul SSH cu acces la configurație și la cheile de gazdă.

## SSH pe scurt

| Sarcină | Instrument | Rezultat |
|---------|------------|-----------|
| **Autentificare la distanță** | `ssh` | Deschide un shell sau rulează o comandă pe o gazdă la distanță |
| **Creare de chei** | `ssh-keygen` | Creează o cheie privată și cheia publică asociată |
| **Copiere de fișiere** | `scp` | Copiază fișiere printr-o conexiune SSH |
| **Transfer interactiv** | `sftp` | Navighează și transferă fișiere prin SFTP |
| **Setări client** | `~/.ssh/config` | Stochează opțiuni de conectare pentru fiecare gazdă |
| **Setări server** | `/etc/ssh/sshd_config` | Configurează demonul OpenSSH |

*Canalul criptat protejează transportul. Verifică în continuare destinația, limitează cheile și examinează fiecare comandă la distanță.*

## Avantajele SSH

SSH separă **autentificarea gazdei** de **autentificarea utilizatorului**. Clientul verifică cheia de gazdă a serverului, identitatea sa criptografică. Serverul verifică apoi parola utilizatorului, cheia publică sau altă metodă permisă.

1. **Securitate**: SSH criptează sesiunea dintre client și server. Criptarea protejează acreditările, comenzile și datele returnate în timp ce traversează o rețea neîncrezătoare.

2. **Autentificare**: SSH acceptă parole, chei publice, metode keyboard-interactive și alte metode aprobate de server. Autentificarea cu cheie publică păstrează cheia privată pe client, care dovedește la conectare că utilizatorul o deține.

3. **Integritatea datelor**: Transportul SSH protejează mesajele împotriva modificărilor nedetectate. O sesiune criptată validă depinde în continuare de verificarea corectă a cheii de gazdă.

4. **Portabilitate**: Clienții și serverele OpenSSH există pentru Linux, macOS, BSD și Windows. Același flux de lucru de bază cu `ssh`, `scp` și `sftp` funcționează pe aceste platforme.

5. **Flexibilitate**: SSH acceptă comenzi la distanță, transfer de fișiere, redirecționare de porturi și alte funcții de conectare. Folosește fiecare funcție doar pentru un scop aprobat și o destinație verificată.

| Metodă de autentificare | Avantaj | Compromis operațional |
|-------------------------|---------|-----------------------|
| **Parolă** | Familiară și ușor de implementat | Expusă la ghicire și reutilizarea acreditărilor |
| **Cheie publică** | Cheia privată rămâne pe client | Necesită planificarea ciclului de viață și a recuperării cheii |
| **Cheie publică cu expresie-parolă** | Adaugă protecție dacă fișierul cheii private este copiat | Necesită introducerea expresiei-parolă sau un agent SSH |
| **Keyboard-interactive sau autentificare multifactor (MFA)** | Adaugă o provocare controlată de server | Necesită suport din partea serverului și clientului |

***O cheie de utilizator protejată cu expresie-parolă este alegerea implicită pentru administrarea interactivă.***

## Cum folosești SSH

### Generarea cheilor SSH

Înainte de autentificarea cu cheie publică, creează o pereche de chei SSH. Perechea conține o **cheie publică** pentru contul la distanță și o **cheie privată** pentru clientul local. Plasează cheia publică în `~/.ssh/authorized_keys` al contului la distanță. Păstrează cheia privată pe client și protejeaz-o cu o expresie-parolă.

1. Instalează **OpenSSH** pe computerul local dacă lipsește. Consultă documentația oficială a sistemului de operare.

2. Deschide un terminal sau o linie de comandă și rulează exemplul RSA original:

```shell

ssh-keygen -t rsa -b 4096

```

Pentru o cheie nouă de utilizator, folosește **Ed25519** pe sistemele cu suport OpenSSH actual:

```shell
ssh-keygen -t ed25519 -C "reader@example.com"
```

Manualul OpenBSD actual indică Ed25519 drept tipul implicit când `ssh-keygen` nu primește opțiunea `-t`. Comanda RSA originală rămâne utilă pe sisteme mai vechi sau când există cerințe de compatibilitate. Indicatorul `-b` controlează dimensiunea cheii RSA. Ed25519 folosește o dimensiune fixă.

3. Când ți se solicită, introdu un nume de fișier și o expresie-parolă puternică. Apasă Enter pentru numele implicit numai dacă cheia va servi contului prevăzut. O expresie-parolă goală lasă o copie a cheii private fără protecție la stocare.

4. Perechea de chei va fi generată. Cheia publică se termină în `.pub`. Cheia privată nu are extensie și trebuie păstrată secretă.

Instalează cheia publică printr-o autentificare existentă cu parolă sau o sesiune de consolă locală. Pe un sistem cu `ssh-copy-id`, rulează:

```shell
ssh-copy-id -i ~/.ssh/id_ed25519.pub username@remote_server_ip
```

Folosește `~/.ssh/id_ed25519.pub` cu comanda Ed25519. Comanda RSA păstrată creează `~/.ssh/id_rsa.pub`, deci înlocuiește calea la instalarea unei chei RSA. Dacă `ssh-copy-id` nu este disponibil, rulează pe client printr-o autentificare existentă cu parolă:

```shell
cat ~/.ssh/id_ed25519.pub | ssh username@remote_server_ip 'umask 077 && mkdir -p ~/.ssh && cat >> ~/.ssh/authorized_keys'
```

Comanda creează un director `.ssh` protejat pe server și adaugă o linie cu cheia publică. Verifică dacă `~/.ssh/authorized_keys` de la distanță conține cheia prevăzută. Fișierul enumeră cheile publice autorizate pentru conectare. Dacă o consolă locală este singura cale de acces, adaugă acolo aceeași linie, apoi setează modul pentru `~/.ssh` la `700` și pentru `authorized_keys` la `600`.

Dacă ai ales exemplul RSA, înlocuiește fiecare cale ulterioară `id_ed25519` cu `id_rsa`.

Deschide un terminal nou și testează cheia înainte de schimbarea autentificării serverului:

```shell
ssh -o PreferredAuthentications=publickey -o PasswordAuthentication=no -i ~/.ssh/id_ed25519 username@remote_server_ip
```

Confirmă că noua sesiune deschide contul prevăzut. Păstrează sesiunea existentă disponibilă pentru recuperare dacă testul eșuează.

Verifică amprenta cheii publice înainte de instalarea sau auditarea ei:

```shell
ssh-keygen -l -f ~/.ssh/id_ed25519.pub
```

*Nu lipi o cheie privată într-un tichet, chat, istoricul shell sau o comandă la distanță. Înlocuiește-o după o divulgare suspectată și elimină cheia publică din fiecare cont autorizat.*

### Conectarea la un server la distanță

Urmează acești pași pentru conectarea la un server prin SSH:

1. Obține **adresa IP** sau numele de domeniu al serverului.

2. Deschide un terminal sau o linie de comandă și pornește conexiunea SSH cu:

```shell
ssh username@remote_server_ip
```

Înlocuiește `username` cu numele de utilizator de pe server și `remote_server_ip` cu adresa IP sau numele de domeniu real.

3. La prima conectare, SSH afișează o avertizare despre cheia de gazdă. Compară amprenta cu o consolă de încredere, evidențele administratorului sau altă sursă independentă înainte de acceptare. Clientul stochează cheile acceptate în `~/.ssh/known_hosts`.

4. Când ți se solicită, introdu parola contului sau expresia-parolă a cheii private selectate. Alege o cheie nominală cu opțiunea `-i`:

```shell
ssh -i ~/.ssh/id_ed25519 username@remote_server_ip
```

5. Dacă autentificarea reușește, SSH deschide shell-ul de la distanță. O cheie de gazdă schimbată trebuie investigată înainte de o nouă conectare. Nu ocoli verificarea cheii pentru a ascunde o avertizare.

Pentru a inspecta amprentele deja stocate pentru gazdele cunoscute, rulează:

```shell
ssh-keygen -l -f ~/.ssh/known_hosts
```

### Transferul fișierelor cu SSH

SSH acceptă și transferul securizat de fișiere. **SCP** copiază fișiere printr-o conexiune SSH. **SFTP** oferă o sesiune interactivă de transfer.

1. Deschide un terminal sau o linie de comandă pe computerul local.

2. Folosește comanda următoare pentru a copia un fișier local pe server:

```shell

scp /path/to/local/file username@remote_server_ip:/path/to/remote/location

```

Înlocuiește `/path/to/local/file` cu calea și numele reale ale fișierului local. Înlocuiește și `username@remote_server_ip:/path/to/remote/location` cu numele de utilizator, serverul și locația la distanță potrivite.

Dacă setările clientului nu aleg cheia prevăzută, indică o cheie privată nominală prin `-i`:

```shell
scp -i ~/.ssh/id_ed25519 /path/to/local/file username@remote_server_ip:/path/to/remote/location
```

3. Prima conectare afișează adesea o avertizare despre autenticitatea gazdei. Verifică amprenta serverului înainte de continuare.

4. Dacă ți se solicită, introdu parola contului sau expresia-parolă a cheii private selectate. Fișierul va fi copiat prin conexiunea SSH.

Pentru o sesiune interactivă SSH File Transfer Protocol (SFTP), folosește:

```shell
sftp username@remote_server_ip
```

Începând cu OpenSSH 9.0, `scp` folosește SFTP în mod implicit. Opțiunea `-O` selectează protocolul SCP vechi pentru compatibilitate cu un server sau un model de nume de fișier care îl cere. Preferă modul implicit, cu excepția cazului în care o nevoie de compatibilitate documentată impune `-O`.

### Configurarea SSH

Fișierele de configurare SSH personalizează comportamentul clientului și serverului. Fișierul principal al serverului este de obicei `/etc/ssh/sshd_config`. Fișierul clientului pentru utilizator este `~/.ssh/config`.

Creează un alias de client pentru ca aceleași setări verificate să fie folosite la conectările repetate:

```sshconfig
Host lab-server
    HostName remote_server_ip
    User username
    IdentityFile ~/.ssh/id_ed25519
    IdentitiesOnly yes
```

Conectează-te prin alias:

```shell
ssh lab-server
```

`IdentityFile` selectează cheia. `IdentitiesOnly yes` limitează identitățile oferite la cele configurate. Protejează directorul și fișierul de configurare al clientului:

```shell
chmod 700 ~/.ssh
chmod 600 ~/.ssh/config
```

Demonul OpenSSH citește implicit cheile publice din `~/.ssh/authorized_keys`. Înainte de aplicarea unei modificări, testează sintaxa configurației și disponibilitatea cheilor de gazdă pe server cu:

```shell
sshd -t
```

Rulează această verificare pe server cu permisiunile necesare pentru citirea configurației și a cheilor de gazdă. Nu testează cheia autorizată a unui utilizator și nu dovedește că autentificarea cu cheie publică funcționează. Păstrează deschisă o sesiune existentă în timp ce testezi o cheie nouă. Setează `PasswordAuthentication no` numai după reușita unei conectări separate cu cheie publică și după ce există o cale de recuperare.

| Zonă de configurare | Fișier sau opțiune | Întrebare de verificare |
|--------------------|--------------------|-------------------------|
| **Alias client** | `~/.ssh/config` | Aliasul indică gazda și utilizatorul prevăzuți? |
| **Identitate client** | `IdentityFile` | Cheia aparține contului prevăzut? |
| **Selectarea identității** | `IdentitiesOnly` | Clientul va oferi numai cheia verificată? |
| **Autorizare server** | `~/.ssh/authorized_keys` | Fiecare cheie are un proprietar și un plan de eliminare? |
| **Rezervă pentru parolă** | `PasswordAuthentication` | Există o cale de recuperare testată înaintea modificării? |

## Depanarea SSH

Începe cu configurația evaluată a clientului și ieșirea detaliată. Aceste verificări dezvăluie aliasuri, utilizatori, chei și căi greșite ale fișierelor de gazdă fără a schimba setările serverului:

```shell
ssh -G lab-server
ssh -vvv lab-server
```

Dacă autentificarea cu cheie eșuează, verifică în ordine:

- **Identitatea gazdei**: Compară amprenta afișată cu o evidență de încredere.
- **Perechea de chei**: Compară amprenta cheii publice locale cu cea instalată pentru contul la distanță.
- **Permisiunile fișierelor**: Protejează `~/.ssh`, `config`, cheile private și `authorized_keys` față de ceilalți utilizatori.
- **Selecția clientului**: Verifică `IdentityFile` și `IdentitiesOnly` în configurația evaluată.
- **Sintaxa serverului**: Rulează `sshd -t` înainte de reîncărcarea configurației modificate.
- **Calea de recuperare**: Păstrează o sesiune administrativă separată până când o conectare nouă reușește.

Pentru o conectare eșuată, separă verificarea rețelei de cea a autentificării:

- **Rezolvarea numelor**: Testează numele gazdei cu instrumentele DNS ale sistemului. Folosește IP-ul serverului numai după confirmarea dintr-o sursă de încredere.
- **Port și firewall**: Folosește portul SSH configurat. Confirmă că firewall-ul serverului permite rețeaua clientului.
- **Conexiune refuzată**: Verifică dacă demonul SSH rulează și ascultă pe adresa și portul prevăzute.
- **Expirarea conexiunii**: Verifică rutarea, grupurile de securitate, firewall-urile gazdei și accesul VPN înainte de schimbarea cheilor.
- **Jurnalele serverului**: Consultă jurnalele demonului SSH pentru utilizatorul, cheia sau politica respinsă.
- **Permisiunile cheii la distanță**: Confirmă că acel cont deține `~/.ssh`, că `authorized_keys` are permisiuni restrictive și că directorul home părinte permite SSH să citească acea cale.

## Concluzie

SSH este un protocol sigur pentru accesul la distanță și administrarea serverelor și computerelor. Criptarea, verificarea cheilor de gazdă, metodele de autentificare și instrumentele de transfer de fișiere îi ajută pe administratori, dezvoltatori și alți utilizatori autorizați.

Începe cu o cheie protejată prin expresie-parolă, verifică amprenta serverului, folosește un alias de client pentru fiecare gazdă și păstrează deschisă o sesiune de recuperare în timpul schimbărilor serverului. Astfel obții un flux SSH repetabil fără să tratezi criptarea ca înlocuitor pentru controlul accesului.

Ca pas următor, citește [ghidul de securizare Linux](/articles/dos-and-donts-for-hardening-linux/) despre controalele gazdei. Pentru administrare repetabilă, consultă [Ansible pentru începători](/articles/ansible-for-beginners/) și fluxul său de conectare bazat pe SSH.

______

## Pași următori

- Înlocuiește gazdele, numele de utilizator și căile exemplu cu valori verificate pentru mediul tău.
- Înregistrează amprentele cheilor de gazdă și responsabilitatea pentru chei în documentația de administrare.
- Testează o a doua conectare administrativă înainte de schimbarea setărilor parolei sau firewall-ului.
- Include verificarea configurației SSH în procesul de securizare și automatizare a sistemului.

## Referințe

- [SSH pe Wikipedia](https://en.wikipedia.org/wiki/Secure_Shell)
- [Documentația SCP](https://man.openbsd.org/scp)
- [Documentația fișierului de configurare SSH](https://man.openbsd.org/sshd_config)
- [Manualul OpenSSH `ssh-keygen(1)`](https://man.openbsd.org/ssh-keygen)
- [Manualul OpenSSH `ssh(1)`](https://man.openbsd.org/ssh)
- [Manualul OpenSSH `ssh_config(5)`](https://man.openbsd.org/ssh_config)
- [Manualul OpenSSH `sshd(8)`](https://man.openbsd.org/sshd)
- [Notele de lansare OpenSSH](https://www.openssh.org/releasenotes.html)
