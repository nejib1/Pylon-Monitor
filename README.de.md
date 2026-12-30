<a href="https://pylon-monitor.com/de"><img src="assets/hero-de.jpg" alt="Pylon-Monitor neben einem Handy mit dem Ladestand: jede Batterie, jede Zelle" width="100%"></a>

# Pylon-Monitor: WLAN-Überwachung für Pylontech-Batterien

[English](README.md) · [Français](README.fr.md) · **Deutsch** · [Nederlands](README.nl.md) · [Español](README.es.md) · [Italiano](README.it.md)

Ein kleines Gerät für den **Console-Anschluss** einer Pylontech-Batterie. Es zeigt, was der Wechselrichter nicht verrät: Ladestand, Gesundheit, Temperatur und Spannung **jeder Batterie und jeder Zelle**. Ablesbar auf dem Display, auf dem Handy oder in **Home Assistant, MQTT, Node-RED** und allem, was JSON versteht. Ohne App, ohne Konto, ohne Abo.

**[Modell wählen](https://pylon-monitor.com/de/models)** · **[Installieren](https://pylon-monitor.com/de/quickstart)** · **[Home Assistant](https://pylon-monitor.com/de/home-assistant)** · **[Firmware](https://pylon-monitor.com/de/firmware)** · **[Frage stellen](https://pylon-monitor.com/de/contact)**

Dieses Repository enthält die Dokumentation (auf Englisch) und fertige Beispiele.

## Was Sie sehen

- **Ladestand, Leistung, Restzeit** bis voll oder leer
- **Spannung jeder Zelle**, niedrigste und höchste markiert
- **Gesundheit (SOH), Zyklen, Temperatur** jeder Batterie
- **Alarme aufs Handy** bei niedrigem Ladestand oder hoher Temperatur
- **Bis zu 16 Batterien** an einem Gerät, auch gemischte Modelle

<p align="center"><img src="assets/screen-de.webp" alt="Das animierte Display des V3 Premium: Ladestand, Leistung, Restzeit, jede Batterie (das V2 startet mit allem auf einem ruhigen Bildschirm)" width="320"></p>

<img src="assets/batteries-de.jpg" alt="Online-Dashboard: drei Batterien nebeneinander mit Ladestand, Spannung, Temperatur, Gesundheit und Zellen" width="100%">

*Das kostenlose Online-Dashboard, wenn Sie es möchten: jede Batterie, wie ihre eigene Elektronik sie sieht, mit 4 Monaten Verlauf.*

## Passt es zu meiner Batterie?

| Batterie | Anschluss |
|---|---|
| **US5000, US5000C, UP5000, US3000C, US3000, US2000C, Force-L1** | Direkt anschließbar, Kabel liegt bei |
| **US2000B, US2000 Plus, US2500, UP2500, Sonnen 2500 LFP2** | Mit einem Adapterkabel RJ11 auf RJ45, belegt für die Pylontech-Konsole (nicht enthalten, [Belegung bei uns anfragen](https://pylon-monitor.com/de/contact)) |
| **Force H2, H48050, Powercube X2** | Hochvolt: Auslesen über die Steuereinheit. Diese Systeme melden weder Gesundheit noch Zyklen |
| **US3000D** | Funktioniert. Mit einer US3000D als Master gibt es Gesundheit und Zyklen nur für den Master ([warum](https://pylon-monitor.com/de/guides/pylontech-us3000d-monitoring)) |

Eine andere Marke? [MoniWatt](https://moniwatt.com) bietet dasselbe für andere Batterien und Wechselrichter.

## Die vier Modelle

Gleiche Messwerte, gleiche Software, gleiche kostenlose Updates. Nur das Gerät ist anders.

| | <img src="assets/model-v3-premium.png" alt="Pylon-Monitor V3 Premium" width="170"><br>V3 Premium | <img src="assets/model-v2.png" alt="Pylon-Monitor V2" width="170"><br>V2 | <img src="assets/model-v3-lite.png" alt="Pylon-Monitor V3 Lite" width="170"><br>V3 Lite | <img src="assets/model-v2-lite.png" alt="Pylon-Monitor V2 Lite" width="170"><br>V2 Lite |
|---|:---:|:---:|:---:|:---:|
| **Display** | 1,8″ Farbe, Nachtmodus | 1,8″ Farbe | keines | keines |
| **Gehäuse** | schwarz und gold | weiß | schwarz und gold | weiß |
| **Batterieanschluss** | Überspannungsschutz | Standard | Überspannungsschutz | Standard |
| **Maße** | 75 × 75 × 25 mm | 70 × 70 × 32 mm | 66 × 57 × 25 mm | 66 × 57 × 27 mm |

[Modelle vergleichen und Preise ansehen](https://pylon-monitor.com/de/models)

## In zwei Minuten eingerichtet

1. RJ45-Kabel in den **Console**-Anschluss der Master-Batterie stecken, das andere Ende in den Pylon-Monitor.
2. Per USB-C mit einem beliebigen 5-V-Handyladegerät versorgen.
3. Am Handy das WLAN `PylonMonitor-Setup` wählen und Ihr Heimnetz eintragen (2,4 GHz).
4. <http://pylon-monitor.local> öffnen und Ihr Passwort anlegen.

<p align="center"><img src="assets/console-port.jpg" alt="RJ45-Kabel im Console-Anschluss einer Pylontech-Batterie" width="480"></p>

> [!IMPORTANT]
> **Mehrere Batterien?** Das Verbindungskabel muss am Master aus **LINK PORT 1** kommen und bei der nächsten in **LINK PORT 0** gehen. Andersherum erscheint nur eine Batterie.

[Ausführliche Installationsanleitung](https://pylon-monitor.com/de/installation) mit Video und Fehlerhilfe.

## Home Assistant

**Mit MQTT (empfohlen).** Am Gerät *Einstellungen* öffnen und 4 Felder ausfüllen: Broker-Adresse, Port, Benutzer, Passwort. In Home Assistant erscheinen 11 Sensoren von selbst, dazu 5 pro Batterie. Kein YAML, kein HACS.

**Ohne Broker.** Die Seite *Einstellungen* schreibt den REST-Block für Sie, Adresse und Schlüssel sind schon eingetragen.

[Dashboard-Karte](examples/home-assistant-dashboard-card.yaml) · [Automationen](examples/home-assistant-automations.yaml) · [Energie-Dashboard](examples/home-assistant-energy-dashboard.yaml) · [REST-Sensoren](examples/home-assistant-rest-sensor.yaml)

Details: [docs/home-assistant.md](docs/home-assistant.md) (Englisch) · [Schritt-für-Schritt-Anleitung](https://pylon-monitor.com/de/home-assistant)

## JSON API

Eine einzige Adresse in Ihrem Netz liefert alles, was das Gerät liest:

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

Der Schlüssel steht am Gerät: *Einstellungen › Zugangsschlüssel*. Alle Felder: [docs/json-api.md](docs/json-api.md).

## Andere Systeme

- **Node-RED**: [ein Flow zum Importieren](examples/node-red-flow.json)
- **openHAB**: [Things und Items zum Kopieren](examples/openhab)
- **Python**: [ein Skript ohne Abhängigkeiten](examples/read_battery.py)
- **Jeedom, Domoticz, ioBroker, Grafana**: [so werden sie verbunden](docs/integrations.md)

## Datenschutz und Sicherheit

- **Nur Lesen.** Es ändert nie eine Einstellung Ihrer Batterie.
- **Lokal zuerst.** Display, Dashboard, API und MQTT laufen ohne Internet. Das Online-Dashboard ist freiwillig.
- **Ihr eigenes Passwort**, beim ersten Zugriff angelegt. Ein Standardpasswort gibt es nicht.
- **Keine überraschenden Updates.** Sie entscheiden, wann eines installiert wird.

## Firmware

Kostenlos auf Lebenszeit, installiert über die Seite *Firmware-Update* des Geräts. Ihre Einstellungen bleiben erhalten.

| Modell | Aktuelle Version |
|---|---|
| V3 Premium (schwarz, mit Display) | <!--fw:gen3-->**v1.3.1**<!--/fw--> |
| V3 Lite (schwarz, ohne Display) | <!--fw:gen3-lite-->**v1.3.1**<!--/fw--> |
| V2 (weiß, mit Display) | <!--fw:gen2-->**v3.7.1**<!--/fw--> |
| V2 Lite (weiß, ohne Display) | <!--fw:lite-->**v1.3.6**<!--/fw--> |
| Erste Generation (weiß, mit Display, vor dem 5. September 2026 versandt) | <!--fw:gen1-->**v3.1.4**<!--/fw--> |

> [!WARNING]
> **Jedes Modell hat seine eigene Datei. Installieren Sie nie die Datei eines anderen Modells:** Sie kann das Gerät beschädigen. Der Link auf Ihrer Seite *Firmware-Update* öffnet immer die richtige.

[Downloads und Neuerungen](https://pylon-monitor.com/de/firmware) · [Gerät per USB reparieren](https://pylon-monitor.com/de/reset)

## Fragen

<details><summary><b>Kann es meine Batterie steuern?</b></summary>

Nein, es liest nur. Es ist ein sehr genaues Messgerät.

</details>
<details><summary><b>Brauche ich eines pro Batterie?</b></summary>

Nein, eines pro Stapel: Es hängt am Master und liest bis zu 16 Batterien. Zwei getrennte Stapel brauchen zwei Geräte.

</details>
<details><summary><b>Läuft es ohne Internet?</b></summary>

Ja. Nur das freiwillige Online-Dashboard braucht es.

</details>
<details><summary><b>Ich habe mein Passwort vergessen.</b></summary>

Drücken Sie dreimal hintereinander die Reset-Taste: Das Gerät geht auf Werkseinstellungen zurück und Sie legen ein neues Passwort an.

</details>
<details><summary><b>Ist das ein Produkt von Pylontech?</b></summary>

Nein. Pylon-Monitor ist ein unabhängiges Produkt, weder mit Pylontech verbunden noch von Pylontech empfohlen.

</details>

[Alle Fragen](https://pylon-monitor.com/de/faq)

## Hilfe und Lizenz

- Ein Problem mit einem Beispiel? [Issue eröffnen](https://github.com/nejib1/Pylon-Monitor/issues/new/choose). Bitte nie Ihren Zugangsschlüssel hineinkopieren.
- Alles andere: [Schreiben Sie uns](https://pylon-monitor.com/de/contact), ein Mensch antwortet.
- Dokumentation und Beispiele: [CC BY 4.0](LICENSE). Firmware und Hardware-Entwurf gehören nicht zu diesem Repository.

Aktualisiert am <!--date-->2026-12-30<!--/date-->
