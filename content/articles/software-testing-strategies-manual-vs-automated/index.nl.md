---
title: "Handmatig versus geautomatiseerd testen van software: De juiste strategie kiezen"
date: 2023-06-03
lastmod: 2026-12-29
toc: true
draft: false
description: "Ontdek de voor- en nadelen van handmatig en geautomatiseerd testen van software om een weloverwogen beslissing te nemen voor uw organisatie."
tags: ["softwaretesten", "handmatig testen", "geautomatiseerd testen", "teststrategieën", "softwareontwikkeling", "kwaliteitsborging", "testgevallen", "testdekking", "verkennend testen", "gebruikerservaring", "efficiëntie", "herbruikbaarheid", "aanpassingsvermogen", "menselijke fout", "valse positieven", "valse negatieven", "testautomatisering", "hybride testen", "middelenoptimalisatie", "softwaretestpraktijken", "een teststrategie kiezen", "voordelen van handmatig testen", "nadelen van geautomatiseerd testen", "handmatige en geautomatiseerde tests combineren", "het testproces optimaliseren"]
cover: "/img/cover/A_colorful_illustration_of_a_human_tester_and_a_robot_tester.webp"
coverAlt: "Een kleurrijke illustratie van een menselijke tester en een robot tester die samenwerken om softwaretoepassingen te testen."
coverCaption: ""
---

**Softwareteststrategieën: handmatig en geautomatiseerd**

Het testen van software is een cruciaal aspect van de levenscyclus van softwareontwikkeling (SDLC). Tests controleren het verwachte gedrag, helpen de kwaliteit aan de eisen te toetsen en brengen fouten aan het licht. Bij het testen zijn er twee hoofdstrategieën: **handmatig testen** en **geautomatiseerd testen**. Elke strategie heeft zijn voor- en nadelen, en inzicht daarin kan organisaties helpen weloverwogen beslissingen te nemen over hun testaanpak.


### Een strategie kiezen

| Behoefte | Kies bij voorkeur | Afweging |
| --- | --- | --- |
| Nieuw gedrag of gebruiksgemak verkennen | **Handmatig testen** | Minder goed herhaalbaar en sterker afhankelijk van de dekking door de tester |
| Stabiele controles bij elke build herhalen | **Geautomatiseerd testen** | Vraagt onderhoud en beoordeelt subjectief gebruiksgemak minder goed |
| Het releaserisico verlagen | **Beide** | Vraagt om duidelijke verantwoordelijkheden, testgegevens en analyse van fouten |

Begin met een kleine, herhaalbare regressieset. Laat verkennende en gebruiksgemakcontroles door een tester uitvoeren. Beoordeel mislukte geautomatiseerde tests voordat je een build gereed verklaart.

{{< youtube id="SEzPFlnI7mY" >}}

## Handmatig testen

{{< youtube id="AjkYTJklAa8" >}}

**Handmatig testen** is het handmatig testen van softwareapplicaties, zonder gebruik te maken van geautomatiseerde hulpmiddelen of scripts. Een menselijke tester voert testcases uit en valideert de verwachte resultaten ten opzichte van de werkelijke resultaten. Handmatig testen is een arbeidsintensief en tijdrovend proces, maar het biedt bepaalde voordelen.

### Voordelen van handmatig testen

1. **Flexibiliteit en aanpassingsvermogen**: Bij handmatig testen kunnen testers zich snel aanpassen aan veranderende eisen en ter plekke beslissingen nemen op basis van hun expertise en intuïtie.

2. **Verkennend testen**: Handmatig testen stelt testers in staat om de softwaretoepassing in real-time te verkennen, waardoor onverwachte fouten en bruikbaarheidsproblemen aan het licht komen die bij geautomatiseerde tests mogelijk worden gemist.

3. **Gebruikerservaring beoordelen**: Met handmatige tests kunnen testers de software evalueren vanuit het perspectief van de gebruiker, wat waardevolle inzichten oplevert in de gebruikerservaring en gebruiksverbeteringen identificeert.

### Nadelen van handmatig testen

1. **Tijd- en middelenintensief**: Handmatig testen kan tijdrovend zijn, vooral wanneer testgevallen voor elke software release of build moeten worden herhaald. Het vereist een aanzienlijke investering in personeel en kan op de lange termijn duur zijn.

2. **Menselijke fouten**: Handmatig testen is gevoelig voor menselijke fouten, zoals het over het hoofd zien van bepaalde testgevallen, het verkeerd interpreteren van eisen, of het maken van fouten tijdens de testuitvoering. Deze fouten kunnen leiden tot gemiste defecten of valse positieven/negatieven.

3. **Beperkte testdekking**: Als gevolg van tijdsbeperkingen en menselijke beperkingen, kan handmatig testen niet hetzelfde niveau van testdekking bereiken als geautomatiseerd testen. Het kan een uitdaging zijn om repetitieve of complexe testgevallen consistent uit te voeren.

## Geautomatiseerd testen

{{< youtube id="Nd31XiSGJLw" >}}

**Geautomatiseerd testen** omvat het gebruik van gespecialiseerde hulpmiddelen en scripts om testgevallen uit te voeren, de resultaten te valideren en deze te vergelijken met de verwachte resultaten. Er wordt software gebruikt om de uitvoering van tests te controleren, testgegevens vast te leggen en testrapporten te genereren. Geautomatiseerd testen biedt verschillende voordelen ten opzichte van handmatig testen.

