---
title: "Còpia de seguretat i restauració de Headscale en un servidor de substitució"
date: 2026-12-29
lastmod: 2026-12-29
toc: true
draft: false
description: "Fes una còpia de Headscale amb SQLite, restaura-la en un host aïllat i prova la reconnexió, el DNS i les rutes."
genre: ["Seguretat de xarxes", "Allotjament propi"]
tags: ["Headscale", "SQLite", "recuperació davant de desastres", "encaminament de subxarxes"]
cover: "/img/cover/headscale-backup-restore-drill.webp"
coverAlt: "Dos xassissos de servidor i una còpia protegida de la base de dades en trànsit cap al xassís de substitució."
coverCaption: ""
---

El servidor Headscale falla. Es tornaran a connectar els dispositius registrats després de traslladar la còpia de SQLite a un altre servidor? Restaura la base de dades, la configuració i les claus del servidor com un sol conjunt. Després, posa en servei l'URL de control original al servidor de substitució aïllat i comprova els dispositius a partir dels resultats de referència.

Amb aquest simulacre de còpia i restauració de Headscale obtindràs el temps de recuperació, la llista de comprovacions superades pel servidor de substitució i el resultat de la reversió. Fes servir dades de laboratori i clients de laboratori registrats prèviament per mantenir l'exercici fora de la tailnet de producció.

## Prepara el simulacre de recuperació

