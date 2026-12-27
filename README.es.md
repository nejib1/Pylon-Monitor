<a href="https://pylon-monitor.com/es"><img src="assets/hero-es.jpg" alt="Pylon-Monitor junto a un teléfono con la carga: cada batería, cada celda" width="100%"></a>

# Pylon-Monitor: supervisión WiFi de baterías Pylontech

[English](README.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Nederlands](README.nl.md) · **Español** · [Italiano](README.it.md)

Un pequeño aparato que se conecta al **puerto Console** de una batería Pylontech y muestra lo que el inversor no dice: la carga, la salud, la temperatura y la tensión de **cada batería y de cada celda**. Se lee en su pantalla, en su teléfono o en **Home Assistant, MQTT, Node-RED** y todo lo que lea JSON. Sin aplicación, sin cuenta, sin suscripción.

**[Elegir un modelo](https://pylon-monitor.com/es/models)** · **[Instalarlo](https://pylon-monitor.com/es/quickstart)** · **[Home Assistant](https://pylon-monitor.com/es/home-assistant)** · **[Firmware](https://pylon-monitor.com/es/firmware)** · **[Hacer una pregunta](https://pylon-monitor.com/es/contact)**

Este repositorio contiene la documentación (en inglés) y ejemplos listos para usar.

## Lo que usted ve

- **Carga, potencia, tiempo restante** hasta llena o vacía
- **Tensión de cada celda**, con la más baja y la más alta marcadas
- **Salud (SOH), ciclos, temperatura** de cada batería
- **Alarmas en su teléfono** por carga baja o temperatura alta
- **Hasta 16 baterías** en un solo aparato, también modelos mezclados

<p align="center"><img src="assets/screen-es.webp" alt="La pantalla animada del V3 Premium: carga, potencia, tiempo restante, cada batería (el V2 arranca con todo en una sola pantalla fija)" width="320"></p>

<img src="assets/batteries-es.jpg" alt="Panel en línea: tres baterías una al lado de otra con carga, tensión, temperatura, salud y celdas" width="100%">

*El panel en línea gratuito, si usted lo quiere: cada batería tal como la ve su propia electrónica, con 4 meses de historial.*

## ¿Funciona con mi batería?

| Batería | Conexión |
|---|---|
| **US5000, US5000C, UP5000, US3000C, US3000, US2000C, Force-L1** | Se conecta directamente, cable incluido |
| **US2000B, US2000 Plus, US2500, UP2500, Sonnen 2500 LFP2** | Con un cable adaptador de RJ11 a RJ45 cableado para la consola Pylontech (no incluido, [pídanos el esquema](https://pylon-monitor.com/es/contact)) |
| **Force H2, H48050, Powercube X2** | Alta tensión: lectura a través de la unidad de gestión. Estos sistemas no informan ni de la salud ni de los ciclos |
| **US3000D** | Funciona. Con una US3000D como maestra, la salud y los ciclos solo están disponibles para ella ([por qué](https://pylon-monitor.com/es/guides/pylontech-us3000d-monitoring)) |

¿Otra marca? Vea [MoniWatt](https://moniwatt.com), la misma idea para otras baterías e inversores.

## Los cuatro modelos

Las mismas mediciones, el mismo software, las mismas actualizaciones gratuitas. Solo cambia el aparato.

| | <img src="assets/model-v3-premium.png" alt="Pylon-Monitor V3 Premium" width="170"><br>V3 Premium | <img src="assets/model-v2.png" alt="Pylon-Monitor V2" width="170"><br>V2 | <img src="assets/model-v3-lite.png" alt="Pylon-Monitor V3 Lite" width="170"><br>V3 Lite | <img src="assets/model-v2-lite.png" alt="Pylon-Monitor V2 Lite" width="170"><br>V2 Lite |
|---|:---:|:---:|:---:|:---:|
| **Pantalla** | 1,8″ color, modo noche | 1,8″ color | no tiene | no tiene |
| **Caja** | negro y oro | blanco | negro y oro | blanco |
| **Puerto de batería** | protegido contra sobretensiones | estándar | protegido contra sobretensiones | estándar |
| **Medidas** | 75 × 75 × 25 mm | 70 × 70 × 32 mm | 66 × 57 × 25 mm | 66 × 57 × 27 mm |

[Comparar los modelos y ver los precios](https://pylon-monitor.com/es/models)

## Listo en dos minutos

1. Conecte el cable RJ45 al puerto **Console** de la batería maestra y el otro extremo al Pylon-Monitor.
2. Aliméntelo por USB-C con cualquier cargador de teléfono de 5 V.
3. En su teléfono, únase a la red WiFi `PylonMonitor-Setup` y elija su red de casa (2,4 GHz).
4. Abra <http://pylon-monitor.local> y cree su contraseña.

<p align="center"><img src="assets/console-port.jpg" alt="Cable RJ45 conectado al puerto Console de una batería Pylontech" width="480"></p>

> [!IMPORTANT]
> **¿Varias baterías?** El cable que las une debe salir de **LINK PORT 1** en la maestra y entrar en **LINK PORT 0** de la siguiente. Al revés, solo aparece una batería.

[Guía de instalación completa](https://pylon-monitor.com/es/installation), con vídeo y ayuda.

## Home Assistant

**Con MQTT (recomendado).** En el aparato, abra *Ajustes* y rellene 4 campos: dirección del broker, puerto, usuario, contraseña. En Home Assistant aparecen solos 11 sensores, más 5 por batería. Sin YAML, sin HACS.

**Sin broker.** La página *Ajustes* escribe el bloque REST por usted, con su dirección y su clave ya puestas.

[Tarjeta para el panel](examples/home-assistant-dashboard-card.yaml) · [Automatizaciones](examples/home-assistant-automations.yaml) · [Panel de energía](examples/home-assistant-energy-dashboard.yaml) · [Sensores REST](examples/home-assistant-rest-sensor.yaml)

Detalles: [docs/home-assistant.md](docs/home-assistant.md) (inglés) · [guía paso a paso](https://pylon-monitor.com/es/home-assistant)

## API JSON

Una sola dirección en su red da todo lo que lee el aparato:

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

La clave está en el aparato: *Ajustes › Clave de acceso*. Todos los campos: [docs/json-api.md](docs/json-api.md).

## Otros sistemas

- **Node-RED**: [un flujo para importar](examples/node-red-flow.json)
- **openHAB**: [things e items para copiar](examples/openhab)
- **Python**: [un script sin dependencias](examples/read_battery.py)
- **Jeedom, Domoticz, ioBroker, Grafana**: [cómo conectarlos](docs/integrations.md)

## Privacidad y seguridad

- **Solo lectura.** Nunca cambia un ajuste de su batería.
- **Primero local.** Pantalla, panel, API y MQTT funcionan sin internet. El panel en línea es opcional.
- **Su propia contraseña**, creada en el primer acceso. No hay contraseña por defecto.
- **Sin actualizaciones sorpresa.** Usted decide cuándo instalarlas.

## Firmware

Gratis de por vida, se instala desde la página *Actualizar firmware* del aparato. Sus ajustes se conservan.

| Modelo | Versión actual |
|---|---|
| V3 Premium (negro, con pantalla) | <!--fw:gen3-->**v1.3.1**<!--/fw--> |
| V3 Lite (negro, sin pantalla) | <!--fw:gen3-lite-->**v1.3.1**<!--/fw--> |
| V2 (blanco, con pantalla) | <!--fw:gen2-->**v3.7.1**<!--/fw--> |
| V2 Lite (blanco, sin pantalla) | <!--fw:lite-->**v1.3.6**<!--/fw--> |
| Primera generación (blanco, con pantalla, enviado antes del 5 de septiembre de 2026) | <!--fw:gen1-->**v3.1.4**<!--/fw--> |

> [!WARNING]
> **Cada modelo tiene su propio archivo. No instale nunca el de otro modelo:** puede dañar el aparato. El enlace de su página *Actualizar firmware* abre siempre el correcto.

[Descargas y novedades](https://pylon-monitor.com/es/firmware) · [Reparar un aparato por USB](https://pylon-monitor.com/es/reset)

## Preguntas

<details><summary><b>¿Puede controlar mi batería?</b></summary>

No, solo lee. Es un medidor muy detallado.

</details>
<details><summary><b>¿Necesito uno por batería?</b></summary>

No, uno por grupo: se conecta a la batería maestra y lee hasta 16 baterías. Dos grupos separados necesitan dos aparatos.

</details>
<details><summary><b>¿Funciona sin internet?</b></summary>

Sí. Solo lo necesita el panel en línea, que es opcional.

</details>
<details><summary><b>He olvidado mi contraseña.</b></summary>

Pulse 3 veces seguidas el botón de reset: el aparato vuelve a los ajustes de fábrica y usted crea una contraseña nueva.

</details>
<details><summary><b>¿Es un producto de Pylontech?</b></summary>

No. Pylon-Monitor es un producto independiente, ni afiliado a Pylontech ni avalado por ella.

</details>

[Todas las preguntas](https://pylon-monitor.com/es/faq)

## Ayuda y licencia

- ¿Un problema con un ejemplo? [Abra una incidencia](https://github.com/nejib1/Pylon-Monitor/issues/new/choose). No pegue nunca su clave de acceso.
- Para todo lo demás: [escríbanos](https://pylon-monitor.com/es/contact), responde una persona.
- Documentación y ejemplos: [CC BY 4.0](LICENSE). El firmware y el diseño del aparato no forman parte de este repositorio.

Actualizado el <!--date-->2026-12-27<!--/date-->