### Voordelen van geautomatiseerd testen

1. **Efficiëntie en snelheid**: Geautomatiseerd testen kan een groot aantal testgevallen snel en consistent uitvoeren, waardoor de totale testtijd wordt verkort. Het kan tests 's nachts of tijdens niet-werkuren uitvoeren, waardoor snellere feedbackcycli mogelijk zijn.

2. **Herbruikbaarheid**: Geautomatiseerde testscripts kunnen worden hergebruikt in verschillende softwarereleases en builds, wat tijd en moeite bespaart. Eenmaal gemaakt, kunnen ze gemakkelijk worden uitgevoerd wanneer nodig, waardoor consistente en betrouwbare tests worden gegarandeerd.

3. **Verbeterde testdekking**: Geautomatiseerde tests kunnen een groter aantal testscenario's dekken, waaronder complexe en repetitieve, wat handmatig moeilijk te realiseren is. Het maakt uitgebreid testen mogelijk en vermindert het risico dat kritieke defecten worden gemist.

### Nadelen van geautomatiseerd testen

1. **Hoge initiële investering**: Geautomatiseerd testen vereist een initiële investering in tools, infrastructuur en geschoolde middelen. Het opzetten en onderhouden van automatiseringsframeworks kan tijdrovend en duur zijn.

2. **Beperkt aanpassingsvermogen**: Geautomatiseerde tests zijn typisch ontworpen om specifieke functionaliteiten en scenario's te valideren. Ze aanpassen aan frequente veranderingen of nieuwe functies kan een uitdaging zijn en aanzienlijke aanpassingen vereisen.

3. **Vals positieven/negatieven**: Geautomatiseerde tests zijn gevoelig voor valse positieven (rapporteren van defecten die geen echte problemen zijn) of valse negatieven (missen van echte defecten). Testscripts moeten regelmatig worden bijgewerkt en onderhouden om dergelijke onnauwkeurigheden te voorkomen.

## Test een verzendregel

**Oefensituatie.** Een proefkassa rekent 5 dollar verzendkosten bij een subtotaal onder 50 dollar. Vanaf 50 dollar is de verzending gratis. Gebruik Python 3 en een nieuwe lokale map. Het voorbeeld gebruikt hele centen en heeft geen koppeling met een winkel of betaalsysteem.

1. **Sla het voorbeeld op** als **`test_shipping.py`**.

   ```python
   import unittest


   def shipping_cents(subtotal_cents):
       return 0 if subtotal_cents >= 5000 else 500


   class ShippingTest(unittest.TestCase):
       def test_free_shipping_boundary(self):
           for subtotal, expected in ((4999, 500), (5000, 0), (5001, 0)):
               with self.subTest(subtotal=subtotal):
                   self.assertEqual(shipping_cents(subtotal), expected)
   ```

2. **Voer de automatische test uit** vanuit de map met **`python3 -m unittest -v test_shipping`**. Verwacht één geslaagde test voor drie subtotalen. Vervang in de voorbeeldfunctie tijdelijk **`>=`** door **`>`** en voer de test opnieuw uit. De test hoort te mislukken bij **`5000`** cent. Zet **`>=`** terug en kijk of de test weer slaagt. Controleer de module en het bewerkte bestand als de verwachte fout uitblijft. Zie de [Python-documentatie over `unittest`](https://docs.python.org/3/library/unittest.html) voor de uitvoering en de controles.

3. **Controleer de gebruikersinterface handmatig.** Als er een proefwinkel is, open dan het voorbeeldscherm met een subtotaal van 49,99 dollar en verhoog dit naar 50,00. Vóór betaling horen de verzendkosten en het getoonde totaal tegelijk te veranderen. Als de unit-test slaagt maar het oude bedrag zichtbaar blijft, noteer dan hoe je het probleem reproduceert en bekijk hoe de interface de bedragen ververst. Het resultaat voor de gebruikersinterface is illustratief.

______

## Conclusie

De conclusie is dat zowel **handmatig testen** als **geautomatiseerd testen** hun eigen voor- en nadelen hebben. De keuze tussen de twee hangt af van verschillende factoren zoals projecteisen, budget, tijdlijnen en het type software dat getest wordt.

Handmatig testen is zeer geschikt voor verkennende tests, het valideren van de gebruikerservaring en scenario's die aanpassingsvermogen en menselijke intuïtie vereisen. Het biedt waardevolle inzichten in de softwaretoepassing, maar kan veel tijd en middelen kosten.

Geautomatiseerd testen daarentegen blinkt uit in efficiëntie, herbruikbaarheid en verbeterde testdekking. Het is ideaal voor repetitieve en complexe testscenario's, maakt snellere feedbackcycli mogelijk en vermindert het risico dat kritieke defecten worden gemist. Het vergt echter een initiële investering en kan niet altijd worden aangepast aan frequente veranderingen.

Organisaties zouden een hybride aanpak moeten overwegen die zowel handmatig als geautomatiseerd testen combineert om de voordelen van beide strategieën te benutten. Dit zorgt voor een uitgebreid testproces dat voldoet aan de kwaliteitsnormen en tegelijkertijd de middelen en efficiëntie optimaliseert.

Door de sterke en zwakke punten van beide strategieën te begrijpen, kunnen organisaties weloverwogen beslissingen nemen en effectieve softwaretestpraktijken vaststellen die aansluiten bij hun specifieke behoeften.
