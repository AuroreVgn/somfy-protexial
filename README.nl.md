# 🔐 Somfy Protexial / Protexiom / Protexial IO

[![GitHub Release][releases-shield]][releases]
[![License][license-shield]](LICENSE)

[![hacs_badge](https://img.shields.io/badge/HACS-Custom-41BDF5.svg?style=flat-square)](https://github.com/hacs/integration)
[![Maintainers](https://img.shields.io/badge/maintainers-@AuroreVgn%20|%20@the8tre-blue.svg?style=flat-square)](#)
[![Ko-fi](https://img.shields.io/badge/Ko--fi-Support-FF5E5B?style=flat-square&logo=ko-fi&logoColor=white)](https://ko-fi.com/aurorevgn)

![header](assets/header.png)

> [!NOTE]
> 📚 De uitgebreide projectdocumentatie is beschikbaar in de [Wiki](https://github.com/AuroreVgn/somfy-protexial/wiki), die momenteel in het Frans wordt onderhouden.
> Deze README is vertaald met behulp van AI. De Franse README is de referentieversie.

## 🏠 Mijn Home Assistant-projecten

Ontdek al mijn Home Assistant-integraties en projecten op mijn website: [**🏠 Ontdek mijn Home Assistant-projecten**](https://erra.me)

## ☕️ Steun het project

Als je deze integratie nuttig vindt en de ontwikkeling en het onderhoud ervan wilt ondersteunen:

<p>
  <a href="https://ko-fi.com/aurorevgn">
    <img src="https://storage.ko-fi.com/cdn/kofi4.png?v=3"
         alt="Steun het project op Ko-fi"
         height="45">
  </a>
</p>

## 🌍 Andere talen

[Français](README.md) | [English](README.en.md) | [Deutsch](README.de.md) | [Español](README.es.md) | [Italiano](README.it.md) | [Nederlands](README.nl.md) | [Português](README.pt.md)

## 📑 Inhoudsopgave

- [ℹ️ Over](#toc-section-1)
- [📦 Installatie](#toc-section-3)
- [⚙️ Configuratie](#toc-section-4)
- [⚠️ Opmerkingen](#toc-section-5)
- [🤝 Bijdragen zijn welkom!](#toc-section-6)
- [🙏 Dankwoord](#toc-section-7)

<a name="toc-section-1"></a>

## ℹ️ Over

<a name="toc-section-2"></a>

🔀 Deze integratie is een **bijgewerkte fork** van de oorspronkelijke integratie van [the8tre](https://github.com/the8tre).

De belangrijkste doelstellingen van deze integratie zijn:

- anticiperen op de **uitschakeling van het 2G-netwerk** door een betrouwbaar alternatief te bieden zonder het volledige alarmsysteem te hoeven vervangen. Inbraakmeldingen (of meldingen van andere gebeurtenissen) kunnen rechtstreeks via Home Assistant en de smartphone-app worden verzonden, inclusief kritieke meldingen (die ook doorkomen wanneer de telefoon op stil staat).
- rekening houden met de **uitschakeling van de Somfy Protexial-/Protexiom-servers**, hoewel de verwachte impact zeer beperkt is.

Deze integratie maakt het mogelijk Somfy Protexial-, Protexiom- en Protexial IO-alarmcentrales met Home Assistant te verbinden.

### Geteste modellen

| Model | Status | Elementen pauzeren |
| -------------- | ------------------ | ------------------ |
| Protexial IO | :white_check_mark: | :white_check_mark: |
| Protexiom 5000 | :white_check_mark:  |
| Protexiom 600 | ✅ | ✅ |
| Protexial | :white_check_mark:  |
| Protexial | :white_check_mark:  |
| Protexial | :white_check_mark: | :white_check_mark: |
| Protexial | :white_check_mark:  |
| Protexial | :white_check_mark:  |
| Protexial | :white_check_mark:  |

⚠️ Dat een model hier niet wordt vermeld, betekent **niet** dat het niet wordt ondersteund. Het kan eenvoudigweg nog niet getest zijn of nog niet door gebruikers zijn gemeld.

🔎 De integratie maakt het mogelijk de status van het alarmsysteem en alle aangesloten apparaten te bekijken.

👉🏻 Met deze integratie kunt u het volgende bedienen:

- 🚨 het alarmsysteem per zone (A, B en C)
- 🪟 rolluiken
- 💡 verlichting
- ⏸️ afzonderlijke elementen pauzeren voor onderhoud (batterijen vervangen)
- 🔄 het gegevensvernieuwingsinterval dynamisch instellen (zie hieronder)

🔃 Daarnaast kunnen alarm-, radioverbinding- en batterijfouten worden gereset.

### 🌍 Talen van de centrale-interface

De integratie detecteert automatisch de taal die door de webinterface van de alarmcentrale wordt gebruikt.

De volgende Somfy-interfaces worden momenteel ondersteund:

| Taal | Voorvoegsel |
| --- | --- |
| 🇫🇷 Frans | `/fr/` |
| 🇩🇪 Duits | `/de/` |
| 🇬🇧 Engels | `/gb/` |
| 🇪🇸 Spaans | `/sp/` |
| 🇮🇹 Italiaans | `/it/` |
| 🇳🇱 Nederlands | `/nl/` |

De taal van de webinterface van de centrale staat los van de taal die in Home Assistant wordt gebruikt.

#### Ondersteunde entiteiten

| Entiteit | Beschrijving | Installateurscode vereist |
| ----------------------------------- | ----------------------------------------------------------- | :---: |
| `alarm_control_panel.alarm` | Ondersteunt de modi `armed_away`, `armed_home` en `armed_night` | Nee |
| `cover.rolluiken` | Openen, sluiten en stoppen. Positieregeling wordt niet ondersteund. | Nee |
| `light.lichten` | Aan/uit (de status wordt door de integratie bijgehouden. Er kan niet worden vastgesteld of de verlichting via een afstandsbediening, schakelaar of een andere integratie is bediend). | Nee |
| `binary_sensor.batterij` | Gecombineerde batterijstatus | Nee |
| `binary_sensor.sabotagebeveiliging` | Status van de alarmcentrale | Nee |
| `binary_sensor.communicatie_centrale_sensoren` | Status van de radioverbinding | Nee |
| `binary_sensor.gsm_communicatie` | Status van de GSM-verbinding | Nee |
| `binary_sensor.beweging` | Status van bewegingsdetectie | Nee |
| `binary_sensor.deuren_of_ramen` | Status van deuren en ramen | Nee |
| `binary_sensor.camera` | Status van de cameraverbinding | Nee |
| `sensor.gsm_signaal_5` | GSM-signaalsterkte (/5) | Nee |
| `sensor.gsm_provider` | GSM-provider | Nee |
| `sensor.laatste_synchronisatie` | Laatste synchronisatie met het alarm (de laatste waarde wordt na een herstart hersteld) | Nee |
| `sensor.datum_en_tijd_van_de_centrale` | Laatste datum en tijd die rechtstreeks uit de centrale zijn gelezen (laatste waarde wordt na een herstart hersteld) | Nee |
| `sensor.gebeurtenissenlogboek` | De 10 meest recente gebeurtenissen uit het logboek van de centrale. De status is de laatste gebeurtenis en het attribuut `events` bevat de gedetailleerde lijst | Nee |

#### Voor elk alarmapparaat worden de volgende binaire sensoren met attributen aangemaakt:

| Entiteit | Beschrijving – Attributen | Installateurscode vereist | PAUZE-bediening (installateurscode) |
| ----------------------------------- | -------------------------------------------------------------------------------------------------------- | :---: | :---: |
| `binary_sensor.do_ouvt_xxx` | Deurcontact - Attributen: batterij, verbinding met de centrale, fout, sabotage, open/gesloten, gepauzeerd | Nee | Ja, indien ondersteund |
| `binary_sensor.do_vitre_ouvt_xxx` | Raamcontact met glasbreukdetectie - Attributen: batterij, verbinding met de centrale, fout, sabotage, open/gesloten, gepauzeerd | Nee | Ja, indien ondersteund |
| `binary_sensor.do_vitre_ouvt_xxx` | Akoestische glasbreukdetector - Attributen: batterij, verbinding met de centrale, fout, sabotage, open/gesloten, gepauzeerd | Nee | Ja, indien ondersteund |
| `binary_sensor.do_gar_xxx` | Garagedeurcontact - Attributen: batterij, verbinding met de centrale, fout, sabotage, open/gesloten, gepauzeerd | Nee | Ja, indien ondersteund |
| `binary_sensor.dm_image_mvt_xxx` | Bewegingsmelder met beeldopname - Attributen: batterij, verbinding met de centrale, fout, sabotage, gepauzeerd | Nee | Ja, indien ondersteund |
| `binary_sensor.dm_mvt_xxx` | Bewegingsmelder - Attributen: batterij, verbinding met de centrale, fout, sabotage, gepauzeerd | Nee | Ja, indien ondersteund |
| `binary_sensor.tr_tel_xxx` | Alarmcentrale - Attributen: batterij, verbinding met de centrale, fout, sabotage | Nee | Niet beschikbaar |
| `binary_sensor.toetsenbord_clv_xxx` | Toetsenbord - Attributen: batterij, verbinding met de centrale, fout, sabotage, gepauzeerd | Nee | Ja, indien ondersteund |
| `binary_sensor.cl_lcd_clv_xxx` | LCD-toetsenbord - Attributen: batterij, verbinding met de centrale, fout, sabotage, gepauzeerd | Nee | Ja, indien ondersteund |
| `binary_sensor.sir_ext_xxx` | Buitensirene - Attributen: batterij, verbinding met de centrale, fout, sabotage, gepauzeerd | Nee | Ja, indien ondersteund |
| `binary_sensor.sir_int_xxx` | Binnensirene - Attributen: batterij, verbinding met de centrale, fout, sabotage, gepauzeerd | Nee | Ja, indien ondersteund |
| `binary_sensor.rookmelder_xxx` | Rookmelder - Attributen: batterij, verbinding met de centrale, fout, gepauzeerd | Nee | Ja, indien ondersteund |
| `binary_sensor.tc_multi_tlcmd_xxx` | Meerkanaals afstandsbediening - Attributen: verbinding met de centrale, gepauzeerd | Nee | Ja, indien ondersteund |
| `binary_sensor.tc_4_tlcmd_xxx` | Afstandsbediening voor meerdere alarmzones - Attributen: verbinding met de centrale, gepauzeerd | Nee | Ja, indien ondersteund |
| `binary_sensor.badge_bdg_axxx` | RFID-badge - Attributen: verbinding met de centrale, gepauzeerd | Nee | Ja, indien ondersteund |

De attributen zijn zichtbaar in het menu **"Details"**.

<img width="160" height="243" alt="image" src="https://github.com/user-attachments/assets/1fd0de09-5f3e-4dc0-b147-bb55593adf45" />

<img width="526" height="301" alt="image" src="https://github.com/user-attachments/assets/50ad793d-bddc-44b5-915a-b569b7cb5050" />

#### Ondersteunde knoppen

| Entiteit | Beschrijving | Installateurscode vereist |
| ----------------------------------- | ----------------------------------------------------------- | :---: |
| `button.alarmfout_resetten` | Alarmfouten resetten (beweging, opening en sabotage) | Nee |
| `button.radioverbindingsfout_resetten` | Radioverbindingsfouten tussen de centrale en de sensoren resetten | Nee |
| `button.batterijfout_resetten` | Batterijfouten resetten | Nee |
| `button.gegevens_vernieuwen` | Werkt de gegevens van de centrale bij | Nee |
| `button.datum_en_tijd_van_de_centrale_lezen` | Leest de datum en tijd die momenteel in de centrale zijn opgeslagen | Ja |
| `button.datum_en_tijd_van_de_centrale_synchroniseren` | Synchroniseert datum en tijd van de centrale met de lokale datum en tijd van Home Assistant | Ja |
| `button.koppelgeheugen_openen` * | **Geheugen openen** — Zet de centrale 2 minuten in de pauzestand voor onderhoud, zoals het vervangen van batterijen; maakt ook het koppelen van nieuwe apparaten mogelijk. | Ja |
| `button.koppelgeheugen_sluiten` * | **Geheugen sluiten** — Beëindigt de geheugen-/pauzestand van de centrale. | Ja |



*De entiteits-ID's zijn voorbeelden; Home Assistant kan gelokaliseerde ID's maken. Installateursgegevens en een uitgeschakeld alarm zijn vereist. De centrale heeft geen PAUZE-schakelaar en geen uitleesbare geheugenstatus.

#### ⏸️ Elementen pauzeren / opnieuw activeren:

Wanneer **Installateur**-gegevens zijn ingesteld, maakt de integratie voor elk compatibel element een `(PAUZE)`-schakelaar aan in de apparaatcategorie **Diagnostiek**.

- **ON**: element actief
- **OFF**: element gepauzeerd
De opdracht gebruikt tijdelijk het **Installateur**-account en maakt daarna automatisch opnieuw verbinding met het **Gebruiker**-account.
De pagina *Elementenlijst* van de **Installateur**-gebruiker wordt gedetecteerd met een terugvaloptie tussen `/fr/i_listelmt.htm` en `/i_listelmt.htm` voor betere compatibiliteit tussen verschillende generaties centrales.

⚠️ Als de URL op jouw centrale anders is, laat het me weten zodat ik de integratie kan bijwerken.

De pictogrammen komen overeen met die van de bijbehorende binaire sensoren.

> Somfy-centrales staan slechts één sessie tegelijk toe. De integratie beheert daarom automatisch de tijdelijke sessiewissel bij het pauzeren of opnieuw activeren van een element.

| PAUZE-schakelaar voor elementen | Installateurscode vereist |
| --- | :---: |
| Alleen compatibele elementen | **Ja** |

#### 🔄 Dynamische vernieuwingsintervallen:
De vernieuwingsintervallen voor de ingeschakelde en uitgeschakelde alarmstatus zijn ook beschikbaar als twee `number`-entiteiten. De waarden kunnen rechtstreeks via de interface of door een automatisering worden gewijzigd om dynamisch aan te passen hoe vaak de centrale wordt uitgelezen en zo het [batterijverbruik te beperken](https://github.com/AuroreVgn/somfy-protexial/wiki/Optimisation-de-la-dur%C3%A9e-de-vie-des-piles-de-la-Centrale#avec-un-intervalle-de-rafraichissement-variable).

De gekozen waarden blijven behouden na het herladen van de integratie of een herstart van Home Assistant.


#### ⚙️ Algemene instellingen van de centrale:

Wanneer **Installateur**-gegevens zijn ingesteld, kan de integratie ook verschillende algemene instellingen van de centrale vanuit Home Assistant lezen en wijzigen. Entiteiten worden alleen aangemaakt als de bijbehorende instelling op de centrale beschikbaar is.

| Entiteit | Beschrijving | Somfy-parameter | Installateurscode vereist |
| ------ | ----------- | --------------- | :---: |
| `number.inloopvertraging` | Ingangsvertraging van 1 tot 60 seconden | `tempoentree` | Ja |
| `switch.ding_dong_op_binnensirene` | Schakelt DING DONG op de binnensirene in of uit | `kiela` | Ja |
| `switch.pieptoon_van_de_zender` | Schakelt de pieptoon op de zender in of uit | `bipontransmiter` | Ja |
| `select.pieptoonniveau_van_de_sirenes` | Pieptoonniveau: Laag, Gemiddeld of Hoog | `biplevel` | Ja |
| `select.geluidsniveau_van_de_sirenes` | Geluidsniveau van de sirenes: Laag, Gemiddeld of Hoog | `sirenlevel` | Ja |

Wijzigingen worden uitgevoerd via het **Installateur**-account. Voor elke schrijfactie leest de integratie het actuele configuratieformulier van de centrale opnieuw en wijzigt alleen de gevraagde instelling, zodat alle andere instellingen behouden blijven.

De knop **Datum en tijd van de centrale lezen** leest de werkelijk in de centrale opgeslagen tijd en werkt de speciale sensor bij. **Datum en tijd synchroniseren** kopieert de lokale datum en tijd van Home Assistant naar de centrale. Ook deze functies gebruiken het **Installateur**-account.

#### 📜 Gebeurtenissenlogboek:

De integratie stelt het **gebeurtenissenlogboek** van de centrale beschikbaar via een aparte sensor. De **10 meest recente gebeurtenissen** zijn beschikbaar in het attribuut `events`, met datum, tijd, gebeurtenis, betrokken element en Somfy-code. De sensorstatus is de meest recente gebeurtenis.

Het logboek wordt alleen-lezen uitgelezen met het **Gebruiker**-account, zonder het Installateur-account te gebruiken. Het wordt maximaal eenmaal per 5 minuten vernieuwd om het aantal verzoeken aan de centrale te beperken. Als het uitlezen tijdelijk mislukt, blijven de laatst bekende gebeurtenissen behouden.

<a name="toc-section-3"></a>

## 📦 Installatie

### Optie A — Home Assistant Marketplace (HACS Default) — aanbevolen

Somfy Protexial staat nu in de officiële HACS Default-catalogus. In Home Assistant-versies met de Marketplace:

1. Open **Instellingen → Marketplace**.
2. Zoek naar **Somfy Protexial**.
3. Open de integratiepagina en kies **Installeren**.
4. Volg de instructies van Home Assistant.
5. Voeg de integratie toe via **Instellingen → Apparaten en diensten → Integratie toevoegen → Somfy Protexial**.

### Optie B — Klassieke HACS

Gebruikt u nog de klassieke HACS-interface, installeer de integratie dan met deze knop:

[![Open your Home Assistant instance and open a repository inside the Home Assistant Community Store.](https://my.home-assistant.io/badges/hacs_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?category=integration&repository=somfy-protexial&owner=AuroreVgn)

U kunt de integratie ook handmatig toevoegen in HACS:

1. Open **HACS → Integraties → ⋮ → Aangepaste repositories**.
2. Voeg `https://github.com/AuroreVgn/somfy-protexial` toe.
3. Kies de categorie **Integratie**.
4. Download **Somfy Protexial**.
5. Herstart Home Assistant indien nodig en voeg de integratie daarna toe via **Instellingen → Apparaten en diensten**.

### Optie C — Handmatige installatie

1. Download het archief van de [nieuwste release](https://github.com/AuroreVgn/somfy-protexial/releases/latest).
2. Maak indien nodig de map `custom_components` aan in de map met `configuration.yaml`.
3. Maak daarin `custom_components/somfy_protexial` aan.
4. Kopieer de inhoud van de component `somfy_protexial` naar die map.
5. Herstart Home Assistant en voeg de integratie daarna toe via **Instellingen → Apparaten en diensten**.


<a name="toc-section-4"></a>

## ⚙️ Configuratie

- Voeg de integratie toe via [![Open your Home Assistant instance and start setting up a new integration.](https://my.home-assistant.io/badges/config_flow_start.svg)](https://my.home-assistant.io/redirect/config_flow_start/?domain=somfy_protexial) of handmatig.
- Instellingen → Apparaten en diensten → + Integratie toevoegen → Somfy Protexial

### 1. Adres van de alarmcentrale

- Voer de URL van de lokale webinterface van uw alarmcentrale in:
  `http://192.168.1.234` of `http://192.168.1.234:9876`

</br>

<img src="assets/welcome.png" width="50%"><img src="assets/login_io.jpeg" width="50%">

### 2. Gebruikersgegevens

- Gebruikersnaam: `"u"` (**laat de vooraf ingevulde waarde ongewijzigd**)
- Wachtwoord: voer uw gebruikelijke wachtwoord in.
- Authenticatiecode: voer de code van uw authenticatiekaart in die overeenkomt met de gevraagde challenge.

<img src="assets/step2.png" width="50%">

### 3. Aanvullende configuratie

De verschillende inschakelmodi zijn gebaseerd op de zones die in de Somfy-alarmcentrale zijn geconfigureerd:

- **Afwezigheidsmodus** (altijd geconfigureerd): zones A+B+C
- **Nachtmodus** (optioneel): zones A, B, C, A+B, B+C of A+C
- **Aanwezigheidsmodus** (optioneel): zones A, B, C, A+B, B+C of A+C


**Afzonderlijke openingssensoren** (standaard ingeschakeld): deze optie maakt voor elk compatibel openingsapparaat een aparte binaire sensor aan. De entity-ID is gebaseerd op die van de algemene sensor, met het achtervoegsel `_opening`. De sensor geeft uitsluitend de fysieke status weer: `on` wanneer de opening open is en `off` wanneer deze gesloten is. De algemene sensor behoudt zijn huidige werking, inclusief storingen en het intrusiegeheugen. Je kunt deze optie wijzigen tijdens de eerste configuratie of later via het tandwielmenu van de integratie. De optie gebruikt gegevens die de integratie al heeft opgehaald en voegt geen extra verzoeken aan de centrale toe.

**In-/uitschakelcode:** als je een code opgeeft, blijft deze altijd vereist voor het uitschakelen. Met de optie **Code vereisen voor inschakelen** kun je kiezen of de code ook bij het inschakelen moet worden ingevoerd.

**Vernieuwingsintervallen:** twee intervallen, elk van 0 seconden* tot 24 uur (86.400 seconden):
- **alarm ingeschakeld** (ten minste één zone ingeschakeld): standaard 60 seconden (een korter interval wordt niet aanbevolen, omdat de webinterface van het alarm instabiel kan worden);
- **alarm uitgeschakeld**: standaard 900 seconden (15 min), om het batterijverbruik van de centrale te beperken.

De integratie schakelt na elke vernieuwing automatisch tussen beide intervallen.
*De waarde `0` schakelt automatisch vernieuwen uit. Met de knop **Gegevens vernieuwen** kan op elk moment handmatig een synchronisatie worden uitgevoerd. Beide waarden kunnen daarna dynamisch worden gewijzigd via twee `number`-entiteiten.

> [!NOTE]
> In- en uitschakelen via Home Assistant wordt onmiddellijk verwerkt. Als het alarm buiten Home Assistant wordt ingeschakeld (via het toetsenbord, een afstandsbediening of de Somfy-app) terwijl het uitgeschakeld is, wordt de wijziging pas bij de volgende vernieuwing gedetecteerd (uiterlijk na het interval voor de uitgeschakelde status) of wanneer je op **Gegevens vernieuwen** drukt.

**Installateur-account (optioneel):** vul de gebruikersnaam (standaard `i`) en het wachtwoord van de Installateur alleen in als je de `(PAUZE)`-schakelaars wilt gebruiken om afzonderlijke elementen te pauzeren of opnieuw te activeren. De normale alarmbediening blijft het **Gebruiker**-account gebruiken. Het Installateur-account is ook vereist voor het lezen en synchroniseren van datum/tijd en voor de hierboven beschreven algemene instellingen van de centrale.
<a name="toc-section-5"></a>

## ⚠️ Opmerkingen

### Lovelace-kaart voor Home Assistant (status en bediening)

Er is een speciale [Lovelace-kaart](https://github.com/developpeurbox/somfy-protexial-card) ontwikkeld voor deze integratie.

### Mushroom Template-kaart (apparaatdetails)

Een Home Assistant-template om elk alarmapparaat met zijn attributen (batterij, verbinding, enz.) weer te geven is [hier](https://github.com/AuroreVgn/somfy-protexial/blob/main/assets/Template%20Home%20Assistant) beschikbaar.

<img width="485" height="127" alt="image" src="https://github.com/user-attachments/assets/d4f385c0-0171-4968-b369-c4cb86d8409e" />

### Versiecompatibiliteit

De compatibiliteitslijst bovenaan deze pagina is **niet volledig**. Het is goed mogelijk dat deze integratie ook compatibel is met andere versies van Somfy-alarmcentrales. Laat het gerust weten als u een andere versie succesvol hebt getest.

Het bouwjaar of de generatie van de webinterface van uw alarmcentrale wordt onderaan de pagina's weergegeven:

<img src="assets/version.png" width="30%">

Sommige centrales stellen hun firmwareversie ook beschikbaar via:

*http://192.168.1.234/cfg/vers*

of

*http://192.168.1.234:9876/cfg/vers*

### Gebruik van de originele webinterface

⚠️ **De alarmcentrale ondersteunt slechts één actieve gebruikerssessie tegelijk. Als u de originele webinterface wilt gebruiken, moet u deze integratie tijdelijk uitschakelen.**

### Gebruik van de originele mobiele app

⚠️ De officiële **Somfy Alarme**-app kan ook worden gebruikt terwijl deze integratie actief is.

⚠️ De app 'Somfy Alarme' werkt niet meer zodra de [Somfy-servers zijn uitgeschakeld](https://github.com/AuroreVgn/somfy-protexial/wiki/Arr%C3%AAt-de-la-2G-et-des-serveurs-alarmsomfy.eu-%E2%80%90-%C3%A9tude-d'impact-et-solution#arr%C3%AAt-des-serveurs-somfyalarmeu).

### De integratie opnieuw configureren

De integratie ondersteunt volledige herconfiguratie rechtstreeks vanuit de grafische gebruikersinterface van Home Assistant.

<a name="toc-section-6"></a>

## 🤝 Bijdragen zijn welkom!

Wilt u bijdragen aan het project? Raadpleeg dan de [Contribution guidelines](CONTRIBUTING.md).

<a name="toc-section-7"></a>

## 🙏 Dankwoord

Deze integratie is grotendeels gebaseerd op het werk van [@Ludeeus](https://github.com/ludeeus) en het project [integration_blueprint][integration_blueprint].

---

[integration_blueprint]: https://github.com/custom-components/integration_blueprint
[hacs]: https://hacs.xyz
[hacsbadge]: https://img.shields.io/badge/HACS-Custom-orange.svg?style=flat-square
[license-shield]: https://img.shields.io/github/license/the8tre/somfy-protexial.svg?style=flat-square
[maintenance-shield]: https://img.shields.io/badge/maintainer-%40the8tre-blue.svg?style=flat-square
[releases-shield]: https://img.shields.io/github/v/release/AuroreVgn/somfy-protexial.svg?style=flat-square
[releases]: https://github.com/AuroreVgn/somfy-protexial/releases
[user_profile]: https://github.com/AuroreVgn
