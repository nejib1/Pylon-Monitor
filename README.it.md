<a href="https://pylon-monitor.com/it"><img src="assets/hero-it.jpg" alt="Pylon-Monitor accanto a un telefono con la carica: ogni batteria, ogni cella" width="100%"></a>

# Pylon-Monitor: monitoraggio WiFi delle batterie Pylontech

[English](README.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Nederlands](README.nl.md) · [Español](README.es.md) · **Italiano**

Un piccolo dispositivo che si collega alla **porta Console** di una batteria Pylontech e mostra ciò che l’inverter non dice: carica, salute, temperatura e tensione di **ogni batteria e di ogni cella**. Si legge sul suo schermo, sul telefono o in **Home Assistant, MQTT, Node-RED** e in tutto ciò che legge JSON. Senza app, senza account, senza abbonamento.

**[Scegliere un modello](https://pylon-monitor.com/it/models)** · **[Installarlo](https://pylon-monitor.com/it/quickstart)** · **[Home Assistant](https://pylon-monitor.com/it/home-assistant)** · **[Firmware](https://pylon-monitor.com/it/firmware)** · **[Fare una domanda](https://pylon-monitor.com/it/contact)**

Questo repository contiene la documentazione (in inglese) ed esempi pronti all’uso.

## Che cosa si vede

- **Carica, potenza, tempo rimanente** fino a piena o scarica
- **Tensione di ogni cella**, con la più bassa e la più alta evidenziate
- **Salute (SOH), cicli, temperatura** di ogni batteria
- **Allarmi sul telefono** per carica bassa o temperatura alta
- **Fino a 16 batterie** su un solo dispositivo, anche modelli misti

<p align="center"><img src="assets/screen-it.webp" alt="Lo schermo animato del V3 Premium: carica, potenza, tempo rimanente, ogni batteria (il V2 parte con tutto su un solo schermo fisso)" width="320"></p>

<img src="assets/batteries-it.jpg" alt="Dashboard online: tre batterie affiancate con carica, tensione, temperatura, salute e celle" width="100%">

*La dashboard online gratuita, per chi la vuole: ogni batteria vista dalla propria elettronica, con 4 mesi di storico.*

## Funziona con la mia batteria?

| Batteria | Collegamento |
|---|---|
| **US5000, US5000C, UP5000, US3000C, US3000, US2000C, Force-L1** | Si collega direttamente, cavo incluso |
| **US2000B, US2000 Plus, US2500, UP2500, Sonnen 2500 LFP2** | Con un cavo adattatore da RJ11 a RJ45 cablato per la console Pylontech (non incluso, [chiedeteci lo schema](https://pylon-monitor.com/it/contact)) |
| **Force H2, H48050, Powercube X2** | Alta tensione: lettura tramite l’unità di gestione. Questi sistemi non comunicano né la salute né i cicli |
| **US3000D** | Funziona. Con una US3000D come master, salute e cicli sono disponibili solo per il master ([perché](https://pylon-monitor.com/it/guides/pylontech-us3000d-monitoring)) |

Un’altra marca? C’è [MoniWatt](https://moniwatt.com), la stessa idea per altre batterie e altri inverter.

## I quattro modelli

Stesse misure, stesso software, stessi aggiornamenti gratuiti. Cambia solo il dispositivo.

| | <img src="assets/model-v3-premium.png" alt="Pylon-Monitor V3 Premium" width="170"><br>V3 Premium | <img src="assets/model-v2.png" alt="Pylon-Monitor V2" width="170"><br>V2 | <img src="assets/model-v3-lite.png" alt="Pylon-Monitor V3 Lite" width="170"><br>V3 Lite | <img src="assets/model-v2-lite.png" alt="Pylon-Monitor V2 Lite" width="170"><br>V2 Lite |
|---|:---:|:---:|:---:|:---:|
| **Schermo** | 1,8″ a colori, modalità notte | 1,8″ a colori | nessuno | nessuno |
| **Case** | nero e oro | bianco | nero e oro | bianco |
| **Porta batteria** | protetta dalle sovratensioni | standard | protetta dalle sovratensioni | standard |
| **Dimensioni** | 75 × 75 × 25 mm | 70 × 70 × 32 mm | 66 × 57 × 25 mm | 66 × 57 × 27 mm |

[Confrontare i modelli e vedere i prezzi](https://pylon-monitor.com/it/models)

## Pronto in due minuti

1. Collegare il cavo RJ45 alla porta **Console** della batteria master e l’altra estremità al Pylon-Monitor.
2. Alimentarlo via USB-C con un qualsiasi caricatore da telefono a 5 V.
3. Dal telefono, collegarsi alla rete WiFi `PylonMonitor-Setup` e scegliere la rete di casa (2,4 GHz).
4. Aprire <http://pylon-monitor.local> e creare la password.

<p align="center"><img src="assets/console-port.jpg" alt="Cavo RJ45 collegato alla porta Console di una batteria Pylontech" width="480"></p>

> [!IMPORTANT]
> **Più batterie?** Il cavo che le unisce deve partire da **LINK PORT 1** sul master e arrivare a **LINK PORT 0** della successiva. Al contrario, compare una sola batteria.

[Guida completa all’installazione](https://pylon-monitor.com/it/installation), con video e risoluzione dei problemi.

## Home Assistant

**Con MQTT (consigliato).** Sul dispositivo, aprire *Impostazioni* e compilare 4 campi: indirizzo del broker, porta, utente, password. In Home Assistant compaiono da soli 11 sensori, più 5 per batteria. Niente YAML, niente HACS.

**Senza broker.** La pagina *Impostazioni* scrive il blocco REST, con indirizzo e chiave già inseriti.

[Scheda per la dashboard](examples/home-assistant-dashboard-card.yaml) · [Automazioni](examples/home-assistant-automations.yaml) · [Dashboard energia](examples/home-assistant-energy-dashboard.yaml) · [Sensori REST](examples/home-assistant-rest-sensor.yaml)

Dettagli: [docs/home-assistant.md](docs/home-assistant.md) (inglese) · [guida passo passo](https://pylon-monitor.com/it/home-assistant)

## API JSON

Un solo indirizzo sulla rete fornisce tutto ciò che il dispositivo legge:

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

La chiave si trova sul dispositivo: *Impostazioni › Chiave di accesso*. Tutti i campi: [docs/json-api.md](docs/json-api.md).

## Altri sistemi

- **Node-RED**: [un flow da importare](examples/node-red-flow.json)
- **openHAB**: [things e items da copiare](examples/openhab)
- **Python**: [uno script senza dipendenze](examples/read_battery.py)
- **Jeedom, Domoticz, ioBroker, Grafana**: [come collegarli](docs/integrations.md)

## Privacy e sicurezza

- **Sola lettura.** Non cambia mai un’impostazione della batteria.
- **Prima di tutto locale.** Schermo, dashboard, API e MQTT funzionano senza internet. La dashboard online è facoltativa.
- **Una password propria**, creata al primo accesso. Non esiste una password predefinita.
- **Nessun aggiornamento a sorpresa.** Si decide da soli quando installarlo.

## Firmware

Gratuito a vita, si installa dalla pagina *Aggiorna firmware* del dispositivo. Le impostazioni restano.

| Modello | Versione attuale |
|---|---|
| V3 Premium (nero, con schermo) | <!--fw:gen3-->**v1.3.1**<!--/fw--> |
| V3 Lite (nero, senza schermo) | <!--fw:gen3-lite-->**v1.3.1**<!--/fw--> |
| V2 (bianco, con schermo) | <!--fw:gen2-->**v3.7.1**<!--/fw--> |
| V2 Lite (bianco, senza schermo) | <!--fw:lite-->**v1.3.6**<!--/fw--> |
| Prima generazione (bianco, con schermo, spedito prima del 5 settembre 2026) | <!--fw:gen1-->**v3.1.4**<!--/fw--> |

> [!WARNING]
> **Ogni modello ha il proprio file. Non installare mai quello di un altro modello:** può danneggiare il dispositivo. Il link nella pagina *Aggiorna firmware* apre sempre quello giusto.

[Download e novità](https://pylon-monitor.com/it/firmware) · [Riparare un dispositivo via USB](https://pylon-monitor.com/it/reset)

## Domande

<details><summary><b>Può comandare la batteria?</b></summary>

No, legge soltanto. È un misuratore molto dettagliato.

</details>
<details><summary><b>Ne serve uno per batteria?</b></summary>

No, uno per gruppo: si collega alla batteria master e legge fino a 16 batterie. Due gruppi separati richiedono due dispositivi.

</details>
<details><summary><b>Funziona senza internet?</b></summary>

Sì. Serve solo alla dashboard online, che è facoltativa.

</details>
<details><summary><b>Ho dimenticato la password.</b></summary>

Premere 3 volte di seguito il pulsante di reset: il dispositivo torna alle impostazioni di fabbrica e si crea una nuova password.

</details>
<details><summary><b>È un prodotto Pylontech?</b></summary>

No. Pylon-Monitor è un prodotto indipendente, non affiliato a Pylontech né approvato da essa.

</details>

[Tutte le domande](https://pylon-monitor.com/it/faq)

## Aiuto e licenza

- Un problema con un esempio? [Aprite una segnalazione](https://github.com/nejib1/Pylon-Monitor/issues/new/choose). Non incollateci mai la chiave di accesso.
- Per tutto il resto: [scriveteci](https://pylon-monitor.com/it/contact), risponde una persona.
- Documentazione ed esempi: [CC BY 4.0](LICENSE). Il firmware e il progetto del dispositivo non fanno parte di questo repository.

Aggiornato il <!--date-->2026-12-26<!--/date-->
