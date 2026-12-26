<a href="https://pylon-monitor.com/fr"><img src="assets/hero-fr.jpg" alt="Le Pylon-Monitor à côté d’un téléphone qui affiche la charge : chaque batterie, chaque cellule" width="100%"></a>

# Pylon-Monitor : suivi WiFi des batteries Pylontech

[English](README.md) · **Français** · [Deutsch](README.de.md) · [Nederlands](README.nl.md) · [Español](README.es.md) · [Italiano](README.it.md)

Un petit boîtier qui se branche sur la **prise Console** d’une batterie Pylontech et montre ce que l’onduleur ne dit pas : la charge, la santé, la température et la tension de **chaque batterie et de chaque cellule**. À lire sur son écran, sur votre téléphone, ou dans **Home Assistant, MQTT, Node-RED** et tout ce qui sait lire du JSON. Sans application, sans compte, sans abonnement.

**[Choisir un modèle](https://pylon-monitor.com/fr/models)** · **[L’installer](https://pylon-monitor.com/fr/quickstart)** · **[Home Assistant](https://pylon-monitor.com/fr/home-assistant)** · **[Firmware](https://pylon-monitor.com/fr/firmware)** · **[Poser une question](https://pylon-monitor.com/fr/contact)**

Ce dépôt contient la documentation (en anglais) et des exemples prêts à l’emploi.

## Ce que vous voyez

- **Charge, puissance, temps restant** avant plein ou vide
- **Tension de chaque cellule**, la plus basse et la plus haute repérées
- **Santé (SOH), cycles, température** de chaque batterie
- **Alarmes sur votre téléphone** : charge basse, température élevée
- **Jusqu’à 16 batteries** sur un seul boîtier, modèles mélangés compris

<p align="center"><img src="assets/screen-fr.webp" alt="L’écran animé du V3 Premium : charge, puissance, temps restant, chaque batterie (le V2 démarre avec tout sur un seul écran fixe)" width="320"></p>

<img src="assets/batteries-fr.jpg" alt="Tableau de bord en ligne : trois batteries côte à côte avec charge, tension, température, santé et cellules" width="100%">

*Le tableau de bord en ligne gratuit, si vous le voulez : chaque batterie vue par sa propre électronique, avec 4 mois d’historique.*

## Est-ce compatible avec ma batterie ?

| Batterie | Branchement |
|---|---|
| **US5000, US5000C, UP5000, US3000C, US3000, US2000C, Force-L1** | Se branche directement, câble fourni |
| **US2000B, US2000 Plus, US2500, UP2500, Sonnen 2500 LFP2** | Avec un câble adaptateur RJ11 vers RJ45 câblé pour la console Pylontech (non fourni, [demandez-nous le schéma](https://pylon-monitor.com/fr/contact)) |
| **Force H2, H48050, Powercube X2** | Haute tension : lecture par l’unité de gestion. Ces packs ne donnent ni la santé ni les cycles |
| **US3000D** | Compatible. Avec une US3000D en maître, la santé et les cycles ne sont disponibles que pour elle ([pourquoi](https://pylon-monitor.com/fr/guides/pylontech-us3000d-monitoring)) |

Une autre marque ? Voyez [MoniWatt](https://moniwatt.com), la même idée pour d’autres batteries et onduleurs.

## Les quatre modèles

Mêmes mesures, même logiciel, mêmes mises à jour gratuites. Seul le boîtier change.

| | <img src="assets/model-v3-premium.png" alt="Pylon-Monitor V3 Premium" width="170"><br>V3 Premium | <img src="assets/model-v2.png" alt="Pylon-Monitor V2" width="170"><br>V2 | <img src="assets/model-v3-lite.png" alt="Pylon-Monitor V3 Lite" width="170"><br>V3 Lite | <img src="assets/model-v2-lite.png" alt="Pylon-Monitor V2 Lite" width="170"><br>V2 Lite |
|---|:---:|:---:|:---:|:---:|
| **Écran** | 1,8″ couleur, mode nuit | 1,8″ couleur | aucun | aucun |
| **Boîtier** | noir et or | blanc | noir et or | blanc |
| **Prise batterie** | protégée contre les surtensions | standard | protégée contre les surtensions | standard |
| **Dimensions** | 75 × 75 × 25 mm | 70 × 70 × 32 mm | 66 × 57 × 25 mm | 66 × 57 × 27 mm |

[Comparer les modèles et voir les prix](https://pylon-monitor.com/fr/models)

## L’installer en deux minutes

1. Branchez le câble RJ45 sur la prise **Console** de la batterie maître, l’autre bout sur le Pylon-Monitor.
2. Alimentez-le en USB-C avec n’importe quel chargeur de téléphone 5 V.
3. Sur votre téléphone, rejoignez le WiFi `PylonMonitor-Setup` et choisissez votre réseau (2,4 GHz).
4. Ouvrez <http://pylon-monitor.local> et créez votre mot de passe.

<p align="center"><img src="assets/console-port.jpg" alt="Câble RJ45 branché sur la prise Console d’une batterie Pylontech" width="480"></p>

> [!IMPORTANT]
> **Plusieurs batteries ?** Le câble qui les relie doit partir de **LINK PORT 1** sur la maître et arriver sur **LINK PORT 0** de la suivante. Dans l’autre sens, une seule batterie apparaît.

[Guide d’installation complet](https://pylon-monitor.com/fr/installation), avec une vidéo et l’aide au dépannage.

## Home Assistant

**Avec MQTT (conseillé).** Sur le boîtier, ouvrez *Réglages* et remplissez 4 champs : adresse du broker, port, utilisateur, mot de passe. 11 capteurs apparaissent seuls dans Home Assistant, plus 5 par batterie. Ni YAML, ni HACS.

**Sans broker.** La page *Réglages* écrit le bloc REST pour vous, avec votre adresse et votre clé déjà dedans.

[Carte pour le tableau de bord](examples/home-assistant-dashboard-card.yaml) · [Automatisations](examples/home-assistant-automations.yaml) · [Tableau Énergie](examples/home-assistant-energy-dashboard.yaml) · [Capteurs REST](examples/home-assistant-rest-sensor.yaml)

Détails : [docs/home-assistant.md](docs/home-assistant.md) (anglais) · [guide pas à pas](https://pylon-monitor.com/fr/home-assistant)

## API JSON

Une seule adresse sur votre réseau donne tout ce que le boîtier lit :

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

La clé se trouve sur le boîtier : *Réglages › Clé d’accès*. Tous les champs : [docs/json-api.md](docs/json-api.md).

## Autres systèmes

- **Node-RED** : [un flux à importer](examples/node-red-flow.json)
- **openHAB** : [things et items à copier](examples/openhab)
- **Python** : [un script sans dépendance](examples/read_battery.py)
- **Jeedom, Domoticz, ioBroker, Grafana** : [comment les relier](docs/integrations.md)

## Vie privée et sécurité

- **Lecture seule.** Il ne change jamais un réglage de votre batterie.
- **Local d’abord.** Écran, tableau de bord, API et MQTT marchent sans internet. Le tableau de bord en ligne est facultatif.
- **Votre propre mot de passe**, créé au premier accès. Il n’y a pas de mot de passe par défaut.
- **Pas de mise à jour surprise.** Vous décidez quand l’installer.

## Firmware

Gratuit à vie, à installer depuis la page *Mise à jour* du boîtier. Vos réglages sont conservés.

| Modèle | Version actuelle |
|---|---|
| V3 Premium (noir, avec écran) | <!--fw:gen3-->**v1.3.1**<!--/fw--> |
| V3 Lite (noir, sans écran) | <!--fw:gen3-lite-->**v1.3.1**<!--/fw--> |
| V2 (blanc, avec écran) | <!--fw:gen2-->**v3.7.1**<!--/fw--> |
| V2 Lite (blanc, sans écran) | <!--fw:lite-->**v1.3.6**<!--/fw--> |
| Première génération (blanc, avec écran, expédié avant le 5 septembre 2026) | <!--fw:gen1-->**v3.1.4**<!--/fw--> |

> [!WARNING]
> **Chaque modèle a son propre fichier. N’installez jamais celui d’un autre modèle :** il peut abîmer le boîtier. Le lien de votre page *Mise à jour* ouvre toujours le bon.

[Téléchargements et nouveautés](https://pylon-monitor.com/fr/firmware) · [Réparer un boîtier par USB](https://pylon-monitor.com/fr/reset)

## Questions

<details><summary><b>Peut-il commander ma batterie ?</b></summary>

Non, il ne fait que lire. C’est un compteur très détaillé.

</details>
<details><summary><b>En faut-il un par batterie ?</b></summary>

Non, un par groupe : il se branche sur la batterie maître et lit jusqu’à 16 batteries. Deux groupes séparés demandent deux boîtiers.

</details>
<details><summary><b>Marche-t-il sans internet ?</b></summary>

Oui. Seul le tableau de bord en ligne, facultatif, en a besoin.

</details>
<details><summary><b>J’ai oublié mon mot de passe.</b></summary>

Appuyez 3 fois de suite sur le bouton reset : le boîtier revient aux réglages d’usine et vous créez un nouveau mot de passe.

</details>
<details><summary><b>Est-ce un produit Pylontech ?</b></summary>

Non. Pylon-Monitor est un produit indépendant, ni affilié à Pylontech ni approuvé par elle.

</details>

[Toutes les questions](https://pylon-monitor.com/fr/faq)

## Aide et licence

- Un problème avec un exemple ? [Ouvrez un ticket](https://github.com/nejib1/Pylon-Monitor/issues/new/choose). N’y collez jamais votre clé d’accès.
- Pour tout le reste : [écrivez-nous](https://pylon-monitor.com/fr/contact), une personne vous répond.
- Documentation et exemples : [CC BY 4.0](LICENSE). Le firmware et la conception du boîtier ne font pas partie de ce dépôt.

Mis à jour le <!--date-->2026-12-26<!--/date-->
