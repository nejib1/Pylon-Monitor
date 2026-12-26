<a href="https://pylon-monitor.com/"><img src="assets/hero-en.jpg" alt="Pylon-Monitor next to a phone showing the battery charge: see every battery, every cell" width="100%"></a>

# Pylon-Monitor: WiFi monitor for Pylontech batteries

**English** · [Français](README.fr.md) · [Deutsch](README.de.md) · [Nederlands](README.nl.md) · [Español](README.es.md) · [Italiano](README.it.md)

A small box that plugs into the **Console port** of a Pylontech battery and shows what the inverter does not: the charge, health, temperature and voltage of **every battery and every cell**. You read it on its screen, on your phone, or in **Home Assistant, MQTT, Node-RED** and anything else that reads JSON. No app, no account, no subscription.

**[Choose a model](https://pylon-monitor.com/models)** · **[Install it](https://pylon-monitor.com/quickstart)** · **[Home Assistant](https://pylon-monitor.com/home-assistant)** · **[Firmware](https://pylon-monitor.com/firmware)** · **[Ask a question](https://pylon-monitor.com/contact)**

This repository holds the documentation and the ready-to-use examples.

## What you see

- **Charge, power, time left** until full or empty
- **Voltage of every cell**, lowest and highest marked
- **Health (SOH), cycles, temperature** of each battery
- **Alarms on your phone** for low charge or high temperature
- **Up to 16 batteries** on one device, mixed models included

<p align="center"><img src="assets/screen-en.webp" alt="The animated screen of the V3 Premium: charge, power, time left, each battery (the V2 starts with everything on one still screen)" width="320"></p>

<img src="assets/batteries-en.jpg" alt="Online dashboard: three batteries side by side with charge, voltage, temperature, health and cells" width="100%">

*The free online dashboard, if you want it: each battery as its own electronics sees it, with 4 months of history.*

## Does it work with my battery?

| Battery | Connection |
|---|---|
| **US5000, US5000C, UP5000, US3000C, US3000, US2000C, Force-L1** | Plugs straight in, cable supplied |
| **US2000B, US2000 Plus, US2500, UP2500, Sonnen 2500 LFP2** | Works with an RJ11-to-RJ45 adapter cable, wired for the Pylontech console (not included, [ask us for the wiring](https://pylon-monitor.com/contact)) |
| **Force H2, H48050, Powercube X2** | High voltage: works through the management unit. These packs do not report health or cycles |
| **US3000D** | Works. With a US3000D as master, health and cycles are only available for the master ([why](https://pylon-monitor.com/guides/pylontech-us3000d-monitoring)) |

Another brand? See [MoniWatt](https://moniwatt.com), the same idea for other batteries and inverters.

## The four models

Same readings, same software, same free updates. Only the box changes.

| | <img src="assets/model-v3-premium.png" alt="Pylon-Monitor V3 Premium" width="170"><br>V3 Premium | <img src="assets/model-v2.png" alt="Pylon-Monitor V2" width="170"><br>V2 | <img src="assets/model-v3-lite.png" alt="Pylon-Monitor V3 Lite" width="170"><br>V3 Lite | <img src="assets/model-v2-lite.png" alt="Pylon-Monitor V2 Lite" width="170"><br>V2 Lite |
|---|:---:|:---:|:---:|:---:|
| **Screen** | 1.8″ colour, night mode | 1.8″ colour | none | none |
| **Case** | black and gold | white | black and gold | white |
| **Battery port** | surge-protected | standard | surge-protected | standard |
| **Size** | 75 × 75 × 25 mm | 70 × 70 × 32 mm | 66 × 57 × 25 mm | 66 × 57 × 27 mm |

[Compare the models and see the prices](https://pylon-monitor.com/models)

## Set it up in two minutes

1. Plug the RJ45 cable into the **Console** port of the master battery, the other end into the Pylon-Monitor.
2. Power it over USB-C with any 5 V phone charger.
3. On your phone, join the WiFi network `PylonMonitor-Setup` and pick your home network (2.4 GHz).
4. Open <http://pylon-monitor.local> and create your password.

<p align="center"><img src="assets/console-port.jpg" alt="RJ45 cable plugged into the Console port of a Pylontech battery" width="480"></p>

> [!IMPORTANT]
> **Several batteries?** The cable between them must leave **LINK PORT 1** of the master and enter **LINK PORT 0** of the next one. The other way round, only one battery shows up.

[Full installation guide](https://pylon-monitor.com/installation), with a video and troubleshooting.

## Home Assistant

**With MQTT (recommended).** On the device, open *Settings* and fill in 4 fields: broker address, port, user, password. 11 sensors appear by themselves in Home Assistant, plus 5 for each battery. No YAML, no HACS.

**Without a broker.** The *Settings* page writes the REST block for you, with your address and your key already in it.

[Dashboard card](examples/home-assistant-dashboard-card.yaml) · [Automations](examples/home-assistant-automations.yaml) · [Energy dashboard](examples/home-assistant-energy-dashboard.yaml) · [REST sensors](examples/home-assistant-rest-sensor.yaml)

Details: [docs/home-assistant.md](docs/home-assistant.md) · [step-by-step guide](https://pylon-monitor.com/home-assistant)

## JSON API

One address on your network gives you everything the device reads:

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

The key is on the device: *Settings › Access key*. All the fields: [docs/json-api.md](docs/json-api.md).

## Other systems

- **Node-RED**: [a flow to import](examples/node-red-flow.json)
- **openHAB**: [things and items to copy](examples/openhab)
- **Python**: [a script without dependencies](examples/read_battery.py)
- **Jeedom, Domoticz, ioBroker, Grafana**: [how to connect them](docs/integrations.md)

## Privacy and safety

- **Read only.** It never changes a setting of your battery.
- **Local first.** Screen, dashboard, API and MQTT work without internet. The online dashboard is optional.
- **Your own password**, created on first access. There is no default password.
- **No surprise updates.** You decide when to install one.

## Firmware

Free for life, installed from the device’s own *Update firmware* page. Your settings are kept.

| Model | Current version |
|---|---|
| V3 Premium (black, with screen) | <!--fw:gen3-->**v1.3.1**<!--/fw--> |
| V3 Lite (black, no screen) | <!--fw:gen3-lite-->**v1.3.1**<!--/fw--> |
| V2 (white, with screen) | <!--fw:gen2-->**v3.7.1**<!--/fw--> |
| V2 Lite (white, no screen) | <!--fw:lite-->**v1.3.6**<!--/fw--> |
| First generation (white, with screen, shipped before 5 September 2026) | <!--fw:gen1-->**v3.1.4**<!--/fw--> |

> [!WARNING]
> **Each model has its own file. Never install the file of another model:** it can damage the device. The link on your *Update firmware* page always opens the right one.

[Downloads and what’s new](https://pylon-monitor.com/firmware) · [Repair a device over USB](https://pylon-monitor.com/reset)

## Questions

<details><summary><b>Can it control my battery?</b></summary>

No. It only reads. Think of it as a very detailed meter.

</details>
<details><summary><b>Do I need one per battery?</b></summary>

No, one per stack: it plugs into the master and reads up to 16 batteries. Two separate stacks need two devices.

</details>
<details><summary><b>Does it work without internet?</b></summary>

Yes. Only the optional online dashboard needs it.

</details>
<details><summary><b>I forgot my password.</b></summary>

Press the reset button 3 times in a row: the device goes back to factory settings and you create a new password.

</details>
<details><summary><b>Is it made by Pylontech?</b></summary>

No. Pylon-Monitor is an independent product, not affiliated with or endorsed by Pylontech.

</details>

[All the questions](https://pylon-monitor.com/faq)

## Help and licence

- A problem with an example? [Open an issue](https://github.com/nejib1/Pylon-Monitor/issues/new/choose). Never paste your access key in it.
- Anything else: [write to us](https://pylon-monitor.com/contact), a person answers.
- Documentation and examples: [CC BY 4.0](LICENSE). The firmware and the hardware design are not part of this repository.

Last updated: <!--date-->2026-12-26<!--/date-->