Fes servir dos servidors Linux o màquines virtuals amb la mateixa versió de Headscale, un nom de màquina de control reservat per al laboratori i un certificat TLS de confiança per a aquest nom. Si vols conservar els propietaris numèrics, fes coincidir els identificadors d'usuari i de grup del servei als dos servidors. Anota la versió i el tipus d'instal·lació. Les ordres següents pressuposen un paquet estàndard de Linux amb systemd. En entorns amb contenidors, atura el contenidor de Headscale i fes una còpia de la configuració i les dades muntades al servidor. [Requisits d'instal·lació de Headscale](https://headscale.net/stable/setup/requirements/)

Mantén tots dos servidors, els clients, l'encaminador de subxarxa i el servei de prova en un laboratori aïllat. Posa el servei de prova en una subxarxa a la qual els clients no tinguin accés directe. Restringeix l'accés a la infraestructura externa. Fes servir un relé de laboratori si la topologia en necessita un. Primer, registra els dos clients de prova i l'encaminador de subxarxa al servidor d'origen. Mantén intacte el seu estat local de Tailscale durant tot el simulacre.

Abans d'aturar el servidor d'origen, anota l'**identificador i l'adreça IP de la tailnet** de cada node, el nom MagicDNS d'un node parell i una ruta de subxarxa aprovada. Confirma que un client arriba al servei que està a l'escolta i que a l'altre se li denega l'accés. Des del client sense permís, confirma que funciona una altra prova permesa al mateix servidor d'aplicació a través de l'encaminador, com ara una petició a un segon port. Repeteix les tres proves després de la commutació i de la reversió.

## Fes una còpia de SQLite i de la identitat del servidor

Mantén junts els **components de la mateixa còpia de seguretat**. Localitza els camins a la configuració de la instal·lació en funcionament abans de crear l'arxiu.

| Què cal incloure | Què cal comprovar |
|---|---|
| SQLite i directori de dades | El camí configurat de la base de dades, els fitxers de diari si n'hi ha i la clau Noise. Inclou-hi la clau del relé integrat si està activat. |
| Configuració i política | Inclou-hi la política si es desa en un fitxer i, si n'hi ha, el fitxer de registres DNS addicionals. Si la política es desa a la base de dades, es copia amb SQLite. Desa per separat els fitxers referenciats fora dels directoris estàndard. |
| Dependències del punt d'accés | Conserva la configuració del servidor intermediari invers, el material TLS de confiança o el procediment d'emissió i el registre DNS del laboratori. Documenta els ajustos específics del servei, les regles del tallafoc i qui gestiona cada dependència. |

Les [instruccions de còpia de seguretat de Headscale](https://headscale.net/stable/setup/upgrade/) indiquen que cal aturar el servei i copiar els dos directoris estàndard. Atura també qualsevol altre procés que escrigui a la base de dades. En el mode de registre previ a l'escriptura (WAL) de SQLite, un canvi confirmat encara podria quedar al WAL. Si queda un fitxer WAL, desa'l al costat de la base de dades corresponent. [Registre previ a l'escriptura a SQLite](https://sqlite.org/wal.html)

Al servidor d'origen, fes servir un compte amb accés a sudo. Aquestes ordres creen un directori privat i arxiven els camins estàndard. Si un camí de la còpia és un enllaç simbòlic, desa'n també el destí. Les ordres de còpia s'aturen si alguna falla. Si fallen després d'aturar Headscale, investiga l'error i torna a engegar el servidor d'origen abans de reprogramar el simulacre.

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

Contrasta la llista de continguts de l'arxiu amb l'inventari. Desa l'arxiu, la suma de verificació i les dependències separades fora del servidor, en un emmagatzematge xifrat amb accés restringit. Una suma de verificació detecta canvis accidentals quan la compares amb una còpia de confiança. L'arxiu conté claus privades i podria contenir credencials. Mantén aturat el servidor d'origen durant la commutació i conserva'n l'estat original per a la reversió.

## Restaura al servidor de substitució

Engega el cronòmetre de recuperació quan declaris que el servidor d'origen no està disponible. Inclou la recuperació de l'arxiu i la preparació del servidor de substitució en el temps mesurat si tenen lloc després d'aquest moment. Anota si el servidor de substitució ja estava aprovisionat.

1. Copia el conjunt de còpia de seguretat en un directori privat del servidor de substitució aïllat. Instal·la la mateixa versió de Headscale. Una actualització de Headscale pot migrar la base de dades. Programa qualsevol canvi de versió com un exercici a part. [Ordre d'actualització de Headscale](https://headscale.net/stable/setup/upgrade/)
2. Atura Headscale al servidor de substitució. Mou a un altre lloc els directoris inicials `/etc/headscale` i `/var/lib/headscale`, si existeixen. Restaura en directoris buits per impedir que els fitxers antics de base de dades o de diari es barregin amb els restaurats.
3. Al servidor de substitució, executa les ordres següents des del directori privat que conté la còpia. L'extracció només es fa si la verificació de la suma és correcta.

   ```bash
   sha256sum -c headscale.tar.sha256 &&
     sudo tar --numeric-owner -C / -xpf headscale.tar
   ```

4. Restaura les dependències externes. Confirma la propietat i els permisos amb el compte del servei al servidor de substitució, inclòs l'accés d'escriptura al directori de SQLite. Confirma que existeixen les claus i la política configurades. La [guia de configuració de Headscale](https://headscale.net/stable/ref/configuration/) explica com trobar els paràmetres de la versió corresponent. Amb Headscale aturat, copia el directori restaurat de la base de dades en una ubicació separada amb permisos d'escriptura i executa `PRAGMA quick_check;` a la còpia amb la CLI de SQLite. El resultat esperat és `ok`.
5. Fes que el **registre DNS de control exclusiu del laboratori** apunti al servidor de substitució. Conserva la mateixa `server_url` i mantén el servidor d'origen fora del punt d'accés. Deixa que caduquin les respostes DNS de la memòria cau del laboratori.
6. Al servidor de substitució, valida la configuració i engega Headscale. Atura't i investiga l'error si falla alguna de les dues ordres.

   ```bash
   sudo headscale configtest &&
     sudo systemctl start headscale
   ```

7. Comprova des dels clients que el nom de màquina de control els porta al servidor de substitució i que el certificat TLS és de confiança. Després, revisa els registres del servidor de substitució i les llistes de nodes i rutes. La comprovació d'integritat de la base de dades i aquestes ordres de servidor donen una visió inicial. Les proves dels clients determinen si funciona la xarxa restaurada.

   ```bash
   sudo journalctl -u headscale -n 50 --no-pager
   sudo headscale nodes list
   sudo headscale nodes list-routes
   ```

## Comprova les reconnexions, el DNS, les rutes i la política

Fes servir els dos clients ja registrats. Si et cal forçar sessions noves, reinicia els processos de Tailscale sense tancar la sessió ni tornar a registrar els clients. Anota les accions que hagis hagut de fer als clients. El trànsit entre parells i les polítiques anteriors poden continuar funcionant quan falla el servidor de control perquè els clients desen en memòria cau l'estat de la xarxa. Confirma que hi ha sessions de control noves al servidor de substitució abans de comptar les reconnexions. [Comportament de Tailscale quan falla el servidor de coordinació](https://tailscale.com/docs/reference/coordination-server-down)

| Comprovació | Evidència que cal registrar |
|---|---|
| **Reconnexió** | El servidor de substitució mostra activitat recent dels clients. Compara els identificadors i les adreces IP originals dels nodes. Anota quants clients s'han tornat a connectar sobre el total i si algun ha hagut de tornar a iniciar sessió. |
| **DNS** | Executa `getent ahostsv4` amb el nom MagicDNS complet del node parell des d'un client Linux. Compara la resposta amb l'adreça IP del node que has anotat. Si fas servir DNS dividit o registres addicionals, consulta'n un exemple de cada tipus que facis servir. [DNS de Headscale](https://headscale.net/stable/ref/dns/) |
| **Ruta de subxarxa** | Compara els prefixos aprovats i els que s'estan servint amb `headscale nodes list-routes`. Des del client amb permís, envia una petició a l'aplicació que hi ha darrere de l'encaminador i comprova el cos de la resposta. Els clients Linux han de tenir activada l'acceptació de rutes. [Rutes de subxarxa de Headscale](https://headscale.net/stable/ref/routes/) |
| **Política d'accés** | Obre una connexió nova des de cada client al mateix servei que està a l'escolta. La petició permesa hauria de reeixir i la denegada hauria de fallar dins del temps d'espera que triïs. Confirma la ruta del client sense permís i fes una altra prova permesa abans d'atribuir la fallada a la política. [Política d'accés de Headscale](https://headscale.net/stable/ref/policy/) |

Per comprovar un servei, fes servir un URL de prova darrere de l'encaminador amb una resposta coneguda. Substitueix l'adreça i el port de l'exemple pels valors del laboratori. Executa l'ordre des de cada client i anota el resultat. Esgotar el temps d'espera, per si sol, no permet identificar la causa.

```bash
curl --fail --silent --show-error --max-time 5 http://192.0.2.10:8080/health
```

Atura el cronòmetre de recuperació quan s'hagin superat totes les comprovacions necessàries. Anota la data i hora de l'arxiu i l'últim canvi conegut a l'origen. Revisa què ha passat després de fer la còpia, sobretot les baixes de nodes, els nous registres, les aprovacions de rutes, els canvis de política i les rotacions de claus. Aplica les correccions necessàries abans d'exposar qualsevol servei de producció restaurat.

## Torna al servidor original

Engega un cronòmetre independent quan decideixis revertir el canvi. Atura el servidor de substitució i retira'l del punt d'accés del laboratori. Fes que el registre DNS o el destí del servidor intermediari torni a apuntar al servidor original i engega'n el servei amb les dades conservades. Espera que caduquin les respostes DNS del punt d'accés que hi ha a la memòria cau. Confirma que hi ha sessions de control noves a la instància original i repeteix les proves de DNS, rutes i política abans d'aturar el cronòmetre de reversió.

Si s'ha perdut el servidor original, tornar a apuntar-hi el registre DNS no restablirà el servei. Fes servir un altre servidor net amb el conjunt de còpia desat i la mateixa versió del programari. Si el servidor de substitució ha acceptat canvis després de la commutació, concilia'ls abans de tornar a l'original. Mantén un sol servidor atenent el punt d'accés de control durant la transició.

## Registra el resultat del simulacre

El 29 de desembre de 2026 vaig fer el simulacre amb Headscale v0.29.9, SQLite i Tailscale v1.106.6. Vaig fer servir espais de noms de xarxa i directoris de dades independents per a les instàncies original i de substitució dins d'una sola màquina virtual Linux sense connexió externa. Una adreça IP flotant va mantenir el mateix URL de control HTTP. Vaig reiniciar Tailscale als nodes registrats sense modificar-ne l'estat local.

| Comprovació | Resultat observat |
|---|---|
| Reconnexió dels clients | Es van reconnectar 3 de 3 nodes en cada sentit. Els dos clients i l'encaminador de subxarxa van conservar els identificadors dels nodes i les adreces IP de la tailnet, sense tornar a iniciar sessió. |
| MagicDNS | Després de la restauració i de la reversió, tots dos clients van resoldre el nom MagicDNS complet de l'encaminador a la seva adreça IP original de la tailnet. |
| Ruta de subxarxa | El prefix restaurat va continuar aprovat i en servei. El client amb permís va accedir a l'aplicació darrere de l'encaminador després de tots dos canvis. |
| Política d'accés | El client sense permís va esgotar el temps d'espera al port restringit i va accedir a un port permès del mateix servidor d'aplicació després de tots dos canvis. |
| Temps de recuperació | **36,01 segons** des de la declaració de la interrupció fins que el servidor de substitució va superar totes les comprovacions. La verificació de la suma de l'arxiu i la comprovació d'integritat de SQLite també van ser correctes. |
| Resultat de la reversió | **72,12 segons** per tornar a la instància original i superar les mateixes comprovacions. |

Aquests temps provenen d'una sola execució completa amb la instància de substitució preparada prèviament i un arxiu local. Un temps d'espera més curt va interrompre una execució anterior durant les proves de TCP amb encaminament. El laboratori va consultar MagicDNS directament. La integració amb el resolutor del sistema, els canvis de DNS del punt d'accés, TLS i el reenviament per relé requereixen comprovacions separades.

Desa els temps de recuperació i reversió juntament amb l'inventari de la còpia de seguretat i els resultats de les proves. Fes les mateixes comprovacions al proper exercici per comparar els temps i detectar pèrdues de cobertura. Si has de decidir qui ha d'operar el pla de control, consulta la [comparativa de Tailscale i Headscale](/articles/tailscale-vs-headscale-comparison-guide/).
