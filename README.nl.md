<a href="https://pylon-monitor.com/nl"><img src="assets/hero-nl.jpg" alt="Pylon-Monitor naast een telefoon met de laadstand: elke accu, elke cel" width="100%"></a>

# Pylon-Monitor: wifi-monitor voor Pylontech-accu’s

[English](README.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · **Nederlands** · [Español](README.es.md) · [Italiano](README.it.md)

Een klein apparaat voor de **Console-poort** van een Pylontech-accu. Het toont wat de omvormer niet vertelt: laadstand, gezondheid, temperatuur en spanning van **elke accu en elke cel**. Af te lezen op het scherm, op uw telefoon of in **Home Assistant, MQTT, Node-RED** en alles wat JSON leest. Geen app, geen account, geen abonnement.

**[Kies een model](https://pylon-monitor.com/nl/models)** · **[Installeren](https://pylon-monitor.com/nl/quickstart)** · **[Home Assistant](https://pylon-monitor.com/nl/home-assistant)** · **[Firmware](https://pylon-monitor.com/nl/firmware)** · **[Stel een vraag](https://pylon-monitor.com/nl/contact)**

Deze repository bevat de documentatie (in het Engels) en kant-en-klare voorbeelden.

## Wat u ziet

- **Laadstand, vermogen, resterende tijd** tot vol of leeg
- **Spanning van elke cel**, laagste en hoogste gemarkeerd
- **Gezondheid (SOH), cycli, temperatuur** van elke accu
- **Alarmen op uw telefoon** bij lage lading of hoge temperatuur
- **Tot 16 accu’s** op één apparaat, ook gemengde modellen

<p align="center"><img src="assets/screen-nl.webp" alt="Het geanimeerde scherm van de V3 Premium: laadstand, vermogen, resterende tijd, elke accu (de V2 start met alles op één stilstaand scherm)" width="320"></p>

<img src="assets/batteries-nl.jpg" alt="Online dashboard: drie accu’s naast elkaar met laadstand, spanning, temperatuur, gezondheid en cellen" width="100%">

*Het gratis online dashboard, als u dat wilt: elke accu zoals zijn eigen elektronica hem ziet, met 4 maanden historie.*

## Werkt het met mijn accu?

| Accu | Aansluiting |
|---|---|
| **US5000, US5000C, UP5000, US3000C, US3000, US2000C, Force-L1** | Direct aan te sluiten, kabel meegeleverd |
| **US2000B, US2000 Plus, US2500, UP2500, Sonnen 2500 LFP2** | Met een verloopkabel van RJ11 naar RJ45, bedraad voor de Pylontech-console (niet inbegrepen, [vraag ons het schema](https://pylon-monitor.com/nl/contact)) |
| **Force H2, H48050, Powercube X2** | Hoogspanning: uitlezen via de beheerunit. Deze systemen melden geen gezondheid en geen cycli |
| **US3000D** | Werkt. Met een US3000D als master zijn gezondheid en cycli alleen voor de master beschikbaar ([waarom](https://pylon-monitor.com/nl/guides/pylontech-us3000d-monitoring)) |

Een ander merk? Bekijk [MoniWatt](https://moniwatt.com), hetzelfde idee voor andere accu’s en omvormers.

## De vier modellen

Dezelfde metingen, dezelfde software, dezelfde gratis updates. Alleen het apparaat verschilt.

| | <img src="assets/model-v3-premium.png" alt="Pylon-Monitor V3 Premium" width="170"><br>V3 Premium | <img src="assets/model-v2.png" alt="Pylon-Monitor V2" width="170"><br>V2 | <img src="assets/model-v3-lite.png" alt="Pylon-Monitor V3 Lite" width="170"><br>V3 Lite | <img src="assets/model-v2-lite.png" alt="Pylon-Monitor V2 Lite" width="170"><br>V2 Lite |
|---|:---:|:---:|:---:|:---:|
| **Scherm** | 1,8″ kleur, nachtstand | 1,8″ kleur | geen | geen |
| **Behuizing** | zwart en goud | wit | zwart en goud | wit |
| **Accupoort** | beschermd tegen overspanning | standaard | beschermd tegen overspanning | standaard |
| **Afmetingen** | 75 × 75 × 25 mm | 70 × 70 × 32 mm | 66 × 57 × 25 mm | 66 × 57 × 27 mm |

[Vergelijk de modellen en bekijk de prijzen](https://pylon-monitor.com/nl/models)

## In twee minuten klaar

1. Steek de RJ45-kabel in de **Console**-poort van de master-accu, het andere uiteinde in de Pylon-Monitor.
2. Voed hem via USB-C met een willekeurige 5V-telefoonlader.
3. Kies op uw telefoon het wifi-netwerk `PylonMonitor-Setup` en selecteer uw thuisnetwerk (2,4 GHz).
4. Open <http://pylon-monitor.local> en maak uw wachtwoord aan.

<p align="center"><img src="assets/console-port.jpg" alt="RJ45-kabel in de Console-poort van een Pylontech-accu" width="480"></p>

> [!IMPORTANT]
> **Meerdere accu’s?** De verbindingskabel moet bij de master uit **LINK PORT 1** komen en bij de volgende in **LINK PORT 0** gaan. Andersom verschijnt er maar één accu.

[Volledige installatiegids](https://pylon-monitor.com/nl/installation), met video en hulp bij problemen.

## Home Assistant

**Met MQTT (aanbevolen).** Open *Instellingen* op het apparaat en vul 4 velden in: adres van de broker, poort, gebruiker, wachtwoord. Er verschijnen vanzelf 11 sensoren in Home Assistant, plus 5 per accu. Geen YAML, geen HACS.

**Zonder broker.** De pagina *Instellingen* schrijft het REST-blok voor u, met uw adres en sleutel al ingevuld.

[Dashboardkaart](examples/home-assistant-dashboard-card.yaml) · [Automatiseringen](examples/home-assistant-automations.yaml) · [Energiedashboard](examples/home-assistant-energy-dashboard.yaml) · [REST-sensoren](examples/home-assistant-rest-sensor.yaml)

Details: [docs/home-assistant.md](docs/home-assistant.md) (Engels) · [stap-voor-stapgids](https://pylon-monitor.com/nl/home-assistant)

## JSON API

Eén adres op uw netwerk geeft alles wat het apparaat leest:

```bash
curl "http://pylon-monitor.local/api.json?key=ACCESS-KEY"
```

```json
{
  "summary": {
    "soc": 94,
    "voltage": 48.62,
    "current": -7.20,
    "power": -350.10,
    "state": "Discharging"
  },
  "health": { "soh": 96, "cycles": 486 },
  "cells": { "min": 3238, "max": 3250, "delta": 12 }
}
```

De sleutel staat op het apparaat: *Instellingen › Toegangssleutel*. Alle velden: [docs/json-api.md](docs/json-api.md).

## Andere systemen

- **Node-RED**: [een flow om te importeren](examples/node-red-flow.json)
- **openHAB**: [things en items om te kopiëren](examples/openhab)
- **Python**: [een script zonder afhankelijkheden](examples/read_battery.py)
- **Jeedom, Domoticz, ioBroker, Grafana**: [zo koppelt u ze](docs/integrations.md)

## Privacy en veiligheid

- **Alleen lezen.** Het verandert nooit een instelling van uw accu.
- **Lokaal eerst.** Scherm, dashboard, API en MQTT werken zonder internet. Het online dashboard is optioneel.
- **Uw eigen wachtwoord**, aangemaakt bij het eerste gebruik. Er is geen standaardwachtwoord.
- **Geen onverwachte updates.** U bepaalt wanneer u er een installeert.

## Firmware

Levenslang gratis, te installeren via de pagina *Firmware-update* van het apparaat. Uw instellingen blijven bewaard.

| Model | Huidige versie |
|---|---|
| V3 Premium (zwart, met scherm) | <!--fw:gen3-->**v1.3.1**<!--/fw--> |
| V3 Lite (zwart, zonder scherm) | <!--fw:gen3-lite-->**v1.3.1**<!--/fw--> |
| V2 (wit, met scherm) | <!--fw:gen2-->**v3.7.1**<!--/fw--> |
| V2 Lite (wit, zonder scherm) | <!--fw:lite-->**v1.3.6**<!--/fw--> |
| Eerste generatie (wit, met scherm, verzonden vóór 5 september 2026) | <!--fw:gen1-->**v3.1.4**<!--/fw--> |

> [!WARNING]
> **Elk model heeft zijn eigen bestand. Installeer nooit het bestand van een ander model:** dat kan het apparaat beschadigen. De link op uw pagina *Firmware-update* opent altijd het juiste.

[Downloads en nieuws](https://pylon-monitor.com/nl/firmware) · [Apparaat herstellen via USB](https://pylon-monitor.com/nl/reset)

## Vragen

<details><summary><b>Kan het mijn accu aansturen?</b></summary>

Nee, het leest alleen. Zie het als een zeer nauwkeurige meter.

</details>
<details><summary><b>Heb ik er één per accu nodig?</b></summary>

Nee, één per groep: het zit op de master en leest tot 16 accu’s. Twee aparte groepen vragen twee apparaten.

</details>
<details><summary><b>Werkt het zonder internet?</b></summary>

Ja. Alleen het optionele online dashboard heeft internet nodig.

</details>
<details><summary><b>Ik ben mijn wachtwoord vergeten.</b></summary>

Druk 3 keer achter elkaar op de resetknop: het apparaat gaat terug naar de fabrieksinstellingen en u maakt een nieuw wachtwoord aan.

</details>
<details><summary><b>Is dit een product van Pylontech?</b></summary>

Nee. Pylon-Monitor is een onafhankelijk product, niet verbonden met of goedgekeurd door Pylontech.

</details>

[Alle vragen](https://pylon-monitor.com/nl/faq)

## Hulp en licentie

- Een probleem met een voorbeeld? [Open een issue](https://github.com/nejib1/Pylon-Monitor/issues/new/choose). Plak er nooit uw toegangssleutel in.
- Voor al het andere: [schrijf ons](https://pylon-monitor.com/nl/contact), een mens antwoordt.
- Documentatie en voorbeelden: [CC BY 4.0](LICENSE). De firmware en het hardware-ontwerp horen niet bij deze repository.

Bijgewerkt op <!--date-->2026-12-29<!--/date-->
